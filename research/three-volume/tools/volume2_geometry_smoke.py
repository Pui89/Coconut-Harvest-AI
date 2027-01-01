#!/usr/bin/env python3
"""Deterministic Volume 2 geometry smoke fixture; explicitly not a product robot."""
from __future__ import annotations
import argparse
import json
import math
from pathlib import Path
from rgbd_camera_model import simulate_depth
from depth_mask_localization import localize_depth_object
from robot_kinematics import inverse_kinematics_position, collision_check

def run():
    intr={"width":9,"height":9,"fx":100.0,"fy":100.0,"cx":4.0,"cy":4.0}
    target_points=[[0.04,0,2],[-0.04,0,2],[0,0.04,2],[0,-0.04,2],[0,0,1.95],[0,0,2.05]]
    camera=simulate_depth(target_points,intr,seed=17)
    localization=localize_depth_object(camera["depth_m"],camera["source_point_index"],range(len(target_points)),intr)
    arm=[
      {"a":1.0,"d":0.0,"alpha":0.0,"theta_offset":0.0,"q_min":-math.pi,"q_max":math.pi,"type":"revolute","link_radius_m":0.04},
      {"a":1.0,"d":0.0,"alpha":0.0,"theta_offset":0.0,"q_min":-math.pi,"q_max":math.pi,"type":"revolute","link_radius_m":0.04}
    ]
    ik=inverse_kinematics_position(arm,[1,1,0],initial=[0.4,0.4])
    collision=collision_check(arm,ik["joint_values"],[{"center_m":[5,5,5],"radius_m":0.1}]) if ik["reachable"] else {"collision_free":False,"collisions":[]}
    return {
      "camera":{"valid_depth_pixels":sum(v>0 for row in camera["depth_m"] for v in row),"width":intr["width"],"height":intr["height"],"seed":camera["seed"]},
      "oracle_mask_localization":{"status":localization["status"],"estimate_xyz_m":localization["estimate_xyz_m"],"ground_truth_xyz_m":[0,0,2],"valid_depth_coverage":localization["valid_depth_coverage"],"error_m":math.dist(localization["estimate_xyz_m"],[0,0,2]) if localization["estimate_xyz_m"] else None,"scope":"simulator point-ID mask; not an RGB segmentation model"},
      "kinematics_fixture":{"solver_reached_target":ik["reachable"],"position_error_m":ik["position_error_m"],"collision_free_for_fixture":collision["collision_free"]},
      "model_scope":"illustrative two-link mathematical fixture only; not a coconut harvester design, calibrated sensor, selected arm, or physical reach evidence",
      "physical_validation":"NOT_PERFORMED"
    }

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--output",type=Path)
    a=ap.parse_args()
    r=run()
    s=json.dumps(r,indent=2,sort_keys=True)
    if a.output:
        a.output.parent.mkdir(parents=True,exist_ok=True)
        a.output.write_text(s+"\n",encoding="utf-8")
    print(s)

if __name__=="__main__":
    main()
