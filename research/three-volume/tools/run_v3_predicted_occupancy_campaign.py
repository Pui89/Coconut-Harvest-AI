#!/usr/bin/env python3
"""Non-oracle constant-velocity occupancy forecast benchmark (synthetic 2D grid)."""
from __future__ import annotations
import argparse,json,math
from pathlib import Path
try:
 from .grid_hazard_planner import plan as static_plan
 from .time_expanded_hazard_planner import plan_time_expanded
except ImportError:
 from grid_hazard_planner import plan as static_plan
 from time_expanded_hazard_planner import plan_time_expanded

def _reflect_position(position,low,high):
 span=high-low
 if span<=0: return low
 period=2*span
 q=(position-low)%period
 return low+(q if q<=span else period-q)

def _scenario_smooth(i,seed,horizon=16):
 family_index=i//4; variant=i%4
 import random
 rng=random.Random(seed+family_index*7919+variant*104729)
 grid=[[False]*11 for _ in range(7)]
 for y in range(7): grid[y][5]=True
 grid[3][5]=False
 y0=rng.randrange(0,7); direction=rng.choice([-1,1])
 schedule=[]
 for t in range(horizon+1):
  y=_reflect_position(y0+direction*t,0,6)
  schedule.append([[4,y],[5,y]])
 return grid,[0,3],[10,3],schedule

def _predict_from_two_observations(observations,*,horizon,width,height,inflation_cells=1):
 if not isinstance(width,int) or isinstance(width,bool) or width<6:
  raise ValueError("width must be an integer >=6")
 if not isinstance(height,int) or isinstance(height,bool) or height<1:
  raise ValueError("height must be a positive integer")
 if not isinstance(observations,(list,tuple)) or len(observations)!=2:
  raise ValueError("predictor accepts exactly two observed frames")
 if isinstance(horizon,bool) or not isinstance(horizon,int) or horizon<1:
  raise ValueError("horizon must be >=1")
 if isinstance(inflation_cells,bool) or not isinstance(inflation_cells,int) or inflation_cells<0:
  raise ValueError("inflation_cells must be a non-negative integer")
 def obs(frame,index):
  if not isinstance(frame,(list,tuple)):
   raise ValueError(f"observation frame {index} must be a sequence")
  by_x={}
  for point in frame:
   if not isinstance(point,(list,tuple)) or len(point)!=2:
    raise ValueError(f"observation frame {index} contains an invalid cell")
   x,y=point
   if any(isinstance(v,bool) or not isinstance(v,int) for v in (x,y)):
    raise ValueError(f"observation frame {index} cells must use integer coordinates")
   if x not in (4,5) or not 0<=y<height:
    raise ValueError(f"observation frame {index} contains an out-of-domain obstacle cell")
   if x in by_x:
    raise ValueError(f"observation frame {index} contains duplicate obstacle columns")
   by_x[x]=y
  if set(by_x)!={4,5}:
   raise ValueError(f"observation frame {index} must observe both obstacle columns 4 and 5")
  return (by_x[4]+by_x[5])/2.0
 y0,y1=obs(observations[0],0),obs(observations[1],1)
 velocity=y1-y0
 predicted=[]
 for step in range(horizon+1):
  y=int(round(_reflect_position(y1+velocity*step,0,height-1)))
  cells=[]
  for x in (4,5):
   for dy in range(-inflation_cells,inflation_cells+1):
    yy=y+dy
    if 0<=yy<height: cells.append([x,yy])
  predicted.append(cells)
 return predicted,{"observed_y_t0":y0,"observed_y_t1":y1,
  "estimated_velocity_cells_per_step":velocity,"inflation_cells":inflation_cells,
  "prediction_assumption":"constant velocity with deterministic boundary reflection; fixed spatial inflation; no calibrated probability bound"}
def _collision(path,schedule):
 """Score a path whose first point is at schedule time t=0."""
 return any(step<len(schedule) and point in schedule[step] for step,point in enumerate(path))

def _scenario_ood(i,seed,mode,horizon=16):
 """Generate held-out motion regimes outside the bounded-reflection predictor model."""
 import random
 rng=random.Random(seed+i*104729)
 grid=[[False]*11 for _ in range(7)]
 for y in range(7): grid[y][5]=True
 grid[3][5]=False
 y=float(rng.randrange(1,6)); direction=float(rng.choice([-1,1])); velocity=direction
 schedule=[]
 for t in range(horizon+1):
  if mode=="direction_reversal" and t==2: velocity=-velocity
  if mode=="accelerating" and t>=2: velocity+=0.5*direction
  cell_y=max(0,min(6,int(round(y))))
  schedule.append([[4,cell_y],[5,cell_y]])
  if mode!="stop_go" or t%4 in (0,1): y+=velocity
 return grid,[0,3],[10,3],schedule

