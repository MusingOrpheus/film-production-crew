"""Mechanical production-packet validation. Never submits or authorizes a render."""
import argparse, hashlib, json, math, re, sys
from pathlib import Path

def digest_bytes(data):
    return hashlib.sha256(data).hexdigest()

def fingerprint(shot, prompt_hash, source_hashes, capability):
    data = {"shot": {k:v for k,v in shot.items() if k != "qa"},
            "prompt_hash": prompt_hash, "source_hashes": source_hashes,
            "capability": capability}
    return digest_bytes(json.dumps(data, sort_keys=True, ensure_ascii=False,
                                   separators=(",", ":")).encode("utf-8"))

def validate(packet, base):
    issues, fingerprints = [], {}
    def issue(code, scope, message):
        issues.append({"code": code, "scope": scope, "message": message})
    def file_check(record, scope):
        path = record.get("path")
        expected = record.get("sha256")
        if not path or not isinstance(path, str):
            issue("FILE_PATH", scope, "Missing file path")
            return None, None
        target = Path(path)
        if not target.is_absolute():
            target = base / target
        try:
            data = target.read_bytes()
        except OSError as exc:
            issue("FILE_UNREADABLE", scope, str(exc))
            return None, None
        actual = digest_bytes(data)
        if not expected or actual != expected:
            issue("HASH_MISMATCH", scope, "File differs from recorded hash or hash absent")
        return data, actual
    if not packet.get("project_id"):
        issue("PROJECT_ID", "packet", "Project identity is required")
    sources = packet.get("source_files", [])
    if not sources:
        issue("SOURCE_MISSING", "packet", "No approved source files identified")
    source_hashes = {}
    for source in sources:
        _, actual = file_check(source, "source")
        source_hashes[source.get("path", "")] = actual
    voices = {}
    for voice in packet.get("voice_bible", []):
        speaker = voice.get("speaker")
        data, actual = file_check(voice, "voice " + str(speaker))
        source_hashes["voice:" + str(speaker)] = actual
        if not speaker or speaker in voices:
            issue("VOICE_ID", "packet", "Missing or duplicate voice speaker")
        text = data.decode("utf-8-sig").rstrip("\r\n") if data else ""
        voices[speaker] = (text, voice.get("approved") is True)
    cap = packet.get("capability", {})
    if cap.get("verified") is not True:
        issue("CAPABILITY_UNVERIFIED", "packet", "Provider capability requires current evidence")
    if not cap.get("model"):
        issue("MODEL_MISSING", "packet", "Exact provider model is absent")
    file_check({"path": cap.get("evidence_file"), "sha256": cap.get("evidence_sha256")},
               "capability evidence")
    bounds_valid = all(isinstance(cap.get(x), (int, float)) and
                       not isinstance(cap.get(x), bool) and math.isfinite(cap[x])
                       for x in ("min_duration", "max_duration"))
    if not bounds_valid or cap.get("min_duration", 0) <= 0 or cap.get("max_duration", 0) < cap.get("min_duration", 0):
        issue("CAPABILITY_BOUNDS", "packet", "Invalid or missing duration bounds")
        bounds_valid = False
    if not isinstance(cap.get("modes"), list) or not cap.get("modes"):
        issue("CAPABILITY_MODES", "packet", "Supported modes are missing")
    seen = set()
    shots = packet.get("shots", [])
    if not shots:
        issue("SHOTS_MISSING", "packet", "No shots supplied")
    for shot in shots:
        sid = shot.get("id", "")
        if not sid or sid in seen:
            issue("SHOT_ID", sid, "Missing or duplicate shot ID")
        seen.add(sid)
        data, phash = file_check({"path":shot.get("prompt_file"),
                                 "sha256":shot.get("prompt_sha256")}, sid)
        prompt = data.decode("utf-8-sig") if data else ""
        if not prompt.strip():
            issue("PROMPT_EMPTY", sid, "Prompt is empty or unreadable")
        if re.search(r"\b(?:TODO|TBD|PLACEHOLDER)\b|\{\{[^}]+\}\}", prompt):
            issue("PROMPT_UNRESOLVED", sid, "Unresolved drafting marker")
        duration = shot.get("duration")
        valid_duration = isinstance(duration, (int, float)) and not isinstance(duration, bool) and math.isfinite(duration) and duration > 0
        if not valid_duration or (bounds_valid and not cap["min_duration"] <= duration <= cap["max_duration"]):
            issue("DURATION", sid, "Duration falls outside verified provider range")
        if shot.get("mode") not in cap.get("modes", []):
            issue("MODE", sid, "Mode is not verified for this provider")
        params = shot.get("parameters", {})
        if not isinstance(params, dict):
            issue("PARAMETERS", sid, "Parameters must be an object")
        elif "duration" in params and params["duration"] != duration:
            issue("DURATION_CONFLICT", sid, "Shot and submitted duration differ")
        inputs = shot.get("inputs", [])
        entities = set()
        for item in inputs:
            entity = item.get("entity")
            if not entity or not item.get("role") or not item.get("media_id"):
                issue("INPUT_INCOMPLETE", sid, "Every input needs entity, role and actual media ID")
            else:
                entities.add(entity)
        exempt = set(shot.get("allowed_generic_entities", []))
        for entity in set(shot.get("required_entities", [])) - entities - exempt:
            issue("REFERENCE_MISSING", sid, "Required entity has no bound media: " + entity)
        image_count = sum(x.get("role") in ("reference_image", "first_frame", "last_frame") for x in inputs)
        if isinstance(cap.get("max_images"), int) and image_count > cap["max_images"]:
            issue("REFERENCE_LIMIT", sid, "Too many image inputs")
        for line in shot.get("dialogue", []):
            if not line.get("speaker") or not line.get("text"):
                issue("DIALOGUE_RECORD", sid, "Dialogue requires speaker and text")
            elif line["text"] not in prompt:
                issue("DIALOGUE_CHANGED", sid, "Exact dialogue absent: " + line["speaker"])
        voice_speakers = set(shot.get("voice_speakers", []))
        if packet.get("enforce_voice_locks"):
            voice_speakers.update(line.get("speaker") for line in shot.get("dialogue", []))
        for speaker in voice_speakers:
            block, approved = voices.get(speaker, ("", False))
            if not block or not approved:
                issue("VOICE_UNAPPROVED", sid, "Missing approved voice block: " + str(speaker))
            elif prompt.count(block) != 1:
                issue("VOICE_CHANGED", sid, "Canonical voice block must occur exactly once: " + str(speaker))
        timed = []
        for line in shot.get("dialogue", []):
            if "start" not in line and "end" not in line:
                continue
            start, end = line.get("start"), line.get("end")
            if not all(isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x) for x in (start, end)) or not valid_duration or not 0 <= start < end <= duration:
                issue("DIALOGUE_TIME", sid, "Invalid dialogue interval: " + str(line.get("speaker")))
                continue
            if line.get("interrupts_previous") and (not timed or start >= timed[-1]["end"] or end <= timed[-1]["start"]):
                issue("INTERRUPTION_GAP", sid, "Claimed interruption has no overlap")
            timed.append(line)
        for blocker in shot.get("blockers", []):
            issue("DECLARED_BLOCKER", sid, str(blocker))
        fp = fingerprint(shot, phash, source_hashes, cap)
        fingerprints[sid] = fp
        if shot.get("qa") and shot["qa"].get("fingerprint") != fp:
            issue("STALE_QA", sid, "QA does not match effective inputs")
    return {"mechanical_pass": not issues, "render_authorized": False,
            "scope":"Local integrity only; requires semantic/pixel review, current remote readback and existing spend authorization",
            "issues":issues, "fingerprints":fingerprints}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("packet")
    args = parser.parse_args()
    try:
        path = Path(args.packet).resolve()
        packet = json.loads(path.read_text(encoding="utf-8-sig"))
        result = validate(packet, path.parent)
    except (OSError, ValueError, TypeError, AttributeError, KeyError) as exc:
        print(json.dumps({"mechanical_pass":False, "render_authorized":False,
                          "error":str(exc)}, indent=2))
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["mechanical_pass"] else 1

if __name__ == "__main__":
    sys.exit(main())
