#!/usr/bin/env python3
"""First-order camera-pose covariance propagation for Volume 2.

Uses a pinhole model and independent input variances for (u,v,z,fx,fy,cx,cy).
This is a local linear approximation, not a calibrated sensor uncertainty claim.
"""
from __future__ import annotations
import math

def _finite(x):
    return not isinstance(x, bool) and isinstance(x, (int, float)) and math.isfinite(float(x))

def _rotation(R):
    if not isinstance(R, (list, tuple)) or len(R) != 3 or any(not isinstance(r, (list, tuple)) or len(r) != 3 for r in R):
        raise ValueError("rotation must be 3x3")
    A=[[float(v) for v in row] for row in R]
    if not all(_finite(v) for row in A for v in row):
        raise ValueError("rotation must be finite")
    for i in range(3):
        for j in range(3):
            dot=sum(A[i][k]*A[j][k] for k in range(3))
            if abs(dot-(1.0 if i==j else 0.0))>1e-5:
                raise ValueError("rotation must be orthonormal")
    det=(A[0][0]*(A[1][1]*A[2][2]-A[1][2]*A[2][1])
        -A[0][1]*(A[1][0]*A[2][2]-A[1][2]*A[2][0])
        +A[0][2]*(A[1][0]*A[2][1]-A[1][1]*A[2][0]))
    if abs(det-1)>1e-5: raise ValueError("rotation must be right-handed")
    return A

def _matmul(A,B):
    return [[sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]

def propagate_pixel_depth_covariance(u, v, z, intrinsics, input_variances, rotation_camera_to_world=None):
    if not all(_finite(x) for x in (u,v,z)) or z <= 0:
        raise ValueError("pixel coordinates must be finite and depth positive")
    if not isinstance(intrinsics, dict) or not all(k in intrinsics for k in ("fx","fy","cx","cy")):
        raise ValueError("intrinsics require fx, fy, cx, cy")
    fx,fy,cx,cy=[intrinsics[k] for k in ("fx","fy","cx","cy")]
    if not all(_finite(x) for x in (fx,fy,cx,cy)) or fx<=0 or fy<=0:
        raise ValueError("invalid intrinsics")
    names=("u","v","z","fx","fy","cx","cy")
    if not isinstance(input_variances, dict) or set(input_variances)!=set(names):
        raise ValueError("input_variances must define exactly u,v,z,fx,fy,cx,cy")
    variances=[input_variances[k] for k in names]
    if not all(_finite(x) and x>=0 for x in variances):
        raise ValueError("input variances must be finite and non-negative")
    du,dv,dz,dfx,dfy,dcx,dcy=variances
    x=(float(u)-cx)*z/fx
    y=(float(v)-cy)*z/fy
    J=[
      [z/fx,0,(u-cx)/fx,-(u-cx)*z/(fx*fx),0,-z/fx,0],
      [0,z/fy,(v-cy)/fy,0,-(v-cy)*z/(fy*fy),0,-z/fy],
      [0,0,1,0,0,0,0]
    ]
    cov=[[sum(J[i][k]*variances[k]*J[j][k] for k in range(7)) for j in range(3)] for i in range(3)]
    if rotation_camera_to_world is not None:
        R=_rotation(rotation_camera_to_world)
        cov=_matmul(_matmul(R,cov),[[R[j][i] for j in range(3)] for i in range(3)])
        p=[sum(R[i][j]*q for j,q in enumerate([x,y,z])) for i in range(3)]
    else:
        p=[x,y,z]
    return {"position_m":p,"covariance_m2":cov,
            "standard_deviation_m":[math.sqrt(max(0.0,cov[i][i])) for i in range(3)],
            "method":"first_order_jacobian_independent_input_variances",
            "input_order":list(names),
            "limitations":"Assumes independent input errors and a locally linear pinhole projection; ignores correlated calibration errors, distortion, occlusion, segmentation error, and non-Gaussian tails."}
