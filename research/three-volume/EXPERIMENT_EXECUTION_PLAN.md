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
