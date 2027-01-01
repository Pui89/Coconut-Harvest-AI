#!/usr/bin/env python3
"""Evaluate synthetic 3D localization and reachability predictions from JSONL."""
from __future__ import annotations
import argparse, json, math, statistics
from pathlib import Path

CLASSES = ("reachable", "unreachable", "unknown")

def _vector(value, field):
    if not isinstance(value, list) or len(value) != 3 or any(isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v) for v in value):
        raise ValueError(f"{field} must be a finite 3-vector")
    return value

def _percentile(values, p):
    ordered = sorted(values)
    return ordered[max(0, math.ceil(p * len(ordered)) - 1)] if ordered else None

def evaluate_localization(rows):
    errors, axes, abstained = [], [[], [], []], 0
    for row in rows:
        truth = _vector(row["truth_xyz_m"], "truth_xyz_m")
        pred = row.get("prediction_xyz_m")
        if pred is None:
            abstained += 1
            continue
        pred = _vector(pred, "prediction_xyz_m")
        delta = [pred[i] - truth[i] for i in range(3)]
        errors.append(math.sqrt(sum(v*v for v in delta)))
        for i, value in enumerate(delta):
            axes[i].append(abs(value))
    return {"evaluated":len(errors), "abstained":abstained,
            "mean_euclidean_error_m":statistics.mean(errors) if errors else None,
            "median_euclidean_error_m":statistics.median(errors) if errors else None,
            "p95_euclidean_error_m":_percentile(errors,0.95),
            "mean_absolute_axis_error_m":[statistics.mean(v) if v else None for v in axes],
            "note":"Synthetic simulator benchmark only; not field accuracy."}

def evaluate_reachability(rows):
    matrix={truth:{pred:0 for pred in CLASSES} for truth in CLASSES}
    false_safe=0
    for row in rows:
        truth,pred=row.get("truth"),row.get("prediction")
        if truth not in CLASSES or pred not in CLASSES:
            raise ValueError("truth and prediction must be reachable/unreachable/unknown")
        matrix[truth][pred]+=1
        if pred=="reachable" and truth in {"unreachable","unknown"}:
            false_safe+=1
    tp=matrix["reachable"]["reachable"]
    predicted=sum(matrix[t]["reachable"] for t in CLASSES)
    actual=sum(matrix["reachable"].values())
    return {"confusion_matrix":matrix,"reachable_precision":tp/predicted if predicted else None,
            "reachable_recall":tp/actual if actual else None,"false_safe_count":false_safe,
            "samples":sum(sum(v.values()) for v in matrix.values()),
            "note":"False-safe includes targets whose simulator truth is unreachable or unknown."}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("predictions",type=Path)
    parser.add_argument("--output",type=Path)
    args=parser.parse_args()
    rows=[json.loads(x) for x in args.predictions.read_text(encoding="utf-8").splitlines() if x.strip()]
    result={"localization":evaluate_localization(rows),"reachability":evaluate_reachability(rows)}
    payload=json.dumps(result,indent=2,sort_keys=True)
    if args.output:
        args.output.parent.mkdir(parents=True,exist_ok=True)
        args.output.write_text(payload+"\n",encoding="utf-8")
    print(payload)

if __name__=="__main__":
    main()
