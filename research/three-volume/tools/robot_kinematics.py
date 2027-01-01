#!/usr/bin/env python3
"""Parameterised Denavit-Hartenberg serial-arm kinematics; no hardware model assumed."""
from __future__ import annotations
import math

def _finite(x): return not isinstance(x,bool) and isinstance(x,(int,float)) and math.isfinite(float(x))
def _validate(joints):
    if not joints: raise ValueError("robot model needs at least one joint")
    for i,j in enumerate(joints):
        for k in ("a","d","alpha","theta_offset","q_min","q_max","type","link_radius_m"):
            if k not in j: raise ValueError(f"joint {i} missing {k}")
        if j["type"] not in ("revolute","prismatic"): raise ValueError("joint type must be revolute or prismatic")
        if not all(_finite(j[k]) for k in ("a","d","alpha","theta_offset","q_min","q_max","link_radius_m")): raise ValueError("DH values must be finite")
        if j["q_min"]>j["q_max"] or j["link_radius_m"]<0: raise ValueError("invalid joint limits or link radius")
def _mul(A,B): return [[sum(A[i][k]*B[k][j] for k in range(4)) for j in range(4)] for i in range(4)]
def _dh(a,alpha,d,theta):
    c,s=math.cos(theta),math.sin(theta); ca,sa=math.cos(alpha),math.sin(alpha)
    return [[c,-s*ca,s*sa,a*c],[s,c*ca,-c*sa,a*s],[0,sa,ca,d],[0,0,0,1]]
def forward_kinematics(joints,q):
    _validate(joints)
    if len(q)!=len(joints) or not all(_finite(x) for x in q): raise ValueError("joint vector mismatch/non-finite")
    T=[[1.,0,0,0],[0,1.,0,0],[0,0,1.,0],[0,0,0,1.]]; origins=[[0.,0.,0.]]
    for j,value in zip(joints,q):
        if value<j["q_min"]-1e-9 or value>j["q_max"]+1e-9: raise ValueError("joint limit violation")
        theta=value+j["theta_offset"] if j["type"]=="revolute" else j["theta_offset"]
        d=j["d"]+value if j["type"]=="prismatic" else j["d"]
        T=_mul(T,_dh(j["a"],j["alpha"],d,theta)); origins.append([T[0][3],T[1][3],T[2][3]])
    return {"end_effector":origins[-1],"joint_origins":origins,"transform":T}
def _solve3(A,b):
    M=[list(A[i])+[b[i]] for i in range(3)]
    for i in range(3):
        p=max(range(i,3),key=lambda r:abs(M[r][i]))
        if abs(M[p][i])<1e-12: raise ValueError("singular damped system")
        M[i],M[p]=M[p],M[i]; d=M[i][i]; M[i]=[x/d for x in M[i]]
        for r in range(3):
            if r!=i:
                f=M[r][i]; M[r]=[M[r][c]-f*M[i][c] for c in range(4)]
    return [M[i][3] for i in range(3)]
def inverse_kinematics_position(joints,target,initial=None,*,max_iterations=250,damping=0.04,tolerance_m=0.005):
    _validate(joints)
    if len(target)!=3 or not all(_finite(x) for x in target): raise ValueError("target must be finite xyz")
    n=len(joints); q=list(initial if initial is not None else [0.0]*n)
    if len(q)!=n or not all(_finite(x) for x in q): raise ValueError("invalid initial joint vector")
    for j,x in zip(joints,q):
        if not j["q_min"]<=x<=j["q_max"]: raise ValueError("initial joint state outside limits")
    if damping<=0 or tolerance_m<=0 or max_iterations<1: raise ValueError("invalid solver settings")
    target=[float(x) for x in target]
    for iteration in range(max_iterations+1):
        fk=forward_kinematics(joints,q); p=fk["end_effector"]; e=[target[k]-p[k] for k in range(3)]; err=math.sqrt(sum(x*x for x in e))
        if err<=tolerance_m: return {"reachable":True,"joint_values":q,"position_m":p,"position_error_m":err,"iterations":iteration,"reason":"converged"}
        if iteration==max_iterations: break
        eps=1e-6; cols=[]
        for i in range(n):
            q2=q[:]; q2[i]=min(joints[i]["q_max"],q2[i]+eps)
            if q2[i]==q[i]: q2[i]=max(joints[i]["q_min"],q2[i]-eps)
            den=q2[i]-q[i]
            if abs(den)<1e-12: cols.append([0.,0.,0.]); continue
            p2=forward_kinematics(joints,q2)["end_effector"]; cols.append([(p2[k]-p[k])/den for k in range(3)])
        A=[[sum(cols[j][r]*cols[j][c] for j in range(n))+(damping*damping if r==c else 0) for c in range(3)] for r in range(3)]
        try: y=_solve3(A,e)
        except ValueError: break
        dq=[sum(cols[j][k]*y[k] for k in range(3)) for j in range(n)]
        norm=max(1.0,max((abs(x) for x in dq),default=0.0)/0.15)
        q=[max(j["q_min"],min(j["q_max"],q[i]+dq[i]/norm)) for i,j in enumerate(joints)]
    fk=forward_kinematics(joints,q); p=fk["end_effector"]; err=math.sqrt(sum((target[k]-p[k])**2 for k in range(3)))
    return {"reachable":False,"joint_values":q,"position_m":p,"position_error_m":err,"iterations":max_iterations,"reason":"solver_not_converged"}
def segment_sphere_collision(a,b,center,radius):
    if radius<0 or not _finite(radius): raise ValueError("invalid sphere radius")
    ab=[b[i]-a[i] for i in range(3)]; ac=[center[i]-a[i] for i in range(3)]; den=sum(x*x for x in ab)
    t=0 if den==0 else max(0,min(1,sum(ab[i]*ac[i] for i in range(3))/den))
    d=math.sqrt(sum((a[i]+t*ab[i]-center[i])**2 for i in range(3)))
    return d<=radius
def collision_check(joints,q,sphere_obstacles):
    fk=forward_kinematics(joints,q); points=fk["joint_origins"]; collisions=[]
    for i,(a,b) in enumerate(zip(points,points[1:])):
        r=joints[i]["link_radius_m"]
        for k,o in enumerate(sphere_obstacles):
            center=o.get("center_m"); radius=o.get("radius_m")
            if not isinstance(center,list) or len(center)!=3 or not all(_finite(x) for x in center) or not _finite(radius) or radius<0: raise ValueError("invalid sphere obstacle")
            if segment_sphere_collision(a,b,center,r+radius): collisions.append({"link":i,"obstacle":k})
    return {"collision_free":not collisions,"collisions":collisions}
