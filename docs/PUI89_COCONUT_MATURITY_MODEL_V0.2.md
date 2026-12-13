# PUI89 Coconut Intelligence — Appearance Model v0.2


**C01 research title (Founder-approved 13 December 2026):** Automatic Coconut Appearance-Stage Classification Using Visual and Temporal Features.  
**ชื่อภาษาไทย:** การจำแนกระยะลักษณะปรากฏของมะพร้าวโดยอัตโนมัติด้วยคุณลักษณะภาพและข้อมูลตามเวลา.  
**Scope:** appearance-only classification from measurable visual features and temporal observations; no human annotation or expert-assigned labels. Machine-generated labels are pseudo-labels, not independent ground truth. `UNKNOWN` is used when evidence is insufficient. No claim of biological maturity, internal quality or harvest readiness.

**Status:** CPU-first experimental visual-appearance baseline. Not a validated maturity classifier, fruit detector, harvest-readiness system or safety controller.

## Canonical visual classes

- young_green
- mature_green
- yellow
- brown_aging

These are project-operational visual categories, not universal botanical maturity standards. Exterior colour alone cannot prove physiological maturity, internal quality or harvest readiness. Uncertain/needs-review is a separate abstention state, not a fifth maturity class.

## Version and implementation

Model format: pui89-coconut-appearance-model  
Model version: 0.2.0

The baseline uses deterministic multinomial logistic regression trained from scratch, global RGB histograms/channel statistics and standard-library training math. Optional image decoding requires Pillow already present in the environment. No package is installed and no weights are downloaded.

The model classifies one cropped fruit image. It does not detect or localise fruits in a full orchard image, estimate 3D position or tree height, assess workspace reachability, or control a robot. Predictions are appearance-only outputs. Uncertain or out-of-distribution cases must return `UNKNOWN`; C01 does not route cases to human annotation. Harvest authorization remains false.

## Dataset requirements

Use only original images with documented reuse rights, source URL, creator, licence, retrieval date and SHA-256. Generate provisional labels automatically from documented colour, texture, shape and (where available) temporal-change rules. Store feature measurements, rule/algorithm version, confidence/uncertainty and source group for every pseudo-label. Do not manually assign or correct labels for C01. Pseudo-labels are not independent ground truth. Split by tree, orchard, source or capture session before model development.

Expected layout:

    dataset/
      train/
        young_green/
        mature_green/
        yellow/
        brown_aging/
      validation/
        young_green/
        mature_green/
        yellow/
        brown_aging/
      test/
        young_green/
        mature_green/
        yellow/
        brown_aging/

The trainer reads only train/. Validation and test remain held aside. Do not train until rights, automatic label-generation rules, uncertainty/abstention behaviour and group-separated splits pass reproducible checks. Current repository evidence does not establish an approved real-image training set; training remains blocked until that gate passes.

## Evaluation and release gates

Before claiming performance, freeze a leakage-safe held-out set and report class counts by source group. Evaluate feature/cluster stability, temporal consistency, cross-source and cross-orchard reproducibility, abstention/UNKNOWN coverage, sensitivity to lighting and camera settings, latency, memory and failure examples. Do not report accuracy, precision, recall or F1 against the system's own pseudo-labels as if they were independent ground-truth metrics. Raw probabilities are uncalibrated; confidence thresholds are triage controls only.

The model is not a detector, biological-maturity measurement, harvest-readiness certification or safety controller. No output can authorize cutting or physical action. Future integration requires separate safety, geometry, reachability, collision, exclusion-zone, emergency-stop and independent hardware-interlock gates.

## Current status

- Model code: version 0.2.0 defined.
- Real-image training: NOT RUN — no approved training dataset established.
- Real-image accuracy: NOT MEASURED.
- Physical harvesting: NOT VALIDATED.
