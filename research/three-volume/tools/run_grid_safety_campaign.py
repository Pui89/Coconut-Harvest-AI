#!/usr/bin/env python3
"""Run a deterministic 2D grid hazard/replan/fault campaign; simulation only."""
from __future__ import annotations
import argparse,json,math,random
from pathlib import Path
try:
    from .grid_hazard_planner import plan
    from .safety_supervisor import recovery_transition
except ImportError:
    from grid_hazard_planner import plan
    from safety_supervisor import recovery_transition

FAULTS=("sensor_fault","stale_state","localization_jump","obstacle","communications_loss","emergency_stop","unknown_event")

def run_campaign(count=120,seed=20261228,*,width=12,height=12,obstacle_probability=0.10,cell_size_m=0.25,footprint_radius_cells=1):
    if count<1 or seed<0 or width<4 or height<4 or not 0<=obstacle_probability<0.35 or cell_size_m<=0:
        raise ValueError("invalid campaign configuration")
    rng=random.Random(seed); rows=[]; start=[0,0]; goal=[width-1,height-1]
    for i in range(count):
        grid=[[rng.random()<obstacle_probability for _ in range(width)] for _ in range(height)]
        grid[start[1]][start[0]]=False; grid[goal[1]][goal[0]]=False
        # Keep a clear perimeter corridor so the baseline map has a known feasible route.
        for x in range(width): grid[0][x]=False
        for y in range(height): grid[y][width-1]=False
        initial=plan(grid,start,goal,footprint_radius_cells=footprint_radius_cells)
        dynamic_cell=None; replanned={"status":"NO_PATH","path":[],"cost":None}
        if initial["status"]=="PATH_FOUND" and len(initial["path"])>3:
            dynamic_cell=initial["path"][len(initial["path"])//2]
            grid[dynamic_cell[1]][dynamic_cell[0]]=True
            replanned=plan(grid,start,goal,footprint_radius_cells=footprint_radius_cells)
        fault=rng.choice(FAULTS) if rng.random()<0.45 else None
        fault_decision=recovery_transition(fault) if fault else None
        path=replanned["path"] if dynamic_cell else initial["path"]
        path_clear=all(not grid[y][x] for x,y in path)
        collision=bool(path) and not path_clear
        if fault_decision=="STOP_HOLD" or replanned["status"]!="PATH_FOUND" or collision:
            decision="STOP_HOLD"
        else:
            decision="PATH_VERIFIED_SIMULATION"
        blocked=[(x,y) for y,row in enumerate(grid) for x,v in enumerate(row) if v]
        clearance=None
        if path and blocked:
            clearance=max(0.0,min(math.dist((x,y),b) for x,y in path for b in blocked)*cell_size_m-footprint_radius_cells*cell_size_m)
        rows.append({"scenario_id":f"grid-{seed}-{i:06d}","scene_family_id":f"grid-family-{seed}-{i//5:05d}",
          "seed":seed,"hazard_present":dynamic_cell is not None,"dynamic_hazard_cell":dynamic_cell,
          "fault_injected":fault is not None,"fault_event":fault,"fault_detected":fault is not None and fault_decision=="STOP_HOLD",
          "safe_stop":decision=="STOP_HOLD","decision":decision,"recovery_attempted":False,"recovery_success":False,
          "collision":collision,"exclusion_zone_violation":False,"minimum_clearance_m":clearance,
          "initial_path_found":initial["status"]=="PATH_FOUND","replanned_path_found":replanned["status"]=="PATH_FOUND",
          "path_cells":path,"path_clear_after_update":path_clear,"cell_size_m":cell_size_m,"footprint_radius_cells":footprint_radius_cells,
          "simulation_only":True,"actuator_commands_emitted":False})
    return rows

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--count",type=int,default=120); ap.add_argument("--seed",type=int,default=20261228); ap.add_argument("--output",type=Path,required=True)
    a=ap.parse_args(); rows=run_campaign(a.count,a.seed); a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text("".join(json.dumps(r,sort_keys=True,separators=(",",":"))+"\n" for r in rows),encoding="utf-8")
    print(json.dumps({"scenarios":len(rows),"output":str(a.output),"simulation_only":True,"actuator_commands_emitted":False}))
if __name__=="__main__": main()
