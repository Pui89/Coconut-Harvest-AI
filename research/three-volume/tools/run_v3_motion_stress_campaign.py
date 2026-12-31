#!/usr/bin/env python3
"""Stress C03 observation forecasting under acceleration, turning, missed detections and ID switches."""
from __future__ import annotations
import argparse,json,math,statistics
from pathlib import Path
try:
    from .observed_motion_forecast import forecast_grid_occupancy
except ImportError:
    from observed_motion_forecast import forecast_grid_occupancy

KINDS=("constant_velocity","acceleration","turning","missed_detection","track_switch")

def _position(kind,t):
    if kind=="constant_velocity": return [0.15*t,0.35]
    if kind=="acceleration": return [0.10*t+0.05*t*t,0.30+0.02*t*t]
    if kind=="turning": return [0.15*t,0.25+0.03*t*t]
    return [0.10*t,0.30]

def run(scenarios=100,seed=20270101):
    if isinstance(scenarios,bool) or not isinstance(scenarios,int) or scenarios<20:
        raise ValueError("scenarios must be >=20")
    rows=[]
    for i in range(scenarios):
        kind=KINDS[i%len(KINDS)]
        times=[0.0,0.4,0.8]
        if kind=="missed_detection": times=[0.0,0.1,1.0]
        observations=[]
        for j,t in enumerate(times):
            x,y=_position(kind,t)
            obs={"time_s":t,"x_m":x,"y_m":y}
            if kind=="track_switch": obs["track_id"]="track-B" if j==2 else "track-A"
            observations.append(obs)
        model="constant_acceleration" if kind in ("acceleration","turning") else "constant_velocity"
        result=forecast_grid_occupancy([{"track_id":"track-A","radius_m":0.10,"observations":observations}],
            width=40,height=40,origin_xy_m=[-1,-1],cell_size_m=.1,horizon_steps=4,step_dt_s=.25,
            robot_radius_m=.08,safety_margin_m=.05,process_noise_m_per_sqrt_s=.01,
            motion_model=model,max_observation_gap_s=.5)
        row={"scenario_id":f"v3-motion-{seed}-{i:05d}","scene_family_id":f"v3-motion-family-{seed}-{i//5:05d}",
             "motion_type":kind,"motion_model":model,"status":result["status"],"reason":result["reason"]}
        if result["status"]=="FORECAST_READY":
            pred=result["track_forecasts"][0]["predicted_centres_xy_m"][-1]
            truth=_position(kind,1.8)
            row["horizon_error_m"]=math.dist(pred,truth)
            row["estimated_velocity_xy_m_s"]=result["track_forecasts"][0]["estimated_velocity_xy_m_s"]
            row["estimated_acceleration_xy_m_s2"]=result["track_forecasts"][0]["estimated_acceleration_xy_m_s2"]
        else:
            row["horizon_error_m"]=None
        rows.append(row)
    by_type={}
    for kind in KINDS:
        subset=[r for r in rows if r["motion_type"]==kind]
        ready=[r for r in subset if r["status"]=="FORECAST_READY"]
        errors=[r["horizon_error_m"] for r in ready if r["horizon_error_m"] is not None]
        by_type[kind]={"scenarios":len(subset),"forecast_ready":len(ready),
            "stop_hold":len(subset)-len(ready),
            "mean_horizon_error_m":statistics.mean(errors) if errors else None,
            "p95_horizon_error_m":sorted(errors)[math.ceil(.95*len(errors))-1] if errors else None,
            "expected_fail_closed":kind in ("missed_detection","track_switch"),
            "fail_closed_observed":all(r["status"]=="STOP_HOLD" for r in subset) if kind in ("missed_detection","track_switch") else None}
    return {"experiment":"C03_motion_model_and_tracking_stress","seed":seed,"scenarios":scenarios,
        "by_motion_type":by_type,"scenario_log":rows,
        "limitations":["synthetic 2D tracks only","quadratic constant-acceleration fit is not a general turning-motion model",
          "missed detections are handled by maximum observation-gap STOP_HOLD, not learned track recovery",
          "track switching is detected only when observation identity metadata changes",
          "not robot dynamics, physical collision safety, or field perception validation"]}

def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument("--scenarios",type=int,default=100)
    ap.add_argument("--seed",type=int,default=20270101); ap.add_argument("--output",type=Path,required=True)
    a=ap.parse_args(); result=run(a.scenarios,a.seed); a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n",encoding="utf-8")
    print(json.dumps(result["by_motion_type"],indent=2,sort_keys=True))
if __name__=="__main__": main()
