# Volume 1 Protocol

## Proposed title

*Synthetic-Data-Driven Coconut Appearance-Stage Classification with Deterministic Ground-Truth Generation*

## Research question and bounded contribution
Can procedural synthetic orchard imagery, paired with deterministic simulator metadata, support a reproducible benchmark for four operational coconut appearance categories while explicitly measuring uncertainty and domain-randomization robustness?

This volume studies image appearance only. It does not infer physiological maturity, internal quality, harvest readiness, yield, or harvest authorization.

## Hypotheses to test (not results)
- H1: scene-diverse procedural data can produce a repeatable baseline for the defined visual categories within the simulator domain.
- H2: controlled variation in illumination, viewpoint, scale, occlusion and background changes robustness relative to a non-randomized baseline.
- H3: explicit abstention can reduce confident errors at the cost of lower coverage.

## Label taxonomy
- `young_green`
- `mature_green`
- `yellow`
- `brown_aging`
- Separate state: `UNKNOWN` / `NOT_EVALUABLE`.

The four classes are project-operational visual appearances only. They must not be called verified biological maturity classes. Labels are generated from known material/appearance parameters and rule-versioned simulator metadata. Each record stores scene ID, fruit ID, class rule version, render settings, seed, mask/box, source assets, confidence/ambiguity flags and hashes. No human image annotation, manual correction or expert labels are used.

## Method
1. Define parameterized procedural coconut geometry and material/colour distributions with bounded variation.
2. Generate orchard scenes across tree density, bunch pose, fruit overlap, camera viewpoint, distance, lighting, shadow, weather/background and occlusion.
3. Render RGB and exact instance masks/bounding boxes; store all scene parameters and deterministic labels.
4. Generate fixed, group-separated train/validation/test manifests by scene family, tree instance and random seed family. Prevent near-identical scene variants crossing splits.
5. Compare transparent handcrafted colour/texture baseline, a CPU-feasible classical ML baseline and an appropriately sized learning baseline only if available in the free local toolchain.
6. Tune only on training/validation; freeze test split before final evaluation.
7. Evaluate abstention thresholds and robustness slices; publish failures and class imbalance.

## Minimum metrics
Per-class precision/recall/F1, macro-F1, confusion matrix, balanced accuracy, calibration or confidence reliability (only if method supports it), coverage vs selective risk, unknown/abstention rate, robustness by lighting/viewpoint/occlusion/distance, CPU latency, peak memory and model size. Report confidence intervals or repeated-seed variability with method stated.

## Required baselines and ablations
- Non-randomized vs domain-randomized scene generation.
- Colour-only vs colour+texture/shape features.
- With vs without temporal observations if a sequence task is included.
- Full test distribution vs controlled stress slices.
- No-abstention vs abstention-enabled evaluation.

## Reproducibility artifacts
Generator source, parameter schema, deterministic seeds, asset provenance, raw render manifest, masks/boxes, label derivation code, split files, training/evaluation scripts, run config, raw predictions, metrics, figures and SHA-256 manifest.

## Publication boundary
Synthetic test accuracy is performance on the declared synthetic distribution. It is not real-orchard accuracy. Do not use the C01 pseudo-label rules as independent biological ground truth. Any real-image comparison requires separately approved rights and an explicit non-training evaluation protocol; no manual labels are permitted under this project rule.


## Calibration and selective-prediction analysis

In addition to confusion-matrix and family-cluster uncertainty analysis, report multiclass Brier score, fixed-bin expected calibration error (ECE), reliability-bin counts, and risk–coverage curves for abstention. Declare the bin count and confidence thresholds before evaluating the held-out test split. Select any operational abstention threshold using validation data only. Calibration on synthetic data is distribution-specific and must not be described as real-orchard or biological calibration. The implementation is `tools/appearance_calibration.py`; regression tests are in `tests/test_appearance_calibration.py`.


## 3D renderer implementation status (2026-12-29)

A first low-fidelity 3D point-splat prototype is implemented in `tools/coconut_3d_scene.py`. It generates coconut ellipsoid surface samples, procedural colour variation, pinhole RGB projection, z-buffer depth, per-instance masks and deterministic simulator metadata. The current renderer does not yet establish biological morphology validity, material realism, a non-trivial appearance ontology, or benchmark performance. The earlier 2D renderer remains the only renderer wired to the existing appearance training pipeline. Full 3D V1 confirmatory experiments are still pending.
