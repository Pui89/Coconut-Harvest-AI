[object Object]

## Integrated experiment-runner implementation — 2026-12-29

| ID | Requirement | Implementation | Status |
|---|---|---|---|
| V1-EXP-01 | Connect 3D renderer + nuisance image formation to train/validation/test feature pipeline | `tools/run_v1_3d_benchmark.py` | IMPLEMENTED_NOT_RUN |
| V1-EXP-02 | Family-disjoint splits, validation-only OOD threshold, kNN baseline, class-prior reference, histogram/moments/combined ablations, family-cluster bootstrap | Same runner | IMPLEMENTED_NOT_RUN |
| V2-EXP-01 | Non-oracle depth-only multi-target proposal evaluation with sensor noise/dropout and one-to-one truth matching for scoring | `tools/run_v2_depth_stress.py` | IMPLEMENTED_NOT_RUN |
| V2-EXP-02 | Product-specific reachability model | No verified dimensioned product robot geometry exists in repository; output must remain UNKNOWN | BLOCKED_BY_MISSING_ENGINEERING_INPUT |
| V3-EXP-01 | Paired static A*, time-expanded A* with wait and no-wait comparisons under identical dynamic occupancy | `tools/run_v3_planner_comparison.py` | IMPLEMENTED_NOT_RUN |
| V3-EXP-02 | Dynamic 3D DH-arm verifier and fault campaign | Existing `run_dynamic_retreat_campaign.py` and `compound_fault_campaign.py` | IMPLEMENTED; full paired confirmatory run NOT_RUN |

**Important:** the new runners and tests are source additions only until CI confirms regression and retained experiment outputs are produced. The commands above are reproducibility entry points, not evidence that those experiments have executed.


## Integrated runner evidence retention follow-up — 2026-12-29

- V1 benchmark report now retains per-scene predictions for each feature ablation, in addition to aggregate metrics and family-cluster intervals.
- V2 depth stress report retains test-family scenario rows and marginal axis-wise 95% coverage diagnostics from the declared first-order pinhole covariance model. These are assumed-error-model diagnostics, not calibrated joint 3D coverage.
- V3 paired planner runner retains each paired scenario decision and dynamic collision outcome.
- Regression assertions cover V2 uncertainty fields. Current runner outputs remain **NOT RUN** until the updated CI benchmark step completes and uploads an artifact.
