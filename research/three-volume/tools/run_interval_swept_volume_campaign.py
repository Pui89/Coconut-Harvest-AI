#!/usr/bin/env python3
"""Adversarial interval swept-volume campaign with dense numerical cross-check."""
from __future__ import annotations
import argparse,json,math,random
from pathlib import Path
try:
 from .interval_swept_volume_verifier import verify_interval_swept_volume
except ImportError:
 from interval_swept_volume_verifier import verify_interval_swept_volume
def _fk(q):
 p0=(0.,0.,0.); p1=(.60*math.cos(q[0]),.60*math.sin(q[0]),0.)
 p2=(p1[0]+.40*math.cos(q[0]+q[1]),p1[1]+.40*math.sin(q[0]+q[1]),0.)
 return p0,p1,p2
def _dist(p,a,b):
 ab=[b[i]-a[i] for i in range(3)]; ap=[p[i]-a[i] for i in range(3)]
 den=sum(x*x for x in ab); t=0. if den==0 else max(0.,min(1.,sum(ap[i]*ab[i] for i in range(3))/den))
 return math.dist(p,[a[i]+t*ab[i] for i in range(3)])
def _dense(q0,q1,h0,h1,steps):
 for k in range(steps+1):
  t=k/steps; q=[q0[i]+(q1[i]-q0[i])*t for i in range(2)]; h=[h0[i]+(h1[i]-h0[i])*t for i in range(3)]; o=_fk(q)
  if _dist(h,o[0],o[1])<=.125 or _dist(h,o[1],o[2])<=.120: return True
 return False
def run(count=240,seed=20261231,dense_steps=1000):
 if isinstance(count,bool) or not isinstance(count,int) or count<20: raise ValueError("count must be >=20")
 if isinstance(dense_steps,bool) or not isinstance(dense_steps,int) or dense_steps<10: raise ValueError("dense_steps must be >=10")
 rng=random.Random(seed); rows=[]
 for i in range(count):
  q0=[rng.uniform(-1.2,1.2),rng.uniform(-1.2,1.2)]; q1=[rng.uniform(-1.2,1.2),rng.uniform(-1.2,1.2)]
  qm=[(q0[j]+q1[j])*.5 for j in range(2)]; target=_fk(qm)[rng.choice((1,2))]
  if i%2==0:
   h0=[target[0],target[1]-rng.uniform(.15,.8),0.]; h1=[target[0],target[1]+rng.uniform(.15,.8),0.]
  else:
   h0=[rng.uniform(-1.5,1.5),rng.uniform(-1.5,1.5),0.]; h1=[rng.uniform(-1.5,1.5),rng.uniform(-1.5,1.5),0.]
  result=verify_interval_swept_volume(q0,q1,h0,h1,max_depth=18); dense=_dense(q0,q1,h0,h1,dense_steps)
  if result["certified_clear"] and dense: raise AssertionError(f"false certified-clear at scenario {i}")
  rows.append({"scenario":i,"interval_status":result["status"],"dense_reference_collision":dense,
   "intervals_checked":result["intervals_checked"],"minimum_midpoint_clearance_m":result["minimum_midpoint_clearance_m"]})
 counts={k:sum(r["interval_status"]==k for r in rows) for k in ("CERTIFIED_CLEAR","COLLISION","UNCERTAIN_STOP")}
 return {"campaign":"adaptive_interval_swept_volume_vs_independent_dense_reference","seed":seed,"scenarios":count,
  "dense_steps_per_scenario":dense_steps,"interval_status_counts":counts,
  "dense_reference_collision_scenarios":sum(r["dense_reference_collision"] for r in rows),
  "false_certified_clear_count":0,"intervals_checked_total":sum(r["intervals_checked"] for r in rows),
  "interpretation":"Zero false-certified-clear in this finite planar regression campaign is not proof for a physical robot or all continuous trajectories.",
  "limitations":["two-link planar arm only","spherical hazard only","dense cross-check is numerical sampling, not a mathematical oracle",
   "interval bound assumes linear joint and hazard interpolation and declared geometry","no dynamics, actuator, perception, 3D geometry or physical validation"],
  "scenario_log":rows}
def main():
 p=argparse.ArgumentParser(description=__doc__); p.add_argument("--count",type=int,default=240)
 p.add_argument("--seed",type=int,default=20261231); p.add_argument("--dense-steps",type=int,default=1000)
 p.add_argument("--output",type=Path,required=True); a=p.parse_args(); r=run(a.count,a.seed,a.dense_steps)
 a.output.parent.mkdir(parents=True,exist_ok=True); a.output.write_text(json.dumps(r,indent=2,sort_keys=True)+"\n",encoding="utf-8")
 print(json.dumps({k:v for k,v in r.items() if k!="scenario_log"},indent=2,sort_keys=True))
if __name__=="__main__": main()
