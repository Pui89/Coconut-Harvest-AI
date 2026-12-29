# Integrated Parallel Experiment Execution Plan

**Status:** implementation plan plus initial CPU utilities. Not evidence that images were rendered, models trained, or robot physics were validated.

## Shared workstream WS-A — Common data engine
- Generate deterministic scene-family metadata using `tools/generate_scene_records.py`.
- Validate records against `common/dataset_manifest.schema.json` and `tools/synthetic_truth.py`.
- Run `tools/audit_dataset_splits.py`; freeze split manifests before tuning.
- Build a renderer adapter only after asset provenance/licence/origin approval. Required outputs: RGB, depth, instance masks, boxes, camera intrinsics/extrinsics, point clouds and scene graph references.
- Persist generator version, seed, scene family, asset hashes, label-rule version and record hashes.

## Parallel volume workstreams

### WS-B — Volume 1
1. Implement appearance/material parameter distributions and documented label mapping.
2. Render image sequences and instance masks from the same scene graph.
3. Train a transparent colour/texture baseline and CPU-feasible classical ML baseline.
4. Add a compact learning model only if local CPU and free software constraints permit.
5. Evaluate per-class precision/recall/F1, macro-F1, balanced accuracy, coverage/selective risk, robustness slices, CPU latency and memory.
6. Keep UNKNOWN/out-of-domain samples separate; never claim botanical maturity.

### WS-C — Volume 2
1. Define world/tree/base/camera/tool coordinate frames, SI units and transform convention.
2. Add deterministic RGB-D camera intrinsics/extrinsics, noise, dropout and invalid-depth states.
3. Export simulator-exact target coordinates, geometry, masks and point clouds.
4. Add a named robot kinematic model only when its geometry and joint limits are documented.
5. Compute inverse-kinematics, collision and clearance feasibility; unknown if any model/input is missing.
6. Evaluate supplied localization/reachability logs with `tools/evaluate_localization_reachability.py`; 3D sensor, localization estimator and robot feasibility solver remain to be implemented.

### WS-D — Volume 3
1. Parameterize hazards and operational constraints independently.
2. Implement fail-closed supervisor and simulation-only planner interface.
3. Add collision/swept-volume checks, exclusion zones and clearance margins.
4. Inject sensor dropout, stale timestamps, localization jumps, obstacle appearance, blocked retreat, communications loss and emergency stop.
5. Add a time-expanded grid baseline for a supplied future dynamic-occupancy schedule using `tools/time_expanded_hazard_planner.py`; compare with static A* and explicit wait/no-wait baselines.
6. Log every state, decision, transition, constraint and seed.
6. Use `tools/evaluate_safety_recovery.py` to summarize retained scenario logs; implement and execute planner/hazard/fault simulation before claiming performance.

### WS-E — Scientific publication
- Search current peer-reviewed literature; save query/date/inclusion/exclusion logs.
- Build a claim-to-prior-work novelty matrix and three-volume overlap audit.
- Cite only verified sources with DOI/metadata; no fabricated references.
- Prepare complete methods, results only from executed runs, limitations, data/code statements and journal-specific files.
- Recheck exact quartile/category/year, indexing coverage, all mandatory/optional fees, review-time evidence and author policies from official sources immediately before submission.

### WS-F — Quality and reproducibility
- Unit, integration, schema, adversarial, static and numerical tests.
- Clean-checkout rerun from pinned commit on a declared machine/software environment.
- SHA-256 manifests for source, data, configurations, predictions, figures and manuscripts.
- Independent claim-to-evidence audit and final checklist.

## CPU-first execution order
1. Run metadata generator and tests.
2. Validate data schema and family split isolation.
3. Implement and test renderer adapter with fully cleared asset provenance.
4. Execute Volume 1/2/3 simulation experiments in parallel where interfaces are frozen.
5. Train/evaluate only within local resource budget; record runtime and peak memory.
6. Draft manuscripts only after experiment outputs and citations exist.

## Stop conditions
Stop a data source on unclear rights/origin; stop a split on family leakage; stop a safety result on missing/invalid input; stop a scientific claim without raw run evidence; stop a journal target if ranking or total zero-fee route is not verified. Do not substitute invented evidence.


## Integrated benchmark runners — 2026-12-29

The following CPU/stdlib-first runners connect current components into paired, family-disjoint experiment entry points. They are implemented but remain **NOT RUN** until a run artifact is generated.

### Volume 1 — 3D appearance with nuisance and ablations
```bash
python research/three-volume/tools/run_v1_3d_benchmark.py --families 200 --seed 20261229 --output artifacts/v1_3d/metrics.json
```
Uses the 3D point-splat renderer and nuisance renderer (illumination, texture, foreground depth/mask occlusion), simulator instance masks as an explicitly labelled oracle-ROI upper bound, family-disjoint train/validation/test splits, kNN with validation-only OOD threshold selection, histogram/moments/combined feature ablations, class-prior reference and family-cluster bootstrap intervals. It does not establish biological maturity or end-to-end detection.

