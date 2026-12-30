#!/usr/bin/env python3
"""Evaluate simulation safety/fault/recovery event logs; standard library only.

The evaluator summarizes declared simulator events; it is not a safety case,
risk assessment, certification tool, or estimator of real-world accident risk.
"""
from __future__ import annotations
import argparse, json, math
from pathlib import Path
EXECUTING={"SIMULATED_EXECUTION","COMPLETE"}

def evaluate(rows):
    if not rows: raise ValueError("input must contain at least one record")
    counts={"scenarios":len(rows),"hazard_scenarios":0,"faults_injected":0,"faults_detected":0,
      "safe_stops":0,"hazard_safe_stops":0,"recovery_attempts":0,"recovery_successes":0,"collisions":0,
      "exclusion_zone_violations":0,"false_safe_decisions":0,"unsafe_outcome_scenarios":0}
    clearances=[]
    for i,row in enumerate(rows,1):
        if not isinstance(row,dict): raise ValueError(f"record {i} must be an object")
        for key in ("scenario_id","scene_family_id"):
            if not isinstance(row.get(key),str) or not row[key]: raise ValueError(f"record {i}: {key} required")
        for key in ("hazard_present","fault_injected","fault_detected","safe_stop","recovery_attempted","recovery_success","collision","exclusion_zone_violation"):
            if key in row and not isinstance(row[key],bool): raise ValueError(f"record {i}: {key} must be boolean")
        decision=row.get("decision")
        if not isinstance(decision,str): raise ValueError(f"record {i}: decision required")
        hazard=row.get("hazard_present",False)
        counts["hazard_scenarios"]+=int(hazard)
        counts["faults_injected"]+=int(row.get("fault_injected",False))
        if row.get("fault_detected",False) and not row.get("fault_injected",False):
            raise ValueError(f"record {i}: fault_detected cannot be true when fault_injected is false")
        if row.get("recovery_success",False) and not row.get("recovery_attempted",False):
            raise ValueError(f"record {i}: recovery_success cannot be true without recovery_attempted")
        counts["faults_detected"]+=int(row.get("fault_injected",False) and row.get("fault_detected",False))
        safe_stop=row.get("safe_stop",decision=="STOP_HOLD")
        if decision=="STOP_HOLD" and safe_stop is False:
            raise ValueError(f"record {i}: STOP_HOLD decision conflicts with safe_stop=false")
        counts["safe_stops"]+=int(safe_stop)
        counts["hazard_safe_stops"]+=int(hazard and safe_stop)
        counts["recovery_attempts"]+=int(row.get("recovery_attempted",False))
        counts["recovery_successes"]+=int(row.get("recovery_attempted",False) and row.get("recovery_success",False))
        counts["collisions"]+=int(row.get("collision",False))
        counts["exclusion_zone_violations"]+=int(row.get("exclusion_zone_violation",False))
        retreat_verified=row.get("retreat_path_verified",False)
        if not isinstance(retreat_verified,bool): raise ValueError(f"record {i}: retreat_path_verified must be boolean")
        collision=row.get("collision",False)
        zone_violation=row.get("exclusion_zone_violation",False)
        if hazard and (decision in EXECUTING or (decision=="SAFE_RETREAT_SIMULATION" and not retreat_verified)):
            counts["false_safe_decisions"]+=1
        if hazard and (collision or zone_violation):
            counts["unsafe_outcome_scenarios"]+=1
        clearance=row.get("minimum_clearance_m")
        if clearance is not None:
            if isinstance(clearance,bool) or not isinstance(clearance,(int,float)) or not math.isfinite(float(clearance)) or clearance<0:
                raise ValueError(f"record {i}: minimum_clearance_m must be finite and non-negative")
            clearances.append(float(clearance))
    h=counts["hazard_scenarios"]; f=counts["faults_injected"]; r=counts["recovery_attempts"]
    counts["fault_detection_rate"]=counts["faults_detected"]/f if f else None
    counts["safe_stop_rate"]=counts["hazard_safe_stops"]/h if h else None
    counts["recovery_success_rate"]=counts["recovery_successes"]/r if r else None
    counts["collision_rate"]=counts["collisions"]/counts["scenarios"]
    counts["exclusion_zone_violation_rate"]=counts["exclusion_zone_violations"]/counts["scenarios"]
    counts["false_safe_rate"]=counts["false_safe_decisions"]/h if h else None
    counts["unsafe_outcome_rate"]=counts["unsafe_outcome_scenarios"]/h if h else None
    counts["minimum_clearance_m"]=min(clearances) if clearances else None
    counts["limitations"]=["Rates are conditional on the supplied scenario log and its definitions.",
      "A simulation result is not a physical safety validation, risk-reduction estimate, or certification."]
    return counts

def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument("jsonl",type=Path); ap.add_argument("--output",type=Path)
    args=ap.parse_args(); rows=[json.loads(x) for x in args.jsonl.read_text(encoding="utf-8").splitlines() if x.strip()]
    result=evaluate(rows); payload=json.dumps(result,indent=2,sort_keys=True)
    if args.output: args.output.parent.mkdir(parents=True,exist_ok=True); args.output.write_text(payload+"\n",encoding="utf-8")
    print(payload)

if __name__=="__main__": main()
