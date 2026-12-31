#!/usr/bin/env python3
"""Reproducible multi-seed campaign for the non-oracle C01 RGB-D detector.

This runner deliberately skips the oracle-ROI appearance classifier so CPU
time is spent on the independent detector. Per-seed family-cluster intervals
are retained; pooled counts are descriptive and are not treated as an
independent-family confidence interval.
"""
from __future__ import annotations
import argparse, json, statistics
from pathlib import Path
try:
    from .run_v1_3d_benchmark import run
except ImportError:
    from run_v1_3d_benchmark import run

def run_campaign(families=200,seeds=(20270111,20270112,20270113,20270114,20270115),
                 *,width=80,height=60,bootstrap_replicates=1000):
    seeds=tuple(seeds)
    if not seeds or len(set(seeds))!=len(seeds) or any(isinstance(x,bool) or not isinstance(x,int) or x<0 for x in seeds):
        raise ValueError("seeds must be unique non-negative integers")
    runs=[]
    for seed in seeds:
        result=run(families,seed,width=width,height=height,detector_only=True,detector_bootstrap_replicates=bootstrap_replicates)
        metrics=result["non_oracle_detection"]
        runs.append({"seed":seed,"families":families,"scenes":result["scenes"],
          "split_counts":result["split_counts"],"metrics":metrics})
    tp=sum(x["metrics"]["true_positive"] for x in runs)
    fp=sum(x["metrics"]["false_positive"] for x in runs)
    fn=sum(x["metrics"]["false_negative"] for x in runs)
    precision=tp/(tp+fp) if tp+fp else 0.0
    recall=tp/(tp+fn) if tp+fn else 0.0
    pooled={"true_positive":tp,"false_positive":fp,"false_negative":fn,
      "precision":precision,"recall":recall,
      "f1":2*precision*recall/(precision+recall) if precision+recall else 0.0,
      "interpretation":"descriptive pooled counts across independent seeded runs; no pooled CI"}
    return {"experiment":"C01_non_oracle_rgbd_detector_multiseed",
      "protocol":"validation-family F1 threshold selection; locked test families; exact maximum-cardinality one-to-one IoU matching",
      "detector":"class_agnostic_rgbd_connected_components_v1",
      "families_per_seed":families,"seeds":list(seeds),"width":width,"height":height,
      "bootstrap_replicates_per_seed":bootstrap_replicates,
      "per_seed_runs":runs,"pooled_descriptive_metrics":pooled,
      "mean_seed_precision":statistics.mean(x["metrics"]["precision"] for x in runs),
      "mean_seed_recall":statistics.mean(x["metrics"]["recall"] for x in runs),
      "mean_seed_f1":statistics.mean(x["metrics"]["f1"] for x in runs),
      "limitations":["synthetic scenes only","detector is class-agnostic connected-components baseline, not a learned detector",
        "no physical camera or orchard validation","per-seed confidence intervals are not pooled across seeds",
        "oracle ROI classifier is not executed in detector-only mode"]}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--families",type=int,default=200)
    parser.add_argument("--seeds",type=int,nargs="+",default=[20270111,20270112,20270113,20270114,20270115])
    parser.add_argument("--width",type=int,default=80); parser.add_argument("--height",type=int,default=60)
    parser.add_argument("--output",type=Path,required=True)
    args=parser.parse_args()
    result=run_campaign(args.families,args.seeds,width=args.width,height=args.height)
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+"\\n",encoding="utf-8")
    print(json.dumps(result["pooled_descriptive_metrics"],indent=2,sort_keys=True))
if __name__=="__main__": main()
