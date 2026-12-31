#!/usr/bin/env python3
"""Evaluate prediction JSONL against simulator-native appearance labels."""
from __future__ import annotations
import argparse, json
from collections import Counter
from pathlib import Path

CLASSES = ("young_green", "mature_green", "yellow", "brown_aging")

def evaluate(rows):
    matrix = {actual: Counter() for actual in CLASSES}
    evaluated = abstained = 0
    for row in rows:
        actual, predicted = row.get("ground_truth"), row.get("prediction")
        if actual not in CLASSES:
            continue
        if predicted not in CLASSES:
            abstained += 1
            continue
        matrix[actual][predicted] += 1
        evaluated += 1
    per_class = {}
    total_correct = sum(matrix[c][c] for c in CLASSES)
    for cls in CLASSES:
        tp = matrix[cls][cls]
        fp = sum(matrix[a][cls] for a in CLASSES if a != cls)
        fn = sum(matrix[cls][p] for p in CLASSES if p != cls)
        precision = tp / (tp + fp) if tp + fp else 0.0
        recall = tp / (tp + fn) if tp + fn else 0.0
        f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
        per_class[cls] = {"precision": precision, "recall": recall, "f1": f1, "support": sum(matrix[cls].values())}
    macro_f1 = sum(v["f1"] for v in per_class.values()) / len(CLASSES)
    return {"evaluated": evaluated, "abstained": abstained, "coverage": evaluated / (evaluated + abstained) if evaluated + abstained else 0.0, "accuracy_on_covered": total_correct / evaluated if evaluated else None, "macro_f1_on_covered": macro_f1, "per_class": per_class, "confusion_matrix": {k: dict(v) for k, v in matrix.items()}, "note": "Synthetic-distribution metrics only; not real-orchard or biological maturity performance."}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("predictions", type=Path, help="JSONL with ground_truth and prediction fields")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    rows = [json.loads(line) for line in args.predictions.read_text(encoding="utf-8").splitlines() if line.strip()]
    result = evaluate(rows)
    payload = json.dumps(result, indent=2, sort_keys=True)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(payload + "\n", encoding="utf-8")
    print(payload)

if __name__ == "__main__":
    main()
