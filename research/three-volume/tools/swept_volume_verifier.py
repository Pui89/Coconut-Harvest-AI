#!/usr/bin/env python3
"""Conservative sampled swept-volume checker for DH-arm joint trajectories.

Each link is approximated as a capsule and obstacles as spheres. Joint-space
interpolation samples intermediate configurations; this is not a continuous
collision proof, dynamics check, or validated robot safety controller.
"""
from __future__ import annotations
import math
try:
    from .robot_kinematics import collision_check
except ImportError:
    from robot_kinematics import collision_check

def _finite(x):
    return not isinstance(x,bool) and isinstance(x,(int,float)) and math.isfinite(float(x))

def verify_joint_trajectory(joints, waypoints, sphere_obstacles, *, max_joint_step=0.05,
                            uncertainty_margin_m=0.0, max_samples=100000):
    if not isinstance(joints,list) or not joints or not isinstance(waypoints,(list,tuple)) or not waypoints:
        raise ValueError("joints and non-empty waypoints are required")
    if not _finite(max_joint_step) or max_joint_step<=0:
        raise ValueError("max_joint_step must be finite and positive")
    if not _finite(uncertainty_margin_m) or uncertainty_margin_m<0:
        raise ValueError("uncertainty_margin_m must be finite and non-negative")
    if isinstance(max_samples,bool) or not isinstance(max_samples,int) or max_samples<1:
        raise ValueError("max_samples must be a positive integer")
    n=len(joints)
    normalized=[]
    for idx,q in enumerate(waypoints):
        if not isinstance(q,(list,tuple)) or len(q)!=n or not all(_finite(v) for v in q):
            raise ValueError(f"waypoint {idx} must contain {n} finite joint values")
        normalized.append([float(v) for v in q])
    for idx,q in enumerate(normalized):
        for j,v in zip(joints,q):
            if v<j["q_min"]-1e-9 or v>j["q_max"]+1e-9:
                raise ValueError(f"waypoint {idx} violates joint limits")
    if not isinstance(sphere_obstacles,(list,tuple)):
        raise ValueError("sphere_obstacles must be a sequence")
    inflated=[]
    for obstacle in sphere_obstacles:
        if not isinstance(obstacle,dict) or not _finite(obstacle.get("radius_m")) or obstacle["radius_m"]<0:
            raise ValueError("invalid sphere obstacle")
        center=obstacle.get("center_m")
        if not isinstance(center,(list,tuple)) or len(center)!=3 or not all(_finite(v) for v in center):
            raise ValueError("invalid sphere obstacle center")
        inflated.append({"center_m":list(center),"radius_m":float(obstacle["radius_m"])+float(uncertainty_margin_m)})
    samples=0
    segments=list(zip(normalized,normalized[1:])) or [(normalized[0],normalized[0])]
    for segment,(start,end) in enumerate(segments):
        steps=max(1,math.ceil(max(abs(b-a) for a,b in zip(start,end))/max_joint_step))
        first=0 if segment==0 else 1
        needed=steps+1-first
        if samples+needed>max_samples:
            raise ValueError("trajectory sample budget exceeded")
        for k in range(first,steps+1):
            alpha=k/steps
            q=[a+(b-a)*alpha for a,b in zip(start,end)]
            result=collision_check(joints,q,inflated)
            samples+=1
            if not result["collision_free"]:
                return {"status":"COLLISION","collision_free":False,"checked_configurations":samples,
                        "segment_index":segment,"segment_fraction":alpha,"joint_values":q,
                        "collisions":result["collisions"],"uncertainty_margin_m":float(uncertainty_margin_m),
                        "scope":"sampled capsule-sphere simulation only"}
    return {"status":"SAMPLED_CLEAR","collision_free":True,"checked_configurations":samples,
            "uncertainty_margin_m":float(uncertainty_margin_m),
            "scope":"No collision was found at sampled configurations; continuous swept-volume clearance is not proven."}
