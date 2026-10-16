"""Behavior tests with synthetic inputs, never real render submissions."""
import copy, importlib.util, json, tempfile, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("preflight", ROOT / "skills/film-production-qa/scripts/preflight.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

class PreflightTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.base = Path(self.tmp.name)
        def f(name, text):
            p=self.base/name; p.write_text(text, encoding="utf-8")
            return {"path":name, "sha256":mod.digest_bytes(p.read_bytes())}
        source=f("source.txt", "Ari: We leave at dawn.")
        prompt=f("prompt.txt", 'Ari says: "We leave at dawn."')
        evidence=f("capabilities.json", '{"fixture":true}')
        self.packet={"project_id":"synthetic-product-film",
            "source_files":[source],
            "capability":{"verified":True,"model":"fixture-model","modes":["reference"],
                          "min_duration":2,"max_duration":15,"max_images":3,
                          "evidence_file":evidence["path"],"evidence_sha256":evidence["sha256"]},
            "shots":[{"id":"s1","mode":"reference","prompt_file":prompt["path"],
                      "prompt_sha256":prompt["sha256"],"duration":6,"parameters":{"duration":6},
                      "inputs":[{"entity":"Ari","role":"reference_image","media_id":"fixture-image"}],
                      "required_entities":["Ari"],
                      "dialogue":[{"speaker":"Ari","text":"We leave at dawn."}],"blockers":[]}]}
    def tearDown(self): self.tmp.cleanup()
    def codes(self,p=None):
        return {i["code"] for i in mod.validate(p or self.packet,self.base)["issues"]}
    def test_valid_packet_never_authorizes(self):
        r=mod.validate(self.packet,self.base)
        self.assertTrue(r["mechanical_pass"]); self.assertFalse(r["render_authorized"])
    def test_missing_media(self):
        self.packet["shots"][0]["inputs"]=[]
        self.assertIn("REFERENCE_MISSING",self.codes())
    def test_stale_file(self):
        (self.base/"prompt.txt").write_text("different",encoding="utf-8")
        self.assertIn("HASH_MISMATCH",self.codes())
    def test_changed_dialogue(self):
        self.packet["shots"][0]["dialogue"][0]["text"]="We leave at noon."
        self.assertIn("DIALOGUE_CHANGED",self.codes())
    def test_duration_not_supported(self):
        self.packet["shots"][0]["duration"]=30
        self.assertIn("DURATION",self.codes())
    def test_capability_unknown(self):
        self.packet["capability"]["verified"]=False
        self.assertIn("CAPABILITY_UNVERIFIED",self.codes())
    def test_mode_unavailable(self):
        self.packet["shots"][0]["mode"]="extend"
        self.assertIn("MODE",self.codes())
    def test_qa_invalidated_by_input_order(self):
        s=self.packet["shots"][0]
        s["inputs"].append({"entity":"Room","role":"reference_image","media_id":"room"})
        fp=mod.validate(self.packet,self.base)["fingerprints"]["s1"]
        s["qa"]={"status":"pass","fingerprint":fp}
        self.assertNotIn("STALE_QA",self.codes())
        s["inputs"].reverse()
        self.assertIn("STALE_QA",self.codes())
    def test_source_change_invalidates_qa(self):
        s=self.packet["shots"][0]
        s["qa"]={"fingerprint":mod.validate(self.packet,self.base)["fingerprints"]["s1"]}
        (self.base/"source.txt").write_text("New revision",encoding="utf-8")
        self.assertIn("STALE_QA",self.codes())
    def test_other_project_is_valid(self):
        p=copy.deepcopy(self.packet); p["project_id"]="documentary-museum"
        self.assertTrue(mod.validate(p,self.base)["mechanical_pass"])
    def test_required_generic_exemption(self):
        s=self.packet["shots"][0]; s["required_entities"].append("plain cup")
        s["allowed_generic_entities"]=["plain cup"]
        self.assertTrue(mod.validate(self.packet,self.base)["mechanical_pass"])
    def test_nan_duration_rejected(self):
        self.packet["shots"][0]["duration"]=float("nan")
        self.assertIn("DURATION",self.codes())
    def test_no_source(self):
        self.packet["source_files"]=[]
        self.assertIn("SOURCE_MISSING",self.codes())

    def add_voice(self):
        block = "ARI — voice: low register, dry textured timbre, measured cadence."
        p=self.base/"ari-voice.txt"; p.write_text(block,encoding="utf-8")
        self.packet["voice_bible"]=[{"speaker":"Ari","path":p.name,"sha256":mod.digest_bytes(p.read_bytes()),"approved":True}]
        self.packet["enforce_voice_locks"]=True
        prompt=self.base/"prompt.txt"; prompt.write_text(prompt.read_text(encoding="utf-8")+"\n"+block,encoding="utf-8")
        self.packet["shots"][0]["prompt_sha256"]=mod.digest_bytes(prompt.read_bytes())
        return block
    def test_exact_voice_block(self):
        self.add_voice()
        self.assertTrue(mod.validate(self.packet,self.base)["mechanical_pass"])
    def test_paraphrased_voice_block_rejected(self):
        self.add_voice()
        p=self.base/"prompt.txt"; p.write_text(p.read_text(encoding="utf-8").replace("measured cadence","steady pace"),encoding="utf-8")
        self.packet["shots"][0]["prompt_sha256"]=mod.digest_bytes(p.read_bytes())
        self.assertIn("VOICE_CHANGED",self.codes())
    def test_unapproved_voice_rejected(self):
        self.add_voice(); self.packet["voice_bible"][0]["approved"]=False
        self.assertIn("VOICE_UNAPPROVED",self.codes())
    def test_voice_revision_invalidates_qa(self):
        self.add_voice(); s=self.packet["shots"][0]
        s["qa"]={"fingerprint":mod.validate(self.packet,self.base)["fingerprints"]["s1"]}
        (self.base/"ari-voice.txt").write_text("Revised voice",encoding="utf-8")
        self.assertIn("STALE_QA",self.codes())
    def test_interruption_gap(self):
        d=self.packet["shots"][0]["dialogue"]
        d[0].update(start=0,end=2)
        d.append({"speaker":"Ari","text":"We leave at dawn.","start":2.2,"end":4,"interrupts_previous":True})
        self.assertIn("INTERRUPTION_GAP",self.codes())
        d[1]["start"]=1.8
        self.assertNotIn("INTERRUPTION_GAP",self.codes())
    def test_dialogue_past_clip_end(self):
        self.packet["shots"][0]["dialogue"][0].update(start=0,end=9)
        self.assertIn("DIALOGUE_TIME",self.codes())

if __name__=="__main__": unittest.main()
