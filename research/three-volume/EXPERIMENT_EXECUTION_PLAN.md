# Integrated Parallel Experiment Execution Plan

**Status:** implementation plan plus initial CPU utilities. Not evidence that images were rendered, models trained, or robot physics were validated.

## Shared workstream WS-A — Common data engine
- Generate deterministic scene-family metadata using `tools/generate_scene_records.py`.
- Validate records against `common/dataset_manifest.schema.json` and `tools/synthetic_truth.py`.
- Run `tools/audit_dataset_splits.py`; freeze split manifests before tuning.
- Build a renderer adapter only after asset provenance/licence/origin approval. Required outputs: RGB, depth, instance masks, boxes, camera intrinsics/extrinsics, point clouds and scene graph references.
- Persist generator version, seed, scene family, asset hashes, label-rule version and record hashes.

## Parallel volume workstreams

### WS-B — C01: Automatic Coconut Appearance-Group Classification
1. Implement appearance/material parameter distributions and documented label mapping.
2. Render image sequences and instance masks from the same scene graph.
3. Train a transparent colour/texture baseline and CPU-feasible classical ML baseline.
4. Add a compact learning model only if local CPU and free software constraints permit.
5. Evaluate per-class precision/recall/F1, macro-F1, balanced accuracy, coverage/selective risk, robustness slices, CPU latency and memory.
6. Keep UNKNOWN/out-of-domain samples separate; never claim botanical maturity.

### WS-C — C02: Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction
1. Define world/tree/base/camera/tool coordinate frames, SI units and transform convention.
2. Add deterministic RGB-D camera intrinsics/extrinsics, noise, dropout and invalid-depth states.
3. Export simulator-exact target coordinates, geometry, masks and point clouds.
4. Add a named robot kinematic model only when its geometry and joint limits are documented.
5. Compute inverse-kinematics, collision and clearance feasibility; unknown if any model/input is missing.
6. Evaluate 3D Euclidean and axis-wise error, range/occlusion slices, valid-depth coverage, reachability confusion matrix and false-safe rate.

### WS-D — Separate technical R&D: simulation-only safety planning/recovery (outside the canonical 12 topics)
1. Parameterize hazards and operational constraints independently.
2. Implement fail-closed supervisor and simulation-only planner interface.
3. Add collision/swept-volume checks, exclusion zones and clearance margins.
4. Inject sensor dropout, stale timestamps, localization jumps, obstacle appearance, blocked retreat, communications loss and emergency stop.
5. Log every state, decision, transition, constraint and seed.
6. Evaluate collision/violation rates, minimum clearance, fault detection, safe-stop, false-safe, recovery success and computation time.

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
4. Execute C01 and C02 experiments in parallel where interfaces are frozen; keep Volume 3 technical R&D separate from the canonical 12-topic paper count.
5. Train/evaluate only within local resource budget; record runtime and peak memory.
6. Draft manuscripts only after experiment outputs and citations exist.

## Stop conditions
Stop a data source on unclear rights/origin; stop a split on family leakage; stop a safety result on missing/invalid input; stop a scientific claim without raw run evidence; stop a journal target if ranking or total zero-fee route is not verified. Do not substitute invented evidence.


## Canonical 12-topic correction
The two Coconut Q1-target manuscripts are exactly C01 (Automatic Coconut Appearance-Group Classification under Visual Variations) and C02 (Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction). The earlier three-topic real-image set is cancelled. Volume 3 safety/recovery work is separate technical R&D outside the canonical 12-topic count; do not treat it as a third Coconut paper.
