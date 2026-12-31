#!/usr/bin/env python3
"""Compare oracle-future and past-observation-only hazard planning (synthetic grid)."""
from __future__ import annotations
import argparse, json, math, random
from pathlib import Path
try:
    from .observed_motion_forecast import forecast_grid_occupancy
    from .time_expanded_hazard_planner import plan_time_expanded
    from .grid_hazard_planner import plan as static_plan
except ImportError:
    from observed_motion_forecast import forecast_grid_occupancy
    from time_expanded_hazard_planner import plan_time_expanded
    from grid_hazard_planner import plan as static_plan


def _scenario(index, seed, horizon=16):
    rng=random.Random(seed+index*7919)
    grid=[[False]*11 for _ in range(7)]
    for y in range(7):
        grid[y][5]=True
    grid[3][5]=False
    y0=rng.choice([2.5,3.5,4.5])
    velocity=rng.choice([-0.20,0.20])
    def centre(t): return 4.5, y0+velocity*t
    history=[{"time_s":float(t),"x_m":centre(t)[0],"y_m":centre(t)[1]} for t in (-0.5,-0.25,0.0)]
    observations=[{"track_id":"crossing-hazard","radius_m":0.25,"observations":history}]
    oracle=[]
    for step in range(horizon+1):
        _,y=centre(step*0.25)
        blocked=[]
        for gy in range(7):
            for gx in range(11):
                if math.hypot((gx+0.5)-4.5,(gy+0.5)-y)<=0.70:
                    blocked.append([gx,gy])
        oracle.append(blocked)
    return grid,[0,3],[10,3],observations,oracle


def _collides(path, schedule):
    for p in path:
        t=min(p[2],len(schedule)-1)
        if [p[0],p[1]] in schedule[t]:
            return True
    return False


def run(scenarios=200, seed=20270101):
    if isinstance(scenarios,bool) or not isinstance(scenarios,int) or scenarios<20:
        raise ValueError("scenarios must be >=20")
    rows=[]
    for i in range(scenarios):
        grid,start,goal,tracks,oracle=_scenario(i,seed)
        forecast=forecast_grid_occupancy(tracks,width=11,height=7,origin_xy_m=[0,0],
            cell_size_m=1.0,horizon_steps=len(oracle)-1,step_dt_s=.25,
            robot_radius_m=.20,safety_margin_m=.15,process_noise_m_per_sqrt_s=.02)
        if forecast["status"]!="FORECAST_READY":
            raise RuntimeError("forecast unexpectedly failed closed: "+forecast["reason"])
        static=static_plan(grid,start,goal)
        observed=plan_time_expanded(grid,start,goal,forecast["dynamic_blocked_by_t"],
            horizon=len(oracle)-1,allow_wait=True)
        oracle_plan=plan_time_expanded(grid,start,goal,oracle,horizon=len(oracle)-1,allow_wait=True)
        def path(result):
            return [[p["x"],p["y"],p["t"]] for p in result.get("path",[])]
        rows.append({"scenario_id":f"obs-v3-{seed}-{i:06d}","scene_family_id":f"obs-v3-family-{seed}-{i//4:06d}",
            "static_status":static["status"],"static_collision":_collides([[p[0],p[1],t] for t,p in enumerate(static["path"])],oracle),
            "observed_forecast_status":observed["status"],"observed_forecast_collision":_collides(path(observed),oracle),
            "observed_forecast_wait_steps":observed.get("wait_steps",0),
            "oracle_upper_bound_status":oracle_plan["status"],"oracle_upper_bound_collision":_collides(path(oracle_plan),oracle),
            "forecast_track_velocity":forecast["track_forecasts"][0]["estimated_velocity_xy_m_s"]})
    def summary(status_key,collision_key):
        found=[r for r in rows if r[status_key]=="PATH_FOUND"]
        collisions=sum(bool(r[collision_key]) for r in found)
        return {"paths_found":len(found),"scenarios":len(rows),"collisions":collisions,
            "collision_rate_among_paths":collisions/len(found) if found else None}
    return {"experiment":"V3_observation_only_motion_forecast_vs_oracle_upper_bound",
        "seed":seed,"scenarios":scenarios,
        "static_astar":summary("static_status","static_collision"),
        "observation_only_forecast_astar":summary("observed_forecast_status","observed_forecast_collision"),
        "oracle_future_upper_bound_astar":summary("oracle_upper_bound_status","oracle_upper_bound_collision"),
        "scenario_log":rows,
        "limitations":["constant-velocity hazard motion only","oracle schedule is retained only as an evaluation upper bound",
            "past-only forecast does not use future occupancy labels","2D grid proxy; no robot dynamics or continuous swept-volume proof",
            "synthetic benchmark only; not physical safety evidence"]}


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--scenarios",type=int,default=200)
    ap.add_argument("--seed",type=int,default=20270101)
    ap.add_argument("--output",type=Path,required=True)
    args=ap.parse_args()
    result=run(args.scenarios,args.seed)
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n",encoding="utf-8")
    print(json.dumps({k:v for k,v in result.items() if k!="scenario_log"},indent=2,sort_keys=True))

if __name__=="__main__":
    main()
