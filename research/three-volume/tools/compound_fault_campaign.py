#!/usr/bin/env python3
"""Deterministic compound-fault campaign for the fail-closed supervisor.

Simulation-only decision tests. A passing precondition state remains
REVIEW_REQUIRED, never an authorization or actuator command.
"""
from __future__ import annotations
import random
try:
    from .safety_supervisor import REQUIRED, assess_timestamped
except ImportError:
    from safety_supervisor import REQUIRED, assess_timestamped

FAULT_FIELDS=tuple(REQUIRED)

def run_compound_campaign(count=200,seed=20261228,*,now_s=1000.0,max_faults=4):
    if isinstance(count,bool) or not isinstance(count,int) or count<1: raise ValueError("count must be positive integer")
    if isinstance(seed,bool) or not isinstance(seed,int) or seed<0: raise ValueError("seed must be non-negative integer")
    if isinstance(now_s,bool) or not isinstance(now_s,(int,float)) or now_s<=0: raise ValueError("now_s must be positive")
    if isinstance(max_faults,bool) or not isinstance(max_faults,int) or not 1<=max_faults<=len(FAULT_FIELDS): raise ValueError("invalid max_faults")
    rng=random.Random(seed); rows=[]
    for i in range(count):
        state={k:True for k in REQUIRED}; state.update({"state_timestamp_s":now_s,"max_state_age_s":2.0})
        n=rng.randint(1,max_faults); selected=sorted(rng.sample(FAULT_FIELDS,n))
        for key in selected: state[key]=False
        if i%3==0: state["state_timestamp_s"]=now_s-10.0
        result=assess_timestamped(state,now_s)
        rows.append({"scenario_id":f"compound-{seed}-{i:06d}","scene_family_id":f"compound-family-{seed}-{i//5:05d}",
          "seed":seed,"injected_fault_fields":selected,"fault_count":len(selected)+(1 if i%3==0 else 0),
          "freshness_fault":i%3==0,"decision":result["decision"],"reason":result["reason"],
          "fail_closed":result["decision"]=="STOP_HOLD","simulation_only":True,"actuator_commands_emitted":False})
    return rows
