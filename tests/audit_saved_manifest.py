"""Read-only integrity audit of a saved production manifest and referenced Markdown prompts."""
import argparse, hashlib, json, re
from pathlib import Path

def audit(root, manifest_path):
    m=json.loads(manifest_path.read_text(encoding="utf-8-sig"))
    records=m.get("clips",[])+m.get("auxiliaryMasters",[])
    checks=[]; texts={}
    for c in records:
        ref=c.get("videoPromptRef",{})
        p=root/ref.get("path","")
        try: text=p.read_text(encoding="utf-8-sig")
        except OSError as e:
            checks.append({"id":c.get("clipId"),"error":str(e)}); continue
        section=ref.get("section",c.get("clipId",""))
        match=re.search(r"(?m)^(#{1,6}) "+re.escape(section)+r"(?:\s|$)[^\n]*\n",text)
        block=None
        if match:
            tail=text[match.end():]
            stop=re.search(r"(?m)^#{1,"+str(len(match.group(1)))+r"} ",tail)
            if stop: tail=tail[:stop.start()]
            fence=re.search(r"```text\n(.*?)\n```",tail,re.S)
            if fence: block=fence.group(1)
        actual=hashlib.sha256(block.encode()).hexdigest() if block is not None else None
        inputs=c.get("inputs",[])
        mentions=re.findall(r"<<@([^>]+)>>",block or "")
        bound=[i.get("mention",{}).get("shortCode") for i in inputs]
        check={"id":c.get("clipId"),"prompt_hash_matches":actual==ref.get("sha256") if actual else False,
               "missing_section_or_prompt":block is None,
               "unbound_mentions":sorted(set(mentions)-set(bound)),
               "input_count":len(inputs),"reference_name_count":len(c.get("referenceNames",[])),
               "declared_blockers":c.get("blockingIssues",[])}
        checks.append(check)
    src=m.get("source",{}); raw=(root/src["path"]).read_bytes(); lf=raw.replace(b"\r\n",b"\n")
    blob=hashlib.sha1(b"blob "+str(len(lf)).encode()+b"\0"+lf).hexdigest()
    return {"scope":"Saved local files only; no remote/pixel verification or rendering",
            "source_git_blob_lf":blob,"source_matches":blob==src.get("gitBlobSha"),
            "record_count":len(records),"matching_prompts":sum(c.get("prompt_hash_matches",False) for c in checks),
            "records":checks}
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("root"); p.add_argument("manifest"); p.add_argument("output")
    a=p.parse_args(); result=audit(Path(a.root),Path(a.manifest))
    Path(a.output).parent.mkdir(parents=True,exist_ok=True)
    Path(a.output).write_text(json.dumps(result,indent=2),encoding="utf-8")
    print(json.dumps({k:v for k,v in result.items() if k!="records"},indent=2))
