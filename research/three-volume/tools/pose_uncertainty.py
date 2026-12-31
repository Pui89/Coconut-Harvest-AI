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

def propagate_pixel_depth_covariance(u, v, z, intrinsics, input_variances=None, rotation_camera_to_world=None, input_covariance=None):
    if not all(_finite(x) for x in (u,v,z)) or z <= 0:
        raise ValueError("pixel coordinates must be finite and depth positive")
    if not isinstance(intrinsics, dict) or not all(k in intrinsics for k in ("fx","fy","cx","cy")):
        raise ValueError("intrinsics require fx, fy, cx, cy")
    fx,fy,cx,cy=[intrinsics[k] for k in ("fx","fy","cx","cy")]
    if not all(_finite(x) for x in (fx,fy,cx,cy)) or fx<=0 or fy<=0:
        raise ValueError("invalid intrinsics")
    names=("u","v","z","fx","fy","cx","cy")
    if input_covariance is None:
        if not isinstance(input_variances, dict) or set(input_variances)!=set(names):
            raise ValueError("input_variances must define exactly u,v,z,fx,fy,cx,cy")
        variances=[input_variances[k] for k in names]
        if not all(_finite(x) and x>=0 for x in variances):
            raise ValueError("input variances must be finite and non-negative")
        sigma=[[float(variances[i]) if i==j else 0.0 for j in range(7)] for i in range(7)]
        covariance_model="independent_input_variances"
    else:
        if not isinstance(input_covariance,(list,tuple)) or len(input_covariance)!=7 or any(not isinstance(row,(list,tuple)) or len(row)!=7 for row in input_covariance):
            raise ValueError("input_covariance must be a 7x7 matrix in u,v,z,fx,fy,cx,cy order")
        sigma=[[float(v) if _finite(v) else float("nan") for v in row] for row in input_covariance]
        if not all(math.isfinite(v) for row in sigma for v in row):
            raise ValueError("input_covariance must contain finite values")
        scale=max(1.0,max(abs(v) for row in sigma for v in row))
        tol=1e-10*scale
        if any(abs(sigma[i][j]-sigma[j][i])>tol for i in range(7) for j in range(7)):
            raise ValueError("input_covariance must be symmetric")
        # A symmetric matrix is PSD iff all principal minors are non-negative.
        # Dimension is fixed at seven, so exhaustive principal-minor checking is
        # inexpensive and also handles valid singular covariance matrices.
        def determinant(matrix):
            a=[list(row) for row in matrix]; n=len(a); sign=1; result=1.0
            for col in range(n):
                pivot=max(range(col,n),key=lambda row:abs(a[row][col]))
                if abs(a[pivot][col])<=tol: return 0.0
                if pivot!=col: a[col],a[pivot]=a[pivot],a[col]; sign=-sign
                value=a[col][col]; result*=value
                for row in range(col+1,n):
                    factor=a[row][col]/value
                    for j in range(col+1,n): a[row][j]-=factor*a[col][j]
            return sign*result
        import itertools
        for size in range(1,8):
            for indices in itertools.combinations(range(7),size):
                minor=[[sigma[i][j] for j in indices] for i in indices]
                if determinant(minor)<-tol*(scale**(size-1)):
                    raise ValueError("input_covariance must be positive semidefinite")
        if input_variances is not None:
            raise ValueError("provide input_covariance or input_variances, not both")
        covariance_model="full_correlated_input_covariance"
    x=(float(u)-cx)*z/fx
    y=(float(v)-cy)*z/fy
    J=[
      [z/fx,0,(u-cx)/fx,-(u-cx)*z/(fx*fx),0,-z/fx,0],
      [0,z/fy,(v-cy)/fy,0,-(v-cy)*z/(fy*fy),0,-z/fy],
      [0,0,1,0,0,0,0]
    ]
    cov=[[sum(J[i][a]*sigma[a][b]*J[j][b] for a in range(7) for b in range(7)) for j in range(3)] for i in range(3)]
    if rotation_camera_to_world is not None:
        R=_rotation(rotation_camera_to_world)
        cov=_matmul(_matmul(R,cov),[[R[j][i] for j in range(3)] for i in range(3)])
        p=[sum(R[i][j]*q for j,q in enumerate([x,y,z])) for i in range(3)]
    else:
        p=[x,y,z]
    return {"position_m":p,"covariance_m2":cov,
            "standard_deviation_m":[math.sqrt(max(0.0,cov[i][i])) for i in range(3)],
            "method":"first_order_jacobian_covariance_propagation",
            "input_covariance_model":covariance_model,
            "input_order":list(names),
            "limitations":"Uses a locally linear pinhole projection. Full input covariance can represent declared correlations, but values still require independent calibration; distortion, occlusion, segmentation error, nonlinear tails and calibration validity are not established."}