def run_ood_motion_sensitivity(scenarios_per_mode=20,seed=20270121,inflation_cells=1):
 """Stress the reflection predictor against direction-reversal, stop-go and acceleration."""
 if isinstance(scenarios_per_mode,bool) or not isinstance(scenarios_per_mode,int) or scenarios_per_mode<2:
  raise ValueError("scenarios_per_mode must be >=2")
 if isinstance(seed,bool) or not isinstance(seed,int) or seed<0:
  raise ValueError("seed must be non-negative")
 if isinstance(inflation_cells,bool) or not isinstance(inflation_cells,int) or inflation_cells<0:
  raise ValueError("inflation_cells must be non-negative")
 modes=("direction_reversal","stop_go","accelerating"); report={}
 for mode_index,mode in enumerate(modes):
  rows=[]
  for i in range(scenarios_per_mode):
   grid,start,goal,full=_scenario_ood(i,seed+mode_index*100003,mode)
   predicted,meta=_predict_from_two_observations(full[:2],horizon=len(full)-2,
      width=len(grid[0]),height=len(grid),inflation_cells=inflation_cells)
   actual=full[1:]; errors=[]
   for step,frame in enumerate(predicted):
    predicted_y=sum(p[1] for p in frame)/len(frame)
    actual_y=sum(p[1] for p in full[step+1])/len(full[step+1])
    errors.append(abs(predicted_y-actual_y))
   forecast=plan_time_expanded(grid,start,goal,predicted,horizon=len(predicted)-1,allow_wait=True)
   path=[[p["x"],p["y"]] for p in forecast["path"]]
   rows.append({"scenario_id":f"v3-ood-{seed}-{mode}-{i:04d}",
    "scene_family_id":f"v3-ood-family-{seed}-{mode}-{i//4:04d}",
    "mean_abs_forecast_error_cells":sum(errors)/len(errors),
    "max_abs_forecast_error_cells":max(errors),"planner_status":forecast["status"],
    "actual_future_collision":_collision(path,actual)})
  found=[r for r in rows if r["planner_status"]=="PATH_FOUND"]
  collisions=sum(bool(r["actual_future_collision"]) for r in found)
  report[mode]={"scenarios":len(rows),"scenario_families":math.ceil(len(rows)/4),
   "mean_forecast_error_cells":sum(r["mean_abs_forecast_error_cells"] for r in rows)/len(rows),
   "max_forecast_error_cells":max(r["max_abs_forecast_error_cells"] for r in rows),
   "paths_found":len(found),"no_path":len(rows)-len(found),
   "actual_future_collisions":collisions,
   "collision_rate_among_paths":collisions/len(found) if found else None,
   "scenario_log":rows}
 return {"experiment":"V3_predictor_out_of_family_motion_sensitivity","seed":seed,
  "scenarios_per_mode":scenarios_per_mode,"modes":report,
  "interpretation":"Motion regimes intentionally violate the bounded constant-velocity reflection assumption; results quantify synthetic distribution-shift sensitivity only."}

def _collision_static_path_from_t0(path,schedule_from_t1):
 """Score a static A* path against future occupancy from physical t=1.

 Static A* returns [position(t=0), position(t=1), ...] and has no
 time dimension. After reaching its goal, assume the robot remains there
 for the rest of the evaluation horizon rather than silently ending scoring.
 """
 if not path or not schedule_from_t1:
  return False
 future=list(path[1:])
 if len(future)<len(schedule_from_t1):
  future.extend([path[-1]]*(len(schedule_from_t1)-len(future)))
 return _collision(future[:len(schedule_from_t1)],schedule_from_t1)
def _summary(rows,status_key,collision_key):
 selected=[r for r in rows if r[status_key]=="PATH_FOUND"]; collisions=sum(bool(r[collision_key]) for r in selected)
 return {"paths_found":len(selected),"no_path":len(rows)-len(selected),"actual_future_collisions":collisions,
  "collision_rate_among_paths":collisions/len(selected) if selected else None}
