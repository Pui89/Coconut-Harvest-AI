#!/usr/bin/env python3
"""Offline provenance, byte-integrity, duplicate and split-leakage audit."""
from __future__ import annotations
import argparse,csv,hashlib,json
from collections import defaultdict
from pathlib import Path
from PIL import Image

ALLOW={"CC BY 4.0","CC BY-SA 4.0","CC BY 3.0","CC BY-SA 3.0","CC0 1.0"}
REQUIRED={"record_id","source_page_url","creator","license_as_displayed","license_url","local_filename","sha256","rights_decision","training_approved","split_group","split"}
def digest(path):
 h=hashlib.sha256()
 with open(path,"rb") as f:
  for b in iter(lambda:f.read(1<<20),b""):h.update(b)
 return h.hexdigest()
def dhash(path):
 with Image.open(path) as im:
  im=im.convert("L").resize((9,8),Image.Resampling.LANCZOS)
  px=list(im.getdata())
 return sum((1<<i) for i in range(64) if px[(i//8)*9+(i//8)+1] > px[(i//8)*9+(i//8)])
def hamming(a,b):return (a^b).bit_count()
def audit(manifest,image_root,near_threshold=4):
 root=Path(image_root).resolve()
 with Path(manifest).open(newline="",encoding="utf-8-sig") as f:
  rd=csv.DictReader(f);missing=REQUIRED-set(rd.fieldnames or [])
  if missing:raise ValueError("missing manifest columns: "+", ".join(sorted(missing)))
  rows=list(rd)
 accepted=[];rejected=[];ids=set()
 for r in rows:
  rid=(r.get("record_id") or "").strip();why=[]
  if not rid or rid in ids:why.append("missing_or_duplicate_record_id")
  ids.add(rid)
  if not (r.get("source_page_url") or "").startswith("https://"):why.append("source_page_url_missing")
  if not (r.get("creator") or "").strip():why.append("creator_missing")
  if (r.get("license_as_displayed") or "").strip() not in ALLOW:why.append("license_not_allowlisted_or_review_required")
  if not (r.get("license_url") or "").startswith("https://"):why.append("license_url_missing")
  if (r.get("rights_decision") or "").strip().upper()!="APPROVED":why.append("rights_not_approved")
  if (r.get("training_approved") or "").strip().lower()!="true":why.append("training_not_approved")
  name=(r.get("local_filename") or "").strip();p=Path(name)
  fp=(root/p).resolve() if name and not p.is_absolute() else None
  if fp is None or root not in fp.parents:why.append("unsafe_or_missing_path")
  elif not fp.is_file():why.append("original_bytes_missing")
  expected=(r.get("sha256") or "").strip().lower()
  actual=None;ph=None
  if fp and fp.is_file():
   actual=digest(fp)
   if len(expected)!=64 or actual!=expected:why.append("sha256_missing_or_mismatch")
   try:
    with Image.open(fp) as im:im.verify()
    ph=dhash(fp)
   except Exception:why.append("image_decode_failed")
  group=(r.get("split_group") or "").strip();split=(r.get("split") or "").strip().lower()
  if not group:why.append("split_group_missing")
  if split not in {"train","validation","test"}:why.append("invalid_split")
  if why:rejected.append({"record_id":rid,"reasons":why})
  else:accepted.append({"record_id":rid,"path":str(fp),"sha256":actual,"dhash":f"{ph:016x}","split_group":group,"split":split})
 exact=defaultdict(list);groups=defaultdict(set)
 for x in accepted:exact[x["sha256"]].append(x);groups[x["split_group"]].add(x["split"])
 exact_cross=[v for v in exact.values() if len({x["split"] for x in v})>1]
 group_cross={g:sorted(s) for g,s in groups.items() if len(s)>1}
 near=[]
 for i,a in enumerate(accepted):
  for b in accepted[i+1:]:
   d=hamming(int(a["dhash"],16),int(b["dhash"],16))
   if d<=near_threshold:
    near.append({"a":a["record_id"],"b":b["record_id"],"hamming":d,"cross_split":a["split"]!=b["split"],"same_group":a["split_group"]==b["split_group"]})
 exact_cross_ids=[sorted(x["record_id"] for x in v) for v in exact_cross]
 cross_near=[x for x in near if x["cross_split"]]
 report={"schema":"pui89-coconut-dataset-forensics-v1","manifest":str(manifest),"image_root":str(root),
  "records_total":len(rows),"eligible_records":len(accepted),"rejected_records":len(rejected),
  "exact_duplicate_groups":[sorted(x["record_id"] for x in v) for v in exact.values() if len(v)>1],
  "exact_duplicate_cross_split":exact_cross_ids,"split_group_cross_split":group_cross,
  "near_duplicate_pairs":near,"near_duplicate_cross_split_pairs":cross_near,
  "near_duplicate_method":"64-bit difference hash on 9x8 grayscale thumbnails; screening only, visually review flagged pairs",
  "near_duplicate_threshold_hamming":near_threshold,
  "gate":"PASS_DATA_INTEGRITY_ONLY" if not exact_cross_ids and not group_cross and not cross_near else "FAIL_SPLIT_LEAKAGE",
  "rejected":rejected,"approved_for_model_training":0,
  "claim_limit":"A clean audit does not establish biological ground truth, representativeness, or model quality."}
 return report
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument("--manifest",required=True);p.add_argument("--image-root",required=True);p.add_argument("--output",default="dataset_forensics.json");p.add_argument("--near-threshold",type=int,default=4)
 a=p.parse_args();r=audit(a.manifest,a.image_root,a.near_threshold);Path(a.output).write_text(json.dumps(r,indent=2)+"\n",encoding="utf-8");print(json.dumps(r,indent=2));return 0 if r["gate"]=="PASS_DATA_INTEGRITY_ONLY" else 2
if __name__=="__main__":raise SystemExit(main())
