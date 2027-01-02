# Experiment Protocol — COCONUT-PROMOTION-01
**Protocol basis:** `research/three-volume/EXPERIMENT_PREREGISTRATION_AND_EVALUATION_MATRIX.md` and `PROTOCOL_AMENDMENT_2026-12-31.md`  
**Execution evidence:** Coconut Research CI run 52820934589; artifact 18270791114; integrated source commit 567a4e1b8f269dfa977e555997c99b4413ae85e1.  
**Status:** Existing exploratory run documented; this file is a promotion-track protocol crosswalk, not a retrospective claim of preregistration.

## Research object and estimand
Four simulator-defined visible-appearance codes (`young_green`, `mature_green`, `yellow`, `brown_aging`) plus a separate unknown/OOD state. These are not botanical maturity labels. The estimand is within-simulator performance on held-out scene families under the declared synthetic renderer and nuisance settings.

## Frozen run configuration
- Integrated command: `python research/three-volume/tools/run_v1_3d_benchmark.py --families 300 --seed 20261231 --output /tmp/coconut-ci/integrated/v1-3d.json`
- Families/scenes: 300 families, 1,500 scenes.
- Family-disjoint partitions: 1,095 train / 190 validation / 215 test; test includes 43 families, 172 known and 43 unknown records.
- Classifier: 7-nearest-neighbours; standardization fit on train only.
- Feature ablations: RGB histogram, RGB moments, combined.
- OOD threshold: selected on validation known+unknown records by balanced accuracy; test not used for threshold choice.
- ROI: simulator instance mask (oracle upper bound); not end-to-end detection.
- Primary metrics: macro-F1 with abstention penalty, known coverage, accepted-known accuracy, unknown rejection/false acceptance.
- Uncertainty: 500-replicate scene-family cluster bootstrap.
- Stress slices: illumination low/mid/high and occlusion low/high; descriptive only.

## Results retained
RGB moments: macro-F1 0.5755 (family CI 0.4937–0.6580), coverage 0.8198, accepted-known accuracy 0.6383, unknown rejection 0.6279, false acceptance 0.3721 (16/43 unknown records). Histogram: macro-F1 0.5073; combined: 0.5454. High-illumination RGB-moments macro-F1 0.492.

## Required interpretation
The test shows a synthetic benchmark prototype only. It does not validate biological maturity, harvest readiness, real orchard distribution, cultivars/seasons, real cameras, or field performance. Oracle ROI must be disclosed. The false-acceptance rate is a material failure mode, not a result to omit.

## Reproduction and evidence
Use the exact command above from a clean checkout at the pinned integrated source commit. Preserve raw predictions, configuration, scene manifests, environment, and hashes. The current artifact was generated in the PR CI run; independent local clean-checkout reproduction has not been completed. For retained aggregate reanalysis see `RAW_ARTIFACT_REANALYSIS_20270102.md` and `tools/reanalyze_coconut_ci_artifact.py`.

## Deviations / limitations
This promotion-track protocol maps an already executed synthetic campaign. It does not claim a new experiment or preregistration after data inspection. Real-image validation is absent by project constraint; claims remain simulator-bounded.


## Supplementary non-oracle detection audit — separate renderer, post hoc
A separate RGB-only pixel-segmentation baseline was evaluated on the 800-scene 2D render audit (not the 3D integrated V1 dataset). A diagonal Gaussian RGB model was trained from training split pixels using masks as supervision; inference used RGB only. Validation selected log-likelihood threshold 8 and minimum component area 4 pixels. The family split was 635/85/80 images (127/17/16 families). Held-out object detection was 80/80 TP, 0 FP, 0 FN; pixel IoU 0.825. This exploratory supplemental audit was performed after the main CI artifact and is not a preregistered or confirmatory result. It demonstrates toy-renderer separability and does not remove the oracle ROI from the 3D V1 experiment. See `NON_ORACLE_2D_RENDER_AUDIT_20270102.md`.
