#!/usr/bin/env python3
"""Illustrative reference-arm IK/workspace benchmark; not a product model."""
from __future__ import annotations
import argparse,json,math,pathlib

def fk(q,m):
 yaw,shoulder,elbow=q;l=m["links"];base=m["base"]["yaw_axis_height_m"]
 p0=(0.,0.,base);r1=l["shoulder_to_elbow_m"]*math.cos(shoulder);z1=base+l["shoulder_to_elbow_m"]*math.sin(shoulder)
 p1=(r1*math.cos(yaw),r1*math.sin(yaw),z1);a=shoulder+elbow
 r2=r1+l["elbow_to_wrist_m"]*math.cos(a);z2=z1+l["elbow_to_wrist_m"]*math.sin(a)
 p2=(r2*math.cos(yaw),r2*math.sin(yaw),z2);r3=r2+l["fixed_tool_extension_m"]*math.cos(a);z3=z2+l["fixed_tool_extension_m"]*math.sin(a)
 return [p0,p1,p2,(r3*math.cos(yaw),r3*math.sin(yaw),z3)]
def ik(target,m):
 x,y,z=target;L1=m["links"]["shoulder_to_elbow_m"];L2=m["links"]["elbow_to_wrist_m"]+m["links"]["fixed_tool_extension_m"];base=m["base"]["yaw_axis_height_m"]
 yaw=math.atan2(y,x);r=math.hypot(x,y);zz=z-base;ranges=m["joints"]
 if not ranges["base_yaw_deg"][0]*math.pi/180<=yaw<=ranges["base_yaw_deg"][1]*math.pi/180:return None
 c=(r*r+zz*zz-L1*L1-L2*L2)/(2*L1*L2)
 if c<-1 or c>1:return None
 elbow=math.acos(max(-1,min(1,c)));shoulder=math.atan2(zz,r)-math.atan2(L2*math.sin(elbow),L1+L2*math.cos(elbow))
 if not ranges["shoulder_pitch_deg"][0]*math.pi/180<=shoulder<=ranges["shoulder_pitch_deg"][1]*math.pi/180:return None
 if not ranges["elbow_pitch_deg"][0]*math.pi/180<=elbow<=ranges["elbow_pitch_deg"][1]*math.pi/180:return None
 return (yaw,shoulder,elbow) if math.dist(fk((yaw,shoulder,elbow),m)[-1],target)<1e-8 else None
def seg_sphere(a,b,c,r):
 ab=[b[i]-a[i] for i in range(3)];ac=[c[i]-a[i] for i in range(3)];den=sum(x*x for x in ab);t=0 if den==0 else max(0,min(1,sum(ab[i]*ac[i] for i in range(3))/den));p=[a[i]+t*ab[i] for i in range(3)]
 return math.dist(p,c)<=r
def collision(q,m):
 pts=fk(q,m);margin=m["solver"]["clearance_margin_m"]
 for i,(a,b) in enumerate(zip(pts,pts[1:])):
  for o in m["obstacles"]:
   if seg_sphere(a,b,o["center_m"],m["links"]["collision_radii_m"][i]+o["radius_m"]+margin):return True
 return False
def path_collision(q,m):
 start=m["solver"]["park_configuration_rad"];n=m["solver"]["path_samples"]
 for i in range(n):
  t=i/(n-1);qi=tuple(start[k]+t*(q[k]-start[k]) for k in range(3))
  if collision(qi,m):return True
 return False
def workspace(m):
 g=m["solver"]["workspace_grid_deg"];vox=set();total=free=0
 for yaw in g["base_yaw"]:
  for shoulder in g["shoulder_pitch"]:
   for elbow in g["elbow_pitch"]:
    total+=1;q=tuple(x*math.pi/180 for x in (yaw,shoulder,elbow));p=fk(q,m)[-1]
    if not collision(q,m):
     free+=1;v=m["solver"]["workspace_voxel_m"];vox.add(tuple(math.floor(x/v) for x in p))
 return {"sampled_configurations":total,"collision_free_configurations":free,"collision_free_fraction":free/total,"occupied_reachable_voxels":len(vox),"voxel_size_m":m["solver"]["workspace_voxel_m"]}
def run(m):
 targets=[];i=0
 for r in m["target_grid"]["radial_m"]:
  for angle in m["target_grid"]["azimuth_deg"]:
   for z in m["target_grid"]["height_m"]:
    a=angle*math.pi/180;xyz=[r*math.cos(a),r*math.sin(a),z];q=ik(xyz,m)
    if q is None:status="unknown";reason="IK_no_solution_within_joint_limits"
    elif collision(q,m):status="unknown";reason="target_configuration_collides_with_obstacle_proxy"
    elif path_collision(q,m):status="unknown";reason="sampled_path_collides_with_obstacle_proxy"
    else:status="reachable";reason="IK_and_sampled_path_checks_pass_within_reference_model"
    targets.append({"target_id":f"T{i:03d}","xyz_m":xyz,"status":status,"reason":reason,"joint_values_rad":list(q) if q else None});i+=1
 counts={k:sum(x["status"]==k for x in targets) for k in ("reachable","unreachable","unknown")}
 return {"model":m,"workspace_sample":workspace(m),"target_count":len(targets),"status_counts":counts,"targets":targets,
 "interpretation":"Synthetic reference-arm feasibility only. UNKNOWN is not UNREACHABLE. Not any actual coconut-harvesting product."}
def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument("model_json",type=pathlib.Path);ap.add_argument("output_json",type=pathlib.Path);a=ap.parse_args()
 m=json.loads(a.model_json.read_text(encoding="utf-8"));r=run(m);a.output_json.parent.mkdir(parents=True,exist_ok=True);a.output_json.write_text(json.dumps(r,indent=2,sort_keys=True)+"\n",encoding="utf-8")
 print(json.dumps({k:v for k,v in r.items() if k!="targets"},indent=2))
if __name__=="__main__":main()
