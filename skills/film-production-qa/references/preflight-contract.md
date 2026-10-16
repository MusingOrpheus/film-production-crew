# Mechanical preflight packet v1
Run: python scripts/preflight.py packet.json
The script emits JSON and exits 0 for mechanical pass, 1 for findings, 2 for malformed input. No network or rendering.
Top-level: project_id (string), source_files [{path, sha256}], capability {verified, evidence_file, evidence_sha256, model, modes, min_duration, max_duration, max_images}, shots [].
Relative paths resolve beside packet.json. Evidence files must be captured readback, not manufactured proof; the checker validates existence/hash, not truth or freshness. Review their date and project manually.
Shot: id, mode, prompt_file, prompt_sha256, duration, parameters (object), inputs [{entity, role, media_id}], required_entities [entity keys needing references], dialogue [{speaker, text}], blockers [].
Optional: allowed_generic_entities; qa {fingerprint, status}. The fingerprint covers the entire shot except qa plus current prompt hash and source hashes and capability record. Do not reuse it across revisions.
Checks: required files and hashes; duplicate IDs; positive supported duration/mode; image count; missing identity/media/role; unmatched required entities; exact dialogue substring; unresolved placeholders; current QA fingerprint when supplied. Alias ambiguity and mentioned-only vs onscreen are semantic-review jobs.
Use required_entities only for entities actually needed visually or for the chosen voice input. Generic authorized dressing can be exempted. The script never changes packet contents or grants render authorization.

## Voice and dialogue timing
Optional packet voice_bible records: speaker, path, sha256, approved. Canonical text files may have a terminal newline; the block content is otherwise matched verbatim. With enforce_voice_locks true, every dialogue speaker requires a block. Otherwise a shot's voice_speakers selects required blocks. Exactly one canonical block must appear in the prompt. Voice hashes also invalidate stale QA.
Optional dialogue start/end times must lie within the shot. interrupts_previous requires overlap with the preceding timed line. This catches structured timing contradictions; natural-language contradictions and performance feasibility still need semantic review.
