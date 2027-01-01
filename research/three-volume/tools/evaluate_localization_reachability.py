#!/usr/bin/env python3
"""Evaluate 3D localization and reachability JSONL logs; standard library only.

This evaluates supplied estimates. It does not create camera calibration,
point clouds, robot kinematics, collision geometry, or physical reach evidence.
"""
from __future__ import annotations
import argparse, json, math
from pathlib import Path
from statistics import mean, median

CLASSES = ("reachable", "unreachable", "unknown")

def _vec3(value, field):
    if not isinstance(value, list) or len(value) != 3:
        raise ValueError(f"{field} must be a three-element list")
    out=[]
    for v in value:
        if isinstance(v, bool) or not isinstance(v, (int,float)) or not math.isfinite(float(v)):
            raise ValueError(f"{field} must contain finite numbers")
        out.append(float(v))
    return out

def _p95(values):
    if not values: return None
    ordered=sorted(values)
    return ordered[max(0, math.ceil(0.95*len(ordered))-1)]

def evaluate(rows):
    if not rows: raise ValueError("input must contain at least one record")
    errors=[]; axis_errors=[[],[],[]]; abstained=0; coordinate_frames=set()
    reach_matrix={g:{p:0 for p in CLASSES} for g in CLASSES}
    families={}
    for i,row in enumerate(rows,1):
        if not isinstance(row,dict): raise ValueError(f"record {i} must be an object")
        family=row.get("scene_family_id")
        if not isinstance(family,str) or not family: raise ValueError(f"record {i}: scene_family_id required")
        frame=row.get("coordinate_frame")
        if not isinstance(frame,str) or not frame: raise ValueError(f"record {i}: coordinate_frame required")
        coordinate_frames.add(frame)
        if len(coordinate_frames)>1: raise ValueError("all records must use the same coordinate_frame; transform coordinates before evaluation")
        truth=_vec3(row.get("ground_truth_xyz_m"),f"record {i} ground_truth_xyz_m")
        status=row.get("localization_status")
        estimate=row.get("estimate_xyz_m")
        if status=="estimated":
            pred=_vec3(estimate,f"record {i} estimate_xyz_m")
            delta=[pred[j]-truth[j] for j in range(3)]
            errors.append(math.sqrt(sum(v*v for v in delta)))
            for j,v in enumerate(delta): axis_errors[j].append(abs(v))
        elif status=="abstain":
            if estimate is not None: raise ValueError(f"record {i}: abstention must not contain estimate_xyz_m")
            abstained+=1
        else:
            raise ValueError(f"record {i}: localization_status must be estimated or abstain")
        gt=row.get("ground_truth_reachability")
        pr=row.get("predicted_reachability")
        if gt not in CLASSES or pr not in CLASSES:
            raise ValueError(f"record {i}: reachability labels must be reachable/unreachable/unknown")
        reach_matrix[gt][pr]+=1
        families.setdefault(family,0); families[family]+=1
    total=len(rows); estimated=len(errors)
    false_unreachable=reach_matrix["unreachable"]["reachable"]
    false_unknown=reach_matrix["unknown"]["reachable"]
    unreachable_n=sum(reach_matrix["unreachable"].values())
    unknown_n=sum(reach_matrix["unknown"].values())
    return {
      "records":total,"scene_families":len(families),"coordinate_frame":next(iter(coordinate_frames)),
      "localization":{"estimated":estimated,"abstained":abstained,"coverage":estimated/total,
        "euclidean_error_m":{"mean":mean(errors) if errors else None,"median":median(errors) if errors else None,"p95":_p95(errors)},
        "axis_absolute_error_m":{"x_mean":mean(axis_errors[0]) if axis_errors[0] else None,
          "y_mean":mean(axis_errors[1]) if axis_errors[1] else None,"z_mean":mean(axis_errors[2]) if axis_errors[2] else None}},
      "reachability":{"confusion_matrix":reach_matrix,"false_safe_unreachable":false_unreachable,
        "false_safe_unknown":false_unknown,"false_safe_total":false_unreachable+false_unknown,
        "false_safe_rate_unreachable":false_unreachable/unreachable_n if unreachable_n else None,
        "false_safe_rate_unknown":false_unknown/unknown_n if unknown_n else None},
      "limitations":["Metrics are only as valid as the supplied simulator truth and estimates.",
        "No camera calibration, 3D reconstruction, inverse kinematics, collision checking, or physical reach is implemented by this evaluator."]
    }

def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument("jsonl",type=Path); ap.add_argument("--output",type=Path)
    args=ap.parse_args(); rows=[json.loads(x) for x in args.jsonl.read_text(encoding="utf-8").splitlines() if x.strip()]
    result=evaluate(rows); payload=json.dumps(result,indent=2,sort_keys=True)
    if args.output: args.output.parent.mkdir(parents=True,exist_ok=True); args.output.write_text(payload+"\n",encoding="utf-8")
    print(payload)

if __name__=="__main__": main()
