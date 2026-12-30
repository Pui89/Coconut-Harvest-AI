#!/usr/bin/env python3
"""Adaptive interval-bounded swept-volume screening for a planar two-link arm.

Midpoint link geometry is expanded by a Lipschitz bound for all arm-point and
linearly moving hazard displacement over each interval. Only intervals whose
clearance exceeds the full bound are CERTIFIED_CLEAR. Collision returns
COLLISION; unresolved intervals return UNCERTAIN_STOP. Not a general robot or
physical safety proof.
"""
from __future__ import annotations
import math
def _finite(x): return not isinstance(x,bool) and isinstance(x,(int,float)) and math.isfinite(float(x))
def _fk(q,lengths):
 a=q[0]; b=q[0]+q[1]; p0=(0.,0.,0.)
 p1=(lengths[0]*math.cos(a),lengths[0]*math.sin(a),0.)
 p2=(p1[0]+lengths[1]*math.cos(b),p1[1]+lengths[1]*math.sin(b),0.)
 return p0,p1,p2
def _point_segment_distance(p,a,b):
 ab=[b[i]-a[i] for i in range(3)]; ap=[p[i]-a[i] for i in range(3)]
 den=sum(x*x for x in ab); t=0. if den==0 else max(0.,min(1.,sum(ap[i]*ab[i] for i in range(3))/den))
 return math.dist(p,[a[i]+t*ab[i] for i in range(3)])
def _clearance(q,center,radius,lengths,radii):
 o=_fk(q,lengths)
 return min(_point_segment_distance(center,o[i],o[i+1])-radii[i]-radius for i in range(2))
def _arm_bound(q0,q1,lengths):
 d0=abs(q1[0]-q0[0])*.5; d1=abs(q1[1]-q0[1])*.5
 return d0*(lengths[0]+lengths[1])+d1*lengths[1]
def verify_interval_swept_volume(joint_start,joint_end,hazard_start,hazard_end,*,
 link_lengths=(.60,.40),link_radii=(.025,.020),hazard_radius=.10,uncertainty_margin=0.,max_depth=18):
 for q in (joint_start,joint_end):
  if not isinstance(q,(list,tuple)) or len(q)!=2 or not all(_finite(v) for v in q): raise ValueError("joint endpoints must be finite 2-vectors")
 for h in (hazard_start,hazard_end):
  if not isinstance(h,(list,tuple)) or len(h)!=3 or not all(_finite(v) for v in h): raise ValueError("hazard endpoints must be finite 3-vectors")
 if len(link_lengths)!=2 or len(link_radii)!=2 or not all(_finite(v) and v>0 for v in link_lengths) or not all(_finite(v) and v>=0 for v in link_radii): raise ValueError("invalid two-link geometry")
 if not _finite(hazard_radius) or hazard_radius<0 or not _finite(uncertainty_margin) or uncertainty_margin<0: raise ValueError("invalid radius or uncertainty")
 if isinstance(max_depth,bool) or not isinstance(max_depth,int) or not 0<=max_depth<=30: raise ValueError("max_depth must be in [0,30]")
 q0=list(map(float,joint_start)); q1=list(map(float,joint_end)); h0=list(map(float,hazard_start)); h1=list(map(float,hazard_end))
 visited=0; min_clearance=float("inf"); max_bound=0.
 def recurse(qa,qb,ha,hb,depth):
  nonlocal visited,min_clearance,max_bound
  visited+=1; qm=[(qa[i]+qb[i])*.5 for i in range(2)]; hm=[(ha[i]+hb[i])*.5 for i in range(3)]
  clearance=_clearance(qm,hm,hazard_radius+uncertainty_margin,link_lengths,link_radii); min_clearance=min(min_clearance,clearance)
  if clearance<=0: return "COLLISION"
  bound=_arm_bound(qa,qb,link_lengths)+math.dist(ha,hb)*.5; max_bound=max(max_bound,bound)
  if clearance>bound: return "CERTIFIED_CLEAR"
  if depth>=max_depth: return "UNCERTAIN_STOP"
  left=recurse(qa,qm,ha,hm,depth+1)
  if left!="CERTIFIED_CLEAR": return left
  return recurse(qm,qb,hm,hb,depth+1)
 status=recurse(q0,q1,h0,h1,0)
 return {"status":status,"certified_clear":status=="CERTIFIED_CLEAR","collision_detected":status=="COLLISION",
  "stop_required":status!="CERTIFIED_CLEAR","intervals_checked":visited,"minimum_midpoint_clearance_m":min_clearance,
  "maximum_displacement_bound_m":max_bound,
  "scope":"adaptive interval-bounded planar two-link capsule/sphere geometry; no dynamics, actuator, perception, 3D product model or physical validation"}
