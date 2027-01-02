# Experiment Protocol — COCONUT-PROMOTION-02
**Protocol basis:** `research/three-volume/EXPERIMENT_PREREGISTRATION_AND_EVALUATION_MATRIX.md` and `PROTOCOL_AMENDMENT_2026-12-31.md`  
**Execution evidence:** Coconut Research CI run 52820934589; artifact 18270791114; integrated source commit 567a4e1b8f269dfa977e555997c99b4413ae85e1.  
**Status:** Existing exploratory synthetic run documented; no physical robot validation.

## Research object and estimand
Depth-only proposals for coconut-like synthetic target geometry. Localization is scored against simulator truth within 0.35 m centre tolerance. Reachability is a separate, robot-specific decision and is currently UNKNOWN.

## Frozen run configurations
Nominal:
`python research/three-volume/tools/run_v2_depth_stress.py --families 180 --seed 20261231 --depth-sigma-m 0.005 --dropout 0.05 --output /tmp/coconut-ci/integrated/v2-nominal.json`

Stress:
`python research/three-volume/tools/run_v2_depth_stress.py --families 180 --seed 20261231 --depth-sigma-m 0.020 --dropout 0.25 --output /tmp/coconut-ci/integrated/v2-stress.json`

Both use 180 scene families, hash-based family split, and 29 held-out test families per condition. Proposals are generated from depth connected components; simulator truth is used only for scoring. Metrics include TP/FP/FN, precision, recall, F1, matched-centre mean/p95 error, raw axis-wise marginal coverage, and validation-calibrated axis-wise marginal coverage. Bootstrap uses 500 scene-family cluster replicates. Validation-only bias and scale correction must not be described as joint 3D calibration.

## Matching contract and metadata discrepancy
The source runner at integrated commit `567a4e1b8f269dfa977e555997c99b4413ae85e1` uses exact maximum-cardinality one-to-one assignment followed by minimum total distance. The generated JSON descriptor still says “greedy one-to-one”; this is a stale hard-coded description. The exact source implementation is the algorithmic contract; the discrepancy is retained and disclosed. Do not silently rewrite the raw artifact.

## Results retained
- Nominal: TP 49, FP 135, FN 7; precision 0.2663, recall 0.8750, F1 0.4083; mean error 0.1519 m; p95 0.2414 m.
- Stress: TP 50, FP 280, FN 6; precision 0.1515, recall 0.8929, F1 0.2591; mean error 0.1524 m; p95 0.2405 m.
- Raw marginal axis coverage x/y/z: nominal [0.816, 0.980, 0.020]; stress [0.740, 0.880, 0.000].
- Product-specific reachability: UNKNOWN. The preliminary base envelope lacks boom/joint/tool/actuator geometry, load-bearing stabilizer geometry, mass, CoG, payload, and soil-bearing model.

## Reproduction and evidence
Run both commands from a clean checkout at the pinned integrated source commit. Preserve raw JSON, scenario logs, uncertainty logs, robot geometry reference, and hashes. The current artifact's aggregate counts were independently recomputed; proposals and geometric matches were not regenerated in the reanalysis. See `RAW_ARTIFACT_REANALYSIS_20270102.md`.

## Deviations / limitations
No actual RGB-D sensor or selected production robot was evaluated. The renderer is synthetic pinhole point-splat depth. High false-proposal counts and low precision remain. Marginal axis coverage is not joint 3D coverage. No product reachability or harvest-success claim is permitted.


## Supplementary illustrative reference-arm model
An explicit fixed-base 3-DOF reference arm was added because actual product geometry is unavailable. Model parameters, obstacle proxies, target grid and all limitations are frozen in `REFERENCE_ROBOT_BENCHMARK_MODEL_20270102.json`. The reproducible run evaluates 100 synthetic target points: 59 reachable within the model, 41 UNKNOWN (40 IK/joint-limit search failures; one sampled path collision), zero proven unreachable. Workspace sampling evaluates 392 configurations, 390 collision-free and 367 0.1 m voxels. This is a separate exploratory benchmark, not part of the V2 localization test set, and not a product reachability result. Torque, tipping, soil bearing, payload deflection and continuous swept-volume proof are not modelled.