### Volume 2 — depth-only multi-target stress
```bash
python research/three-volume/tools/run_v2_depth_stress.py --families 180 --seed 20261229 --depth-sigma-m 0.005 --dropout 0.05 --output artifacts/v2_depth/nominal.json
python research/three-volume/tools/run_v2_depth_stress.py --families 180 --seed 20261229 --depth-sigma-m 0.020 --dropout 0.25 --output artifacts/v2_depth/stress.json
```
Uses depth only at inference; simulator geometry is accessed only for scoring. Reports candidate precision/recall/F1 and matched-centre error under noise/dropout, with family-level holdout. It does not infer reachability. A product-specific robot geometry model is absent; reachability remains UNKNOWN until a dimensioned, versioned model is supplied and independently reviewed.

### Volume 3 — paired dynamic planner comparison
```bash
python research/three-volume/tools/run_v3_planner_comparison.py --scenarios 200 --seed 20261229 --output artifacts/v3_planner/comparison.json
```
Compares static A*, time-expanded A* with waiting, and time-expanded A* without waiting against identical dynamic-occupancy scenarios. Reports path availability and dynamic collision counts. This is a discrete grid baseline comparison, separate from the DH-arm sampled retreat verifier; it is not continuous collision proof or physical safety evidence.

### Execution and evidence rules
- Run nominal and stress configurations with immutable run IDs; preserve exact JSON outputs, logs, source SHA and config SHA.
- Run tests first; if any test fails, stop and fix before benchmark execution.
- Do not place exploratory results into manuscript Results until the runner, output artifact and commit SHA are retained and an independent clean-checkout reproduction succeeds.
- Do not use GitHub Actions as the primary compute environment; use CI only for bounded regression verification. No manual workflow dispatch is required by this plan.


## Latest executed pilot and next confirmatory gates

The integrated runner pilot completed successfully in [CI run 52481289334](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52481289334), artifact `18126574193`. Exact results and limitations are recorded in `MASTER_COMPLETENESS_AUDIT.md` and the six working manuscripts.

Do not promote the pilot directly into final confirmatory claims. Next:
1. V1: at least 300–500 independent scene families, broader texture/morphology/background and illumination/occlusion ranges, and a non-oracle proposal/detection baseline.
2. V2: improve candidate precision before tuning uncertainty; use larger validation families for bias/scale calibration; test depth discontinuity, correlated calibration error, dropout patterns and multi-target overlap. Product reachability remains blocked until a complete dimensioned robot model exists.
3. V3: compare planner/verifier variants with the same occupancy information, add uncertainty in hazard forecasts, and retain an independent reference. Current oracle schedule and dense sampler are not physical or formal safety proof.
4. Re-run clean checkout from the exact commit and retain raw logs, scenario JSON, config/source SHA-256, and artifact digest. Do not use the current pilot as the final Results section without clearly labelling it exploratory.


## Latest executed pilot and next confirmatory gates

The integrated runner pilot completed successfully in [CI run 52481289334](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52481289334), artifact `18126574193`. Exact results and limitations are recorded in `MASTER_COMPLETENESS_AUDIT.md` and the six working manuscripts.

Do not promote the pilot directly into final confirmatory claims. Next:
1. V1: at least 300–500 independent scene families, broader texture/morphology/background and illumination/occlusion ranges, and a non-oracle proposal/detection baseline.
2. V2: improve candidate precision before tuning uncertainty; use larger validation families for bias/scale calibration; test depth discontinuity, correlated calibration error, dropout patterns and multi-target overlap. Product reachability remains blocked until a complete dimensioned robot model exists.
3. V3: compare planner/verifier variants with the same occupancy information, add uncertainty in hazard forecasts, and retain an independent reference. Current oracle schedule and dense sampler are not physical or formal safety proof.
4. Re-run clean checkout from the exact commit and retain raw logs, scenario JSON, config/source SHA-256, and artifact digest. Do not use the current pilot as the final Results section without clearly labelling it exploratory.


## Expanded benchmark result and next gates

The latest successful expanded run is [52484556852](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52484556852), artifact `18130110556`. It executed 300 V1 families, 180 V2 families per condition, 200 paired V3 planner scenarios / 50 families, 500 dynamic-retreat scenarios and 500 compound-fault scenarios.

The expanded results and confidence intervals are in `MASTER_COMPLETENESS_AUDIT.md`. Next:
1. V1: reduce OOD false acceptance (currently 0.444) and illumination sensitivity; add non-oracle detection baseline and broader natural-image-formation variation.
2. V2: reduce false proposals (139 nominal / 279 stress), improve depth-axis estimation and validate uncertainty with realistic correlated sensor errors. Preliminary base-envelope dimensions are not enough to calculate reachability; missing boom/tool/stabilizer/load/COG/payload/soil data must be completed before enabling that calculation.
3. V3: remove oracle future occupancy from the planner comparison, add forecast uncertainty, and strengthen temporal collision proof beyond finite sampling. Product-specific 3D geometry and physical tests remain absent.
4. Freeze protocol/configuration, expand independent families, and perform independent clean-checkout reproduction. Current results are exploratory synthetic evidence, not submission-ready validation.
