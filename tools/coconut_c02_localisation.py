#!/usr/bin/env python3
"""Calibrated pinhole RGB-D localisation with first-order uncertainty propagation."""
from __future__ import annotations
import argparse,json,math
import numpy as np

def localise(u,v,depth_m,K,T_world_camera,sigma_pixel=1.0,sigma_depth_m=0.02,
             sigma_translation_m=0.01,sigma_rotation_rad=0.005,
             image_width=None,image_height=None,occlusion_fraction=0.0,
             calibration_valid=True,timestamp_age_s=0.0,max_timestamp_age_s=0.15):
 K=np.asarray(K,dtype=float);T=np.asarray(T_world_camera,dtype=float)
 if not calibration_valid:return {"status":"UNKNOWN","reason":"calibration_invalid"}
 if K.shape!=(3,3) or T.shape!=(4,4) or not np.isfinite(K).all() or not np.isfinite(T).all():
  return {"status":"UNKNOWN","reason":"invalid_calibration_matrix"}
 if not all(math.isfinite(float(x)) for x in (u,v,sigma_pixel,sigma_depth_m,sigma_translation_m,sigma_rotation_rad,timestamp_age_s,occlusion_fraction)):
  return {"status":"UNKNOWN","reason":"non_finite_input"}
 if min(sigma_pixel,sigma_depth_m,sigma_translation_m,sigma_rotation_rad)<0:
  return {"status":"UNKNOWN","reason":"negative_uncertainty"}
 if not np.allclose(T[3,:],[0,0,0,1],atol=1e-6) or not np.allclose(K[2,:],[0,0,1],atol=1e-6):
  return {"status":"UNKNOWN","reason":"invalid_homogeneous_calibration"}
 Rcheck=T[:3,:3]
 if not np.allclose(Rcheck.T@Rcheck,np.eye(3),atol=1e-3) or np.linalg.det(Rcheck)<0.999:
  return {"status":"UNKNOWN","reason":"rotation_not_orthonormal"}
 if depth_m is None or not math.isfinite(float(depth_m)) or depth_m<=0:return {"status":"UNKNOWN","reason":"depth_missing_or_invalid"}
 if timestamp_age_s<0 or timestamp_age_s>max_timestamp_age_s:return {"status":"UNKNOWN","reason":"stale_timestamp"}
 if not 0<=occlusion_fraction<0.8:return {"status":"UNKNOWN","reason":"occlusion_too_high"}
 if image_width and not 0<=u<image_width:return {"status":"UNKNOWN","reason":"pixel_outside_image"}
 if image_height and not 0<=v<image_height:return {"status":"UNKNOWN","reason":"pixel_outside_image"}
 fx,fy,cx,cy=K[0,0],K[1,1],K[0,2],K[1,2]
 if min(fx,fy)<=0 or abs(np.linalg.det(T[:3,:3]))<1e-6:return {"status":"UNKNOWN","reason":"degenerate_intrinsics_or_extrinsics"}
 z=float(depth_m);cam=np.array([(u-cx)*z/fx,(v-cy)*z/fy,z])
 R=T[:3,:3];t=T[:3,3];world=R@cam+t
 J=np.array([[z/fx,0,(u-cx)/fx],[0,z/fy,(v-cy)/fy],[0,0,1.]])
 Cpix=np.diag([sigma_pixel**2,sigma_pixel**2,sigma_depth_m**2])
 Ccam=J@Cpix@J.T
 Cworld=R@Ccam@R.T+np.eye(3)*sigma_translation_m**2
 # Small-angle extrinsic rotation uncertainty: delta_p ~= -R[cam]x delta_theta.
 x,y,zz=cam;S=np.array([[0,-zz,y],[zz,0,-x],[-y,x,0]])
 Cworld+=R@S@(np.eye(3)*sigma_rotation_rad**2)@S.T@R.T
 Cworld=(Cworld+Cworld.T)/2
 eig=np.linalg.eigvalsh(Cworld);radius3=3*math.sqrt(max(float(eig[-1]),0))
 return {"status":"ESTIMATE_WITH_UNCERTAINTY","camera_xyz_m":cam.tolist(),"world_xyz_m":world.tolist(),
  "covariance_world_m2":Cworld.tolist(),"principal_sigma_m":[math.sqrt(max(float(x),0)) for x in eig],
  "three_sigma_max_axis_radius_m":radius3,"input":{"pixel_uv":[float(u),float(v)],"depth_m":z,
  "sigma_pixel_px":sigma_pixel,"sigma_depth_m":sigma_depth_m,"occlusion_fraction":occlusion_fraction,
  "timestamp_age_s":timestamp_age_s},"warning":"First-order Gaussian propagation; calibration covariance, depth bias, target extent, rolling shutter and correlated errors are not fully modelled. Not a reachability or actuator safety result."}
def main():
 p=argparse.ArgumentParser();p.add_argument("--u",type=float,required=True);p.add_argument("--v",type=float,required=True);p.add_argument("--depth",type=float,required=True);p.add_argument("--intrinsics",required=True,help="JSON file with K 3x3");p.add_argument("--extrinsics",required=True,help="JSON file with T_world_camera 4x4")
 a=p.parse_args();K=json.load(open(a.intrinsics,encoding="utf-8"))["K"];T=json.load(open(a.extrinsics,encoding="utf-8"))["T_world_camera"]
 print(json.dumps(localise(a.u,a.v,a.depth,K,T),indent=2));return 0
if __name__=="__main__":raise SystemExit(main())
