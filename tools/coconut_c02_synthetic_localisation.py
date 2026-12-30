#!/usr/bin/env python3
"""Deterministic synthetic RGB-D C02 localisation benchmark; simulator GT only."""
from __future__ import annotations
import argparse,csv,json,math,random
from pathlib import Path
import numpy as np
from tools.coconut_c02_localisation import localise
def run(output,scenes=240,seed=8904):
 rng=random.Random(seed);K=np.array([[900.,0,640.],[0,900.,360.],[0,0,1.]])
 yaw=.12;c,s=math.cos(yaw),math.sin(yaw);T=np.eye(4);T[:3,:3]=np.array([[c,0,s],[0,1,0],[-s,0,c]]);T[:3,3]=[0.,-2.,2.]
 rows=[];errors=[];covered=[];faults={}
 for i in range(scenes):
  gt=np.array([rng.uniform(-3,3),rng.uniform(0,8),rng.uniform(3,12)])
  cam=np.linalg.inv(T)@np.r_[gt,1.];x,y,z=cam[:3]
  if z<=.5:continue
  u=K[0,0]*x/z+K[0,2]+rng.gauss(0,.8);v=K[1,1]*y/z+K[1,2]+rng.gauss(0,.8)
  depth=z+rng.gauss(0,.015);fault="none"
  if i%31==0:fault="depth_dropout";depth=None
  elif i%37==0:fault="stale_timestamp"
  elif i%41==0:fault="occlusion"; 
  faults[fault]=faults.get(fault,0)+1
  r=localise(u,v,depth,K,T,sigma_pixel=.8,sigma_depth_m=.015,sigma_translation_m=.005,sigma_rotation_rad=.002,
    image_width=1280,image_height=720,occlusion_fraction=.9 if fault=="occlusion" else .1,
    timestamp_age_s=.5 if fault=="stale_timestamp" else .03)
  estimate=r.get("world_xyz_m");err=None;cover=None
  if estimate is not None:
   e=float(np.linalg.norm(np.array(estimate)-gt));errors.append(e);err=e
   C=np.array(r["covariance_world_m2"]);maha=float((np.array(estimate)-gt)@np.linalg.pinv(C)@(np.array(estimate)-gt));cover=maha<=7.8147279;covered.append(cover)
  rows.append({"scene_id":f"c02-rgbd-{i:05d}","gt_world_xyz_m":gt.round(6).tolist(),"pixel_uv": [round(u,4),round(v,4)],
    "depth_m":None if depth is None else round(depth,5),"fault":fault,"status":r["status"],"estimate_world_xyz_m":estimate,
    "position_error_m":None if err is None else round(err,6),"within_95pct_3d_covariance":cover,
    "covariance_world_m2":r.get("covariance_world_m2")})
 out=Path(output);out.parent.mkdir(parents=True,exist_ok=True)
 out.write_text(json.dumps({"schema":"pui89-c02-rgbd-localisation-autogt-v1","seed":seed,"scene_count":len(rows),"intrinsics":K.tolist(),"world_from_camera":T.tolist(),"fault_counts":faults,"valid_estimate_count":len(errors),
  "position_error_m":{"mean":sum(errors)/len(errors) if errors else None,"median":float(np.median(errors)) if errors else None,"p95":float(np.percentile(errors,95)) if errors else None},
  "empirical_95pct_covariance_coverage":sum(covered)/len(covered) if covered else None,"records":rows,
  "claim_limit":"Synthetic pinhole RGB-D only. Not measured camera performance, orchard localisation, target detection, reachability or safety."},indent=2)+"\n",encoding="utf-8")
 return {"scenes":len(rows),"valid_estimates":len(errors),"faults":faults,"output":str(out)}
def main():
 p=argparse.ArgumentParser();p.add_argument("--output",default="reports/coconut_c02_rgbd_localisation_autogt.json");p.add_argument("--scenes",type=int,default=240);p.add_argument("--seed",type=int,default=8904);a=p.parse_args();print(json.dumps(run(a.output,a.scenes,a.seed),indent=2));return 0
if __name__=="__main__":raise SystemExit(main())
