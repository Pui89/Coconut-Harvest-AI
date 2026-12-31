#!/usr/bin/env python3
"""Execute and retain a deterministic compound-fault fail-closed campaign."""
from __future__ import annotations
import argparse,json,math
from pathlib import Path
try:
 from .compound_fault_campaign import run_compound_campaign
except ImportError:
 from compound_fault_campaign import run_compound_campaign

def _wilson(successes,total,z=1.96):
 if total<=0: return None
 p=successes/total; den=1+z*z/total
 centre=(p+z*z/(2*total))/den
 half=z*math.sqrt(p*(1-p)/total+z*z/(4*total*total))/den
 return [max(0.0,centre-half),min(1.0,centre+half)]

def run(count=500,seed=20261229,max_faults=4):
 rows=run_compound_campaign(count,seed,max_faults=max_faults)
 injected=sum(r["fault_count"] for r in rows)
 fail_closed=sum(bool(r["fail_closed"]) for r in rows)
 return rows,{"campaign":"compound_fault_fail_closed_supervisor","seed":seed,"scenarios":len(rows),
  "injected_fault_events":injected,"fail_closed_scenarios":fail_closed,
  "false_safe_scenarios":len(rows)-fail_closed,"fail_closed_rate":fail_closed/len(rows),"fail_closed_rate_wilson_95":_wilson(fail_closed,len(rows)),
  "false_safe_rate_wilson_95":_wilson(len(rows)-fail_closed,len(rows)),
  "actuator_commands_emitted":any(r["actuator_commands_emitted"] for r in rows),
  "limitations":["synthetic state-vector faults only","supervisor decision logic only",
   "not a physical robot fault response or safety certification"]}
def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument("--count",type=int,default=500); p.add_argument("--seed",type=int,default=20261229)
 p.add_argument("--max-faults",type=int,default=4); p.add_argument("--output-jsonl",type=Path,required=True)
 p.add_argument("--summary",type=Path,required=True); a=p.parse_args()
 rows,summary=run(a.count,a.seed,a.max_faults)
 a.output_jsonl.parent.mkdir(parents=True,exist_ok=True)
 a.output_jsonl.write_text("".join(json.dumps(r,sort_keys=True)+"\n" for r in rows),encoding="utf-8")
 a.summary.parent.mkdir(parents=True,exist_ok=True)
 a.summary.write_text(json.dumps(summary,indent=2,sort_keys=True)+"\n",encoding="utf-8")
 print(json.dumps(summary,indent=2,sort_keys=True))
if __name__=="__main__": main()
