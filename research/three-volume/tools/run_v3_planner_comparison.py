#!/usr/bin/env python3
"""Paired comparison of static A*, time-expanded A* with/without waiting.

All planners receive the same static map and scenario; only the time-expanded
variants receive future occupancy. Discrete grid simulation only.
"""
from __future__ import annotations
import argparse,hashlib,json,math,random
from pathlib import Path
try:
 from .grid_hazard_planner import plan as static_plan
 from .time_expanded_hazard_planner import plan_time_expanded
 from .non_oracle_hazard_predictor import predict_occupancy
except ImportError:
 from grid_hazard_planner import plan as static_plan
 from time_expanded_hazard_planner import plan_time_expanded
 from non_oracle_hazard_predictor import predict_occupancy

def _wilson(successes,total,z=1.96):
 if total<=0: return None
 p=successes/total; den=1+z*z/total
 centre=(p+z*z/(2*total))/den
 half=z*math.sqrt(p*(1-p)/total+z*z/(4*total*total))/den
 return [max(0.0,centre-half),min(1.0,centre+half)]

def _family_cluster_collision_bootstrap(rows, status_key, collision_key, *, seed, replicates=2000):
 """Percentile CI resampling scenario families, not correlated scenarios."""
 groups={}
 for row in rows:
  groups.setdefault(row["scene_family_id"],[]).append(row)
 families=sorted(groups)
 if len(families)<2:
  return {"status":"insufficient_families","families":len(families)}
 rng=random.Random(seed); rates=[]
 for _ in range(replicates):
  draw=[families[rng.randrange(len(families))] for _ in families]
  sample=[row for family in draw for row in groups[family] if row[status_key]=="PATH_FOUND"]
  if sample:
   rates.append(sum(bool(row[collision_key]) for row in sample)/len(sample))
 rates.sort()
 def q(p):
  return rates[min(len(rates)-1,max(0,math.ceil(p*len(rates))-1))] if rates else None
 return {"method":"scene_family_cluster_percentile_bootstrap","families":len(families),
  "replicates":replicates,"collision_rate_95_interval":[q(.025),q(.975)],
  "valid_replicates":len(rates)}

def _scenario(i,seed,horizon=16):
 family_index=i//4; variant=i%4
 rng=random.Random(seed+family_index*7919); grid=[[False]*11 for _ in range(7)]
 # Fixed side walls and a narrow passage; the dynamic hazard crosses the direct route.
 for y in range(7): grid[y][5]=True
 grid[3][5]=False
 schedule=[[] for _ in range(horizon+1)]
 y0=rng.choice([1,2,4,5]); direction=rng.choice([-1,1])
 for t in range(horizon+1):
  y=max(0,min(6,y0+direction*((t+variant)%5-2)))
  schedule[t]=[[4,y],[5,y]]
 return grid,[0,3],[10,3],schedule
def _collides(path,schedule,offset=0):
 for step,p in enumerate(path):
  t=min(step+offset,len(schedule)-1)
  if p in schedule[t]: return True
 return False
def run(scenarios=200,seed=20261229):
 if isinstance(scenarios,bool) or not isinstance(scenarios,int) or scenarios<20: raise ValueError("scenarios must be >=20")
 rows=[]
 for i in range(scenarios):
  grid,start,goal,schedule=_scenario(i,seed)
  static=static_plan(grid,start,goal)
  # The first two occupancy observations are the only predictor inputs.
  history=[{"t":0,"cells":schedule[0]},{"t":1,"cells":schedule[1]}]
  forecast=predict_occupancy(history,horizon=len(schedule)-2,uncertainty_growth=0.5,max_uncertainty_radius=2)
  future_truth=schedule[2:]
  oracle=plan_time_expanded(grid,start,goal,future_truth,horizon=len(future_truth)-1,allow_wait=True)
  if forecast["status"]=="PREDICTED":
   predicted=plan_time_expanded(grid,start,goal,forecast["predicted_blocked_by_t"],horizon=len(forecast["predicted_blocked_by_t"])-1,allow_wait=True)
  else:
   predicted={"status":"NO_PATH","path":[],"reason":"predictor_abstained_fail_closed"}
  static_path=static["path"]
  oracle_path=[[p["x"],p["y"]] for p in oracle["path"]]
  predicted_path=[[p["x"],p["y"]] for p in predicted["path"]]
  rows.append({"scenario_id":f"v3-{seed}-{i:06d}","scene_family_id":f"v3-family-{seed}-{i//4:06d}",
   "family_variant":i%4,"predictor_status":forecast["status"],
   "predictor_uses_future_occupancy":forecast["uses_future_occupancy"],
   "static_status":static["status"],"static_dynamic_collision":_collides(static_path,schedule,offset=2),
   "oracle_diagnostic_status":oracle["status"],"oracle_diagnostic_collision":_collides(oracle_path,future_truth),
   "non_oracle_status":predicted["status"],"non_oracle_collision":_collides(predicted_path,future_truth),
   "non_oracle_wait_steps":predicted.get("wait_steps",0)})
 def summary(status,collision):
  selected=[r for r in rows if r[status]=="PATH_FOUND"]
  return {"scenarios":len(rows),"paths_found":len(selected),"dynamic_collisions":sum(r[collision] for r in selected),
   "collision_rate_among_found":sum(r[collision] for r in selected)/len(selected) if selected else None,"collision_rate_wilson_95":_wilson(sum(r[collision] for r in selected),len(selected))}
 return {"experiment":"V3_paired_dynamic_planner_comparison","seed":seed,"scenarios":scenarios,
  "static_astar":summary("static_status","static_dynamic_collision"),
  "oracle_future_occupancy_diagnostic":summary("oracle_diagnostic_status","oracle_diagnostic_collision"),
  "non_oracle_constant_velocity_predictor":summary("non_oracle_status","non_oracle_collision"),
  "family_cluster_bootstrap_95":{
   "static_astar":_family_cluster_collision_bootstrap(rows,"static_status","static_dynamic_collision",seed=seed+11),
   "oracle_future_occupancy_diagnostic":_family_cluster_collision_bootstrap(rows,"oracle_diagnostic_status","oracle_diagnostic_collision",seed=seed+13),
   "non_oracle_constant_velocity_predictor":_family_cluster_collision_bootstrap(rows,"non_oracle_status","non_oracle_collision",seed=seed+17)},
  "scenario_log":rows,
  "limitations":["oracle diagnostic receives future occupancy; it is not an implementable predictor",
   "non-oracle predictor uses only two past observations and a constant-velocity baseline","discrete grid only; no robot kinematics or swept-volume proof",
   "not physical safety evidence or an estimate of real-world collision risk"]}
def main():
 p=argparse.ArgumentParser(description=__doc__); p.add_argument("--scenarios",type=int,default=200); p.add_argument("--seed",type=int,default=20261229); p.add_argument("--output",type=Path,required=True)
 a=p.parse_args(); r=run(a.scenarios,a.seed); a.output.parent.mkdir(parents=True,exist_ok=True); a.output.write_text(json.dumps(r,indent=2,sort_keys=True)+"\n",encoding="utf-8"); print(json.dumps({k:v for k,v in r.items() if k!="scenario_log"},indent=2,sort_keys=True))
if __name__=="__main__": main()
