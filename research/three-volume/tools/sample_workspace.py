#!/usr/bin/env python3
"""Deterministic joint-space sampling into a collision-checked 3D workspace map.

This is a geometric reachability approximation for a supplied DH model. It
checks sampled joint configurations, not continuous swept motion or dynamics.
"""
from __future__ import annotations
import itertools, math
try:
    from .robot_kinematics import forward_kinematics, collision_check
except ImportError:
    from robot_kinematics import forward_kinematics, collision_check

def sample_workspace(joints, *, samples_per_joint=7, voxel_size_m=0.05,
                     sphere_obstacles=(), max_configurations=1_000_000):
    if not isinstance(joints,list) or not joints: raise ValueError("joints must be a non-empty list")
    if isinstance(samples_per_joint,int) and not isinstance(samples_per_joint,bool):
        counts=[samples_per_joint]*len(joints)
    elif isinstance(samples_per_joint,(list,tuple)) and len(samples_per_joint)==len(joints):
        counts=list(samples_per_joint)
    else: raise ValueError("samples_per_joint must be an integer or per-joint list")
    if any(isinstance(n,bool) or not isinstance(n,int) or n<2 for n in counts): raise ValueError("each joint needs at least two samples")
    if isinstance(max_configurations,bool) or not isinstance(max_configurations,int) or max_configurations<1: raise ValueError("max_configurations must be positive")
    total=math.prod(counts)
    if total>max_configurations: raise ValueError(f"configuration budget exceeded: {total} > {max_configurations}")
    if isinstance(voxel_size_m,bool) or not isinstance(voxel_size_m,(int,float)) or not math.isfinite(float(voxel_size_m)) or voxel_size_m<=0: raise ValueError("voxel_size_m must be finite and positive")
    axes=[]
    for joint,n in zip(joints,counts):
        lo,hi=joint.get("q_min"),joint.get("q_max")
        if any(isinstance(v,bool) or not isinstance(v,(int,float)) or not math.isfinite(float(v)) for v in (lo,hi)) or lo>hi: raise ValueError("joint limits must be finite and ordered")
        axes.append([float(lo)+(float(hi)-float(lo))*i/(n-1) for i in range(n)])
    voxels={}
    collision_free=0
    for q in itertools.product(*axes):
        fk=forward_kinematics(joints,q)
        p=fk["end_effector"]
        key=tuple(math.floor(v/voxel_size_m) for v in p)
        entry=voxels.setdefault(key,{"sampled_configurations":0,"collision_free_configurations":0})
        entry["sampled_configurations"]+=1
        free=collision_check(joints,q,list(sphere_obstacles))["collision_free"]
        if free:
            entry["collision_free_configurations"]+=1
            collision_free+=1
    cells=[]
    for key,value in sorted(voxels.items()):
        cells.append({"voxel_xyz":list(key),"lower_corner_m":[x*voxel_size_m for x in key],
                      **value,"reachable_collision_free":value["collision_free_configurations"]>0})
    return {"method":"deterministic_joint_grid_fk_voxelization","joint_count":len(joints),
            "samples_per_joint":counts,"sampled_configurations":total,
            "collision_free_configurations":collision_free,
            "collision_configuration_fraction":(total-collision_free)/total,
            "voxel_size_m":float(voxel_size_m),"occupied_voxels":len(cells),
            "collision_free_voxels":sum(c["reachable_collision_free"] for c in cells),
            "voxels":cells,
            "limitations":["Finite joint-grid sampling can miss narrow reachable regions and collisions between samples.",
              "Position-only FK ignores end-effector orientation, payload, torque, compliance, dynamics and continuous swept volume.",
              "Results apply only to the supplied illustrative DH model and sphere obstacles; not a selected or validated harvesting robot."]}
