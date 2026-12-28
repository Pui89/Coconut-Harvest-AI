#!/usr/bin/env python3
"""Deterministic 3D orchard hazard schedules and Cartesian retreat screen.

Simulation-only: hazards are spheres and retreat is a sampled Cartesian polyline.
This does not model robot links, dynamics, perception, or a certified safety function.
"""
from __future__ import annotations
import hashlib, math, random
HAZARD_TYPES=("person_exclusion","falling_coconut","moving_branch","terrain_obstacle","electrical_exclusion")

def _finite(x):
    return not isinstance(x,bool) and isinstance(x,(int,float)) and math.isfinite(float(x))

def _vec3(v,name):
    if not isinstance(v,(list,tuple)) or len(v)!=3 or not all(_finite(x) for x in v):
        raise ValueError(f"{name} must be a finite xyz vector")
    return [float(x) for x in v]

def _seed(seed,family):
    return int.from_bytes(hashlib.sha256(f"{seed}|{family}|hazards3d".encode()).digest()[:8],"big")

def generate_hazard_schedule(scene_family_id,seed,*,horizon=20,dt_s=0.25):
    if not isinstance(scene_family_id,str) or not scene_family_id: raise ValueError("scene_family_id required")
    if isinstance(seed,bool) or not isinstance(seed,int): raise ValueError("seed must be integer")
    if isinstance(horizon,bool) or not isinstance(horizon,int) or not 1<=horizon<=1000: raise ValueError("horizon must be 1..1000")
    if not _finite(dt_s) or dt_s<=0: raise ValueError("dt_s must be positive finite")
    rng=random.Random(_seed(seed,scene_family_id)); hazards=[]
    for hid,kind in enumerate(HAZARD_TYPES,1):
        start=[rng.uniform(-2,2),rng.uniform(0,4),rng.uniform(1,7)]
        radius=rng.uniform(0.12,0.65) if kind!="person_exclusion" else rng.uniform(0.35,0.8)
        velocity=[rng.uniform(-0.025,0.025),rng.uniform(-0.01,0.01),rng.uniform(-0.025,0.025)]
        active_from=rng.randint(0,max(0,horizon//3)); active_until=rng.randint(max(active_from,horizon//2),horizon)
        samples=[]
        for t in range(horizon+1):
            center=[start[i]+velocity[i]*t for i in range(3)]
            samples.append({"t":t,"time_s":round(t*dt_s,9),"active":active_from<=t<=active_until,
              "center_world_xyz_m":center,"radius_m":radius})
        hazards.append({"hazard_id":f"H{hid:02d}","type":kind,"velocity_world_m_per_step":velocity,"samples":samples})
    return {"scene_family_id":scene_family_id,"seed":seed,"coordinate_frame":"world_xyz_m",
      "time_step_s":dt_s,"horizon_steps":horizon,"hazards":hazards,"oracle_schedule":True,
      "limitations":["synthetic sphere hazards","future occupancy is supplied oracle information",
       "no perception or prediction","no robot link geometry or dynamics","not a safety certification"]}

def _point_segment_distance(point,a,b):
    ab=[b[i]-a[i] for i in range(3)]; ap=[point[i]-a[i] for i in range(3)]; den=sum(x*x for x in ab)
    t=0.0 if den==0 else max(0.0,min(1.0,sum(ap[i]*ab[i] for i in range(3))/den))
    closest=[a[i]+t*ab[i] for i in range(3)]
    return math.sqrt(sum((point[i]-closest[i])**2 for i in range(3)))

def verify_cartesian_retreat(path_xyz_m,hazard_schedule,*,clearance_margin_m=0.10):
    if not isinstance(path_xyz_m,(list,tuple)) or len(path_xyz_m)<2:
        return {"decision":"STOP_HOLD","verified":False,"reason":"retreat_path_missing"}
    path=[_vec3(p,"retreat waypoint") for p in path_xyz_m]
    if not _finite(clearance_margin_m) or clearance_margin_m<0:
        return {"decision":"STOP_HOLD","verified":False,"reason":"invalid_clearance_margin"}
    if (not isinstance(hazard_schedule,dict) or hazard_schedule.get("coordinate_frame")!="world_xyz_m"
            or not isinstance(hazard_schedule.get("hazards"),list) or not hazard_schedule["hazards"]):
        return {"decision":"STOP_HOLD","verified":False,"reason":"hazard_schedule_missing_or_invalid"}
    horizon=hazard_schedule.get("horizon_steps")
    if isinstance(horizon,bool) or not isinstance(horizon,int) or len(path)-1>horizon:
        return {"decision":"STOP_HOLD","verified":False,"reason":"retreat_exceeds_hazard_horizon"}
    checked=0; min_clearance=float("inf")
    for seg,(a,b) in enumerate(zip(path,path[1:])):
        for hazard in hazard_schedule["hazards"]:
            samples=hazard.get("samples")
            if not isinstance(samples,list) or len(samples)<len(path):
                return {"decision":"STOP_HOLD","verified":False,"reason":"incomplete_hazard_schedule"}
            s0,s1=samples[seg],samples[seg+1]
            if not isinstance(s0.get("active"),bool) or not isinstance(s1.get("active"),bool):
                return {"decision":"STOP_HOLD","verified":False,"reason":"invalid_hazard_activity_flag"}
            if not (s0["active"] or s1["active"]): continue
            c0=_vec3(s0.get("center_world_xyz_m"),"hazard center"); c1=_vec3(s1.get("center_world_xyz_m"),"hazard center")
            r0,r1=s0.get("radius_m"),s1.get("radius_m")
            if not _finite(r0) or not _finite(r1) or r0<0 or r1<0:
                return {"decision":"STOP_HOLD","verified":False,"reason":"invalid_hazard_radius"}
            rel0=[a[i]-c0[i] for i in range(3)]; rel1=[b[i]-c1[i] for i in range(3)]
            clearance=_point_segment_distance([0.0,0.0,0.0],rel0,rel1)-max(float(r0),float(r1))-float(clearance_margin_m)
            min_clearance=min(min_clearance,clearance); checked+=1
            if clearance<=0:
                return {"decision":"STOP_HOLD","verified":False,"reason":"retreat_intersects_or_nears_hazard",
                  "segment_index":seg,"hazard_id":hazard.get("hazard_id"),"minimum_clearance_m":clearance,
                  "checked_segment_hazard_pairs":checked}
    return {"decision":"RETREAT_VERIFIED_SIMULATION","verified":True,
      "minimum_clearance_m":None if min_clearance==float("inf") else min_clearance,
      "checked_segment_hazard_pairs":checked,
      "scope":"Cartesian segment-to-sphere screen only; no robot links, swept volume, dynamics or physical safety claim"}

if __name__=="__main__":
    s=generate_hazard_schedule("family-demo",17)
    print({"hazards":len(s["hazards"]),"horizon":s["horizon_steps"],"oracle":s["oracle_schedule"]})
