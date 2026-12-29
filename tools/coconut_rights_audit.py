#!/usr/bin/env python3
"""Fail-closed file-level provenance/rights metadata audit; never downloads images."""
from __future__ import annotations
import argparse,csv,hashlib,json
from pathlib import Path
ALLOWED={"CC BY 4.0","CC BY-SA 4.0","CC BY 3.0","CC BY-SA 3.0","CC0 1.0"}
def sha256(path):
 h=hashlib.sha256()
 with path.open("rb") as f:
  for chunk in iter(lambda:f.read(1024*1024),b""):h.update(chunk)
 return h.hexdigest()
def audit(manifest,root):
 with Path(manifest).open(newline="",encoding="utf-8-sig") as f:
  reader=csv.DictReader(f);rows=list(reader);fields=set(reader.fieldnames or [])
 required={"local_filename","source_page_url","creator","license_as_displayed","license_url","sha256","download_status","rights_decision","training_approved","split_group"}
 missing=sorted(required-fields);items=[]
 for row in rows:
  blockers=[];name=(row.get("local_filename") or "").strip()
  fp=Path(root)/name if name else None
  if not name:blockers.append("no_local_filename")
  elif Path(name).is_absolute() or ".." in Path(name).parts:blockers.append("unsafe_local_path")
  elif not fp.is_file():blockers.append("original_bytes_missing")
  else:
   actual=sha256(fp);declared=(row.get("sha256") or "").strip().lower()
   if not declared:blockers.append("sha256_missing")
   elif actual!=declared:blockers.append("sha256_mismatch")
  if not (row.get("source_page_url") or "").startswith("https://"):blockers.append("source_page_missing")
  if not (row.get("creator") or "").strip():blockers.append("creator_missing")
  if (row.get("license_as_displayed") or "").strip() not in ALLOWED:blockers.append("licence_not_allowlisted_or_needs_review")
  if not (row.get("license_url") or "").startswith("https://"):blockers.append("license_url_missing")
  if (row.get("rights_decision") or "").strip().upper()!="APPROVED":blockers.append("rights_decision_not_approved")
  if (row.get("training_approved") or "").strip().lower()!="true":blockers.append("training_not_approved")
  if not (row.get("split_group") or "").strip():blockers.append("split_group_missing")
  cid=row.get("candidate_id") or row.get("existing_project_candidate_id") or row.get("record_id") or ""
  items.append({"candidate_id":cid,"status":"HOLD" if blockers or missing else "METADATA_GATE_PASS_REQUIRES_HUMAN_RIGHTS_REVIEW","blockers":blockers})
 return {"schema":"pui89-coconut-file-rights-audit-v1","manifest":str(manifest),"rows":len(rows),
  "approved_for_training_count":0,"metadata_gate_pass_count":sum(x["status"]!="HOLD" for x in items),
  "missing_required_columns":missing,"items":items,
  "limitations":["Metadata checks do not verify legal interpretation or embedded third-party rights.",
  "Metadata pass is not training approval; independent rights review remains required.","No image bytes are downloaded."]}
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument("--manifest",required=True);p.add_argument("--root",default=".");p.add_argument("--output")
 a=p.parse_args();r=audit(a.manifest,a.root);s=json.dumps(r,indent=2);print(s)
 if a.output:Path(a.output).write_text(s+"\n",encoding="utf-8")
 return 0 if not r["missing_required_columns"] else 2
if __name__=="__main__":raise SystemExit(main())
