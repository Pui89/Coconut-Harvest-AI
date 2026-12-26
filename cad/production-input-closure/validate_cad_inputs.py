#!/usr/bin/env python3
"""Audits whether a product CAD input-closure register is ready for engineering review.
Exit 0: no unresolved rows; exit 2: HOLD; exit 3: malformed input.
A PASS is not CAD, safety, origin, prototype or manufacturing validation.
"""
import argparse,csv,json
from pathlib import Path
FIELDS={"input_id","subsystem","required_input","minimum_evidence","required_output","blocking_gate","status","evidence_ref"}
UNKNOWN={"","TBD","UNKNOWN","NOT VERIFIED","HOLD","PENDING"}
def main():
 p=argparse.ArgumentParser();p.add_argument("csv_file",type=Path,nargs="?",default=Path(__file__).with_name("CAD_INPUT_CLOSURE_REGISTER.csv"));a=p.parse_args()
 try:
  with a.csv_file.open(newline="",encoding="utf-8-sig") as f:
   r=csv.DictReader(f)
   missing=FIELDS-set(r.fieldnames or [])
   if missing: raise ValueError("Missing columns: "+", ".join(sorted(missing)))
   rows=list(r)
   if not rows: raise ValueError("No register rows")
 except Exception as e:
  print(json.dumps({"status":"INPUT_ERROR","error":str(e)},indent=2));return 3
 issues=[]
 for n,row in enumerate(rows,2):
  for k in FIELDS:
   if not row.get(k,"").strip() or row[k].strip().upper() in UNKNOWN:
    # evidence_ref may remain TBD until evidence is supplied; it is still a blocker
    issues.append(f"row {n}: {k} unresolved")
  if row.get("status","").strip().upper() not in {"APPROVED","CLOSED","VERIFIED"}:
   issues.append(f"row {n}: status not closed")
 ids=[x["input_id"].strip() for x in rows]
 if len(ids)!=len(set(ids)): issues.append("duplicate input_id")
 print(json.dumps({"status":"HOLD" if issues else "PASS_INPUT_REGISTER_ONLY","rows":len(rows),"blocker_count":len(issues),"blockers":issues,"limitations":["Does not inspect CAD geometry or calculate loads.","Does not verify evidence authenticity, origin, ownership or rights.","Does not establish prototype or production readiness."]},indent=2))
 return 2 if issues else 0
if __name__=="__main__": raise SystemExit(main())
