#!/usr/bin/env python3
"""Deterministic pinhole depth-camera model for simulator point clouds."""
from __future__ import annotations
import math, random

def _finite(x): return not isinstance(x,bool) and isinstance(x,(int,float)) and math.isfinite(float(x))
def _matrix3(m):
    if not isinstance(m,(list,tuple)) or len(m)!=3 or any(not isinstance(row,(list,tuple)) or len(row)!=3 for row in m): raise ValueError("rotation must be 3x3")
    if not all(_finite(x) for row in m for x in row): raise ValueError("rotation must be finite")
    out=[[float(x) for x in row] for row in m]
    for i in range(3):
        for j in range(3):
            dot=sum(out[i][k]*out[j][k] for k in range(3))
            if abs(dot-(1.0 if i==j else 0.0))>1e-5: raise ValueError("rotation must be orthonormal")
    det=(out[0][0]*(out[1][1]*out[2][2]-out[1][2]*out[2][1])
        -out[0][1]*(out[1][0]*out[2][2]-out[1][2]*out[2][0])
        +out[0][2]*(out[1][0]*out[2][1]-out[1][1]*out[2][0]))
    if abs(det-1.0)>1e-5: raise ValueError("rotation must be right-handed with determinant +1")
    return out
def _vec3(v,name):
    if not isinstance(v,(list,tuple)) or len(v)!=3 or not all(_finite(x) for x in v): raise ValueError(f"{name} must be a finite 3-vector")
    return [float(x) for x in v]
def _validate_intrinsics(k):
    for key in ("width","height","fx","fy","cx","cy"):
        if key not in k: raise ValueError("missing intrinsic "+key)
    if any(isinstance(k[x],bool) or not isinstance(k[x],int) or k[x]<=0 for x in ("width","height")): raise ValueError("width/height must be positive integers")
    if not all(_finite(k[x]) for x in ("fx","fy","cx","cy")) or k["fx"]<=0 or k["fy"]<=0: raise ValueError("invalid focal lengths/principal point")

def simulate_depth(points_world,intrinsics,rotation_world_to_camera=None,translation_world_to_camera=(0,0,0),*,noise_sigma_m=0.0,dropout_probability=0.0,seed=0):
    """Return depth image (0=invalid) and source point-index image (-1=invalid)."""
    _validate_intrinsics(intrinsics); R=_matrix3(rotation_world_to_camera or ((1,0,0),(0,1,0),(0,0,1))); t=_vec3(translation_world_to_camera,"translation")
    if not _finite(noise_sigma_m) or noise_sigma_m<0 or not _finite(dropout_probability) or not 0<=dropout_probability<1: raise ValueError("invalid noise/dropout")
    rng=random.Random(seed); w,h=intrinsics["width"],intrinsics["height"]
    depth=[[0.0 for _ in range(w)] for _ in range(h)]; ids=[[-1 for _ in range(w)] for _ in range(h)]
    for idx,p in enumerate(points_world):
        x,y,z=_vec3(p,"point"); q=[sum(R[i][j]*[x,y,z][j] for j in range(3))+t[i] for i in range(3)]
        X,Y,Z=q
        if Z<=0: continue
        u=int(round(intrinsics["fx"]*X/Z+intrinsics["cx"])); v=int(round(intrinsics["fy"]*Y/Z+intrinsics["cy"]))
        if not (0<=u<w and 0<=v<h) or rng.random()<dropout_probability: continue
        measured=max(0.0,Z+rng.gauss(0,noise_sigma_m))
        if measured>0 and (depth[v][u]==0 or measured<depth[v][u]): depth[v][u]=measured; ids[v][u]=idx
    return {"depth_m":depth,"source_point_index":ids,"invalid_depth_value":0.0,"seed":seed}

def unproject_pixel(u,v,depth_m,intrinsics):
    _validate_intrinsics(intrinsics)
    if not all(_finite(x) for x in (u,v,depth_m)) or depth_m<=0: raise ValueError("pixel and depth must be finite; depth positive")
    return [(float(u)-intrinsics["cx"])*depth_m/intrinsics["fx"],(float(v)-intrinsics["cy"])*depth_m/intrinsics["fy"],float(depth_m)]

def camera_to_world(point_camera,rotation_world_to_camera,translation_world_to_camera=(0,0,0)):
    p=_vec3(point_camera,"camera point"); R=_matrix3(rotation_world_to_camera); t=_vec3(translation_world_to_camera,"translation")
    # R is world->camera, so inverse is transpose (orthonormality is caller's calibration contract).
    return [sum(R[j][i]*(p[j]-t[j]) for j in range(3)) for i in range(3)]
