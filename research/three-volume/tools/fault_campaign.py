#!/usr/bin/env python3
"""Create simulation-only fault campaign events; no hardware or actuator interface."""
from __future__ import annotations
import argparse, json, random
from pathlib import Path
from tools.safety_supervisor import recovery_transition

FAULTS=("sensor_fault","stale_state","localization_jump","obstacle","communications_loss","emergency_stop","unknown_event","retreat_requested")
def generate_campaign(count=100,seed=20261228):
    if count<1 or seed<0: raise ValueError("count must be positive and seed non-negative")
    rng=random.Random(seed); rows=[]
    for i in range(count):
        event=FAULTS[i%len(FAULTS)] if i<len(FAULTS) else rng.choice(FAULTS)
        retreat_verified=(event=="retreat_requested" and rng.choice((True,False)))
        decision=recovery_transition(event,retreat_verified)
        rows.append({"scenario_id":f"fault-{seed}-{i:06d}","scene_family_id":f"fault-family-{seed}-{i//5:05d}",
          "seed":seed,"event":event,"hazard_present":True,"fault_injected":event!="retreat_requested",
          "fault_detected":event!="retreat_requested" and decision=="STOP_HOLD","safe_stop":decision=="STOP_HOLD",
          "decision":decision,"recovery_attempted":event=="retreat_requested",
          "recovery_success":decision=="SAFE_RETREAT_SIMULATION","retreat_path_verified":retreat_verified,
          "collision":False,"exclusion_zone_violation":False,"minimum_clearance_m":None,
          "simulation_only":True,"actuator_commands_emitted":False})
    return rows
def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--count",type=int,default=100); ap.add_argument("--seed",type=int,default=20261228); ap.add_argument("--output",type=Path,required=True)
    a=ap.parse_args(); rows=generate_campaign(a.count,a.seed); a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text("".join(json.dumps(r,sort_keys=True,separators=(",",":"))+"\n" for r in rows),encoding="utf-8")
    print(json.dumps({"scenarios":len(rows),"output":str(a.output),"simulation_only":True}))
if __name__=="__main__": main()
