#!/usr/bin/env python3
"""Predeclared multi-seed C03 forecast and OOD motion stress campaign."""
from __future__ import annotations
import argparse,json,statistics
from pathlib import Path
try:
    from .run_v3_predicted_occupancy_campaign import run
except ImportError:
    from run_v3_predicted_occupancy_campaign import run

def run_campaign(seeds=(20270111,20270112,20270113,20270114,20270115),
                 scenarios=200,inflation_cells=1):
    seeds=tuple(seeds)
    if not seeds or len(set(seeds))!=len(seeds) or any(isinstance(s,bool) or not isinstance(s,int) or s<0 for s in seeds):
        raise ValueError("seeds must be unique non-negative integers")
    if isinstance(scenarios,bool) or not isinstance(scenarios,int) or scenarios<20:
        raise ValueError("scenarios must be >=20")
    runs=[]
    for seed in seeds:
        result=run(scenarios=scenarios,seed=seed,inflation_cells=inflation_cells)
        runs.append(result)
    def mean(path):
        vals=[]
        for result in runs:
            obj=result
            for key in path: obj=obj[key]
            if isinstance(obj,(int,float)): vals.append(float(obj))
        return statistics.mean(vals) if vals else None
    return {"experiment":"C03_non_oracle_prediction_multiseed_and_ood",
      "seeds":list(seeds),"scenarios_per_seed":scenarios,"inflation_cells":inflation_cells,
      "per_seed_results":runs,
      "across_seed_descriptive_means":{
        "forecast_error_cells":mean(["mean_forecast_error_cells"]),
        "predicted_planner_collision_rate":mean(["predicted_time_expanded_astar","collision_rate_among_paths"]),
        "ood_direction_reversal_error":mean(["out_of_family_motion_sensitivity","modes","direction_reversal","mean_forecast_error_cells"]),
        "ood_stop_go_error":mean(["out_of_family_motion_sensitivity","modes","stop_go","mean_forecast_error_cells"]),
        "ood_accelerating_error":mean(["out_of_family_motion_sensitivity","modes","accelerating","mean_forecast_error_cells"])},
      "limitations":["synthetic 2D grid only","constant-velocity predictor is not calibrated",
        "OOD modes are synthetic distribution shifts, not orchard motion evidence",
        "collision checks are not physical robot safety assurance","across-seed means are descriptive; no pooled inferential claim"]}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--scenarios",type=int,default=200)
    p.add_argument("--seeds",type=int,nargs="+",default=[20270111,20270112,20270113,20270114,20270115])
    p.add_argument("--inflation-cells",type=int,default=1)
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args(); result=run_campaign(a.seeds,a.scenarios,a.inflation_cells)
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2,sort_keys=True)+"\\n",encoding="utf-8")
    print(json.dumps({"seeds":result["seeds"],"scenarios_per_seed":a.scenarios,
      "mean_metrics":result["across_seed_descriptive_means"]},indent=2,sort_keys=True))
if __name__=="__main__": main()
