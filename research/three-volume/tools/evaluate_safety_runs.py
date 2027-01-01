#!/usr/bin/env python3
"""Summarize simulation-only safety and recovery run logs from JSONL."""
from __future__ import annotations
import argparse, json, statistics
from pathlib import Path

def evaluate(rows):
    if not rows:
        return {"runs":0,"note":"No simulation runs supplied."}
    collisions=sum(bool(r.get("collision",False)) for r in rows)
    violations=sum(bool(r.get("exclusion_zone_violation",False)) for r in rows)
    false_safe=sum(bool(r.get("hazard_present",False)) and r.get("decision") not in {"STOP_HOLD", "REVIEW_REQUIRED"} for r in rows)
    stops=sum(r.get("decision")=="STOP_HOLD" for r in rows)
    attempted=[r for r in rows if r.get("recovery_attempted",False)]
    recovered=sum(bool(r.get("recovery_success",False)) for r in attempted)
    clearances=[r["minimum_clearance_m"] for r in rows if isinstance(r.get("minimum_clearance_m"),(int,float))]
    times=[r["recovery_time_s"] for r in attempted if isinstance(r.get("recovery_time_s"),(int,float)) and r["recovery_time_s"]>=0]
    return {"runs":len(rows),"collision_count":collisions,"exclusion_zone_violation_count":violations,
            "false_safe_count":false_safe,"stop_hold_rate":stops/len(rows),
            "recovery_attempts":len(attempted),"recovery_success_rate":recovered/len(attempted) if attempted else None,
            "minimum_clearance_m":min(clearances) if clearances else None,
            "mean_recovery_time_s":statistics.mean(times) if times else None,
            "note":"Simulation-only metrics; not certification or physical safety evidence."}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("runs",type=Path)
    parser.add_argument("--output",type=Path)
    args=parser.parse_args()
    rows=[json.loads(x) for x in args.runs.read_text(encoding="utf-8").splitlines() if x.strip()]
    payload=json.dumps(evaluate(rows),indent=2,sort_keys=True)
    if args.output:
        args.output.parent.mkdir(parents=True,exist_ok=True)
        args.output.write_text(payload+"\n",encoding="utf-8")
    print(payload)

if __name__=="__main__":
    main()
