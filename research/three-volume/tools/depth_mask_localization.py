#!/usr/bin/env python3
"""Oracle-mask RGB-D localization baseline from deterministic simulator point IDs."""
from __future__ import annotations
import math
try:
    from .rgbd_camera_model import camera_to_world,unproject_pixel
except ImportError:
    from rgbd_camera_model import camera_to_world,unproject_pixel

def _median(values):
    s=sorted(values); n=len(s)
    return s[n//2] if n%2 else (s[n//2-1]+s[n//2])/2

def localize_depth_object(depth_m,source_point_index,object_point_ids,intrinsics,*,rotation_world_to_camera=None,translation_world_to_camera=(0,0,0),min_valid_points=3):
    """Estimate object centre from depth pixels carrying simulator object point IDs.

    This is an oracle instance-mask baseline, not an RGB segmentation algorithm.
    """
    if not isinstance(depth_m,list) or not depth_m or not isinstance(depth_m[0],list): raise ValueError("depth image must be a non-empty matrix")
    h,w=len(depth_m),len(depth_m[0])
    if not isinstance(source_point_index,list) or len(source_point_index)!=h or any(not isinstance(r,list) or len(r)!=w for r in source_point_index): raise ValueError("source index image shape mismatch")
    if any(not isinstance(r,list) or len(r)!=w for r in depth_m): raise ValueError("depth image must be rectangular")
    if isinstance(min_valid_points,bool) or not isinstance(min_valid_points,int) or min_valid_points<1: raise ValueError("min_valid_points must be positive integer")
    ids=set(object_point_ids)
    if not ids or any(isinstance(x,bool) or not isinstance(x,int) or x<0 for x in ids): raise ValueError("object_point_ids must be non-empty non-negative integers")
    selected=0; points=[]
    for v in range(h):
        for u in range(w):
            if source_point_index[v][u] in ids:
                selected+=1; z=depth_m[v][u]
                if isinstance(z,bool) or not isinstance(z,(int,float)) or not math.isfinite(float(z)): raise ValueError("depth values must be finite numbers")
                if z>0:
                    pc=unproject_pixel(u,v,z,intrinsics)
                    pw=camera_to_world(pc,rotation_world_to_camera or ((1,0,0),(0,1,0),(0,0,1)),translation_world_to_camera)
                    points.append(pw)
    coverage=len(points)/selected if selected else 0.0
    if len(points)<min_valid_points:
        return {"status":"abstain","reason":"insufficient_valid_depth","selected_pixels":selected,"valid_depth_pixels":len(points),"valid_depth_coverage":coverage,"estimate_xyz_m":None}
    estimate=[_median([p[i] for p in points]) for i in range(3)]
    return {"status":"estimated","reason":"oracle_mask_depth_median","selected_pixels":selected,"valid_depth_pixels":len(points),"valid_depth_coverage":coverage,"estimate_xyz_m":estimate,
      "camera_frame_estimates_xyz_m":[_median([unproject_pixel(u,v,depth_m[v][u],intrinsics)[i] for v in range(h) for u in range(w) if source_point_index[v][u] in ids and depth_m[v][u]>0]) for i in range(3)]}