def run(scenarios=200,seed=20261231,inflation_cells=1):
 if isinstance(scenarios,bool) or not isinstance(scenarios,int) or scenarios<20: raise ValueError("scenarios must be >=20")
 if isinstance(seed,bool) or not isinstance(seed,int) or seed<0: raise ValueError("seed must be non-negative")
 if isinstance(inflation_cells,bool) or not isinstance(inflation_cells,int) or inflation_cells<0: raise ValueError("inflation_cells must be non-negative")
 rows=[]; errors=[]
 for i in range(scenarios):
  grid,start,goal,full=_scenario_smooth(i,seed); actual=full[1:]; horizon=len(actual)-1
  predicted,meta=_predict_from_two_observations(full[:2],horizon=len(full)-2,width=len(grid[0]),height=len(grid),inflation_cells=inflation_cells)
  forecast_errors=[]
  for step,frame in enumerate(predicted):
   predicted_y=sum(p[1] for p in frame)/len(frame)
   actual_y=sum(p[1] for p in full[step+1] if p[0] in (4,5))/2
   forecast_errors.append(abs(predicted_y-actual_y))
  meta["mean_abs_y_forecast_error_cells"]=sum(forecast_errors)/len(forecast_errors)
  meta["max_abs_y_forecast_error_cells"]=max(forecast_errors)
  static=static_plan(grid,start,goal)
  oracle=plan_time_expanded(grid,start,goal,actual,horizon=horizon,allow_wait=True)
  forecast=plan_time_expanded(grid,start,goal,predicted,horizon=horizon,allow_wait=True)
  op=[[p["x"],p["y"]] for p in oracle["path"]]; fp=[[p["x"],p["y"]] for p in forecast["path"]]
  rows.append({"scenario_id":f"v3-predict-{seed}-{i:06d}","scene_family_id":f"v3-predict-family-{seed}-{i//4:06d}",
   "static_status":static["status"],"static_actual_collision":_collision_static_path_from_t0(static["path"],actual),
   "oracle_status":oracle["status"],"oracle_actual_collision":_collision(op,actual),
   "predicted_status":forecast["status"],"predicted_actual_collision":_collision(fp,actual),"forecast":meta})
  errors.append(meta["mean_abs_y_forecast_error_cells"])
 return {"experiment":"V3_non_oracle_constant_velocity_occupancy_forecast","seed":seed,"scenarios":scenarios,
  "scenario_families":math.ceil(scenarios/4),"prediction_inputs":"only obstacle positions at t=0 and t=1; no future occupancy supplied to predictor",
  "planning_origin":"static A* path starts at t=0 and is scored from path index 1 against occupancy t=1 onward; time-expanded planners start at schedule t=0 representing physical t=1","predictor":"constant-velocity extrapolation with boundary-reflection model and fixed spatial occupancy inflation",
  "scenario_motion_model":"bounded-speed one-dimensional reflection between grid boundaries; predictor receives only two observed positions",
  "inflation_cells":inflation_cells,"mean_forecast_error_cells":sum(errors)/len(errors),"max_forecast_error_cells":max(errors),
  "static_astar":_summary(rows,"static_status","static_actual_collision"),
  "oracle_time_expanded_astar":_summary(rows,"oracle_status","oracle_actual_collision"),
  "predicted_time_expanded_astar":_summary(rows,"predicted_status","predicted_actual_collision"),
  "out_of_family_motion_sensitivity":run_ood_motion_sensitivity(
   scenarios_per_mode=max(2,scenarios//10),seed=seed+100000,inflation_cells=inflation_cells),
  "limitations":["synthetic 2D grid and prescribed moving obstacles","boundary-reflection predictor is evaluated only against the declared bounded-speed synthetic motion family; it is not a validated orchard motion model",
   "fixed cell inflation is not a calibrated probability bound","oracle planner is an upper-bound comparator only",
   "no robot footprint, 3D kinematics, dynamics, perception or physical validation",
   "out-of-family motion tests are synthetic shift tests, not a calibrated uncertainty or real orchard motion model"],"scenario_log":rows}
def main():
 p=argparse.ArgumentParser(description=__doc__); p.add_argument("--scenarios",type=int,default=200); p.add_argument("--seed",type=int,default=20261231)
 p.add_argument("--inflation-cells",type=int,default=1); p.add_argument("--output",type=Path,required=True); a=p.parse_args()
 r=run(a.scenarios,a.seed,a.inflation_cells); a.output.parent.mkdir(parents=True,exist_ok=True)
 a.output.write_text(json.dumps(r,indent=2,sort_keys=True)+"\n",encoding="utf-8")
 summary={k:v for k,v in r.items() if k not in ("scenario_log","out_of_family_motion_sensitivity")}
 summary["out_of_family_motion_sensitivity"]={mode:{k:v for k,v in value.items() if k!="scenario_log"}
   for mode,value in r["out_of_family_motion_sensitivity"]["modes"].items()}
 print(json.dumps(summary,indent=2,sort_keys=True))
if __name__=="__main__": main()
