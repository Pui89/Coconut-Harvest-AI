#!/usr/bin/env python3
"""Calibration and selective-risk metrics for synthetic appearance classifiers.

Input probabilities must be model outputs over the declared classes. This module
does not infer biological maturity and does not validate sim-to-real transfer.
"""
from __future__ import annotations
import math

def _finite(x):
    return not isinstance(x, bool) and isinstance(x, (int, float)) and math.isfinite(float(x))

def evaluate_calibration(rows, classes, *, bins=10):
    if not isinstance(classes, (list, tuple)) or not classes or len(set(classes)) != len(classes):
        raise ValueError("classes must be unique and non-empty")
    if isinstance(bins, bool) or not isinstance(bins, int) or bins < 2:
        raise ValueError("bins must be an integer >= 2")
    if not isinstance(rows, (list, tuple)) or not rows:
        raise ValueError("rows must be a non-empty sequence")
    records = []
    for i, row in enumerate(rows):
        if not isinstance(row, dict) or row.get("ground_truth") not in classes:
            raise ValueError(f"row {i}: invalid ground_truth")
        probs = row.get("probabilities")
        if not isinstance(probs, dict) or set(probs) != set(classes):
            raise ValueError(f"row {i}: probabilities must contain exactly the declared classes")
        values = [probs[c] for c in classes]
        if not all(_finite(v) and 0 <= float(v) <= 1 for v in values):
            raise ValueError(f"row {i}: probabilities must be finite and in [0,1]")
        total = sum(float(v) for v in values)
        if abs(total - 1.0) > 1e-6:
            raise ValueError(f"row {i}: probabilities must sum to one")
        winner = max(classes, key=lambda c: float(probs[c]))
        confidence = float(probs[winner])
        correct = winner == row["ground_truth"]
        brier = sum((float(probs[c]) - (1.0 if c == row["ground_truth"] else 0.0)) ** 2 for c in classes)
        records.append({"confidence": confidence, "correct": correct, "brier": brier,
                        "ground_truth": row["ground_truth"], "prediction": winner})
    n = len(records)
    ece = 0.0
    calibration_bins = []
    for b in range(bins):
        lo, hi = b / bins, (b + 1) / bins
        selected = [r for r in records if lo <= r["confidence"] < hi or (b == bins - 1 and r["confidence"] == 1.0)]
        if selected:
            acc = sum(r["correct"] for r in selected) / len(selected)
            conf = sum(r["confidence"] for r in selected) / len(selected)
            ece += len(selected) / n * abs(acc - conf)
        else:
            acc = conf = None
        calibration_bins.append({"bin": b, "lower": lo, "upper": hi, "count": len(selected),
                                 "accuracy": acc, "mean_confidence": conf})
    return {
        "n": n,
        "accuracy": sum(r["correct"] for r in records) / n,
        "mean_brier_score": sum(r["brier"] for r in records) / n,
        "expected_calibration_error": ece,
        "mean_confidence": sum(r["confidence"] for r in records) / n,
        "calibration_bins": calibration_bins,
        "scope": "Calibration is measured only on the supplied held-out synthetic distribution; it does not establish biological validity or field calibration."
    }

def evaluate_selective_risk(rows, classes, *, confidence_thresholds=(0.5, 0.6, 0.7, 0.8, 0.9)):
    if not isinstance(rows, (list, tuple)) or not rows:
        raise ValueError("rows must be a non-empty sequence")
    if not classes or len(set(classes)) != len(classes):
        raise ValueError("classes must be unique and non-empty")
    prepared = []
    for i, row in enumerate(rows):
        if not isinstance(row, dict) or row.get("ground_truth") not in classes:
            raise ValueError(f"row {i}: invalid ground_truth")
        probs = row.get("probabilities")
        if not isinstance(probs, dict) or set(probs) != set(classes):
            raise ValueError(f"row {i}: invalid probability keys")
        vals = [probs[c] for c in classes]
        if not all(_finite(v) and 0 <= float(v) <= 1 for v in vals) or abs(sum(map(float, vals))-1) > 1e-6:
            raise ValueError(f"row {i}: invalid probabilities")
        pred = max(classes, key=lambda c: float(probs[c]))
        prepared.append((float(probs[pred]), pred == row["ground_truth"]))
    points = []
    for threshold in confidence_thresholds:
        if not _finite(threshold) or not 0 <= float(threshold) <= 1:
            raise ValueError("thresholds must be finite and in [0,1]")
        selected = [ok for conf, ok in prepared if conf >= float(threshold)]
        coverage = len(selected) / len(prepared)
        accuracy = sum(selected) / len(selected) if selected else None
        points.append({"threshold": float(threshold), "accepted": len(selected), "coverage": coverage,
                       "selective_accuracy": accuracy, "selective_risk": 1.0-accuracy if accuracy is not None else None})
    return {"n": len(prepared), "curve": points,
            "scope": "Selective risk/coverage on supplied synthetic records only; threshold selection must use validation data, not the held-out test set."}
