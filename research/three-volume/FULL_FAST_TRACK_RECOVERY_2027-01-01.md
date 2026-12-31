# Full Fast Track Recovery — 2027-01-01

## Scope and preservation
- Canonical repository: Pui89/Coconut-Harvest-AI.
- Source baseline: commit 3ef084d864db5bb9b606675e497f520016ab80a3.
- Recovery branch: research/full-fast-track-recovery-20270101.
- Existing Draft PR #439 and its source branch are preserved; no force-push, merge, deletion, topic replacement, or result suppression.
- Permanent paper IDs remain PUI89-PSP-C01, PUI89-PSP-C02, PUI89-PSP-C03.

## Evidence status at intake
- Previous CI run 52820934589 passed its recorded 140/140 checks on its own tested commit.
- That result is not evidence that the recovery branch or later source changes pass.
- Prior integrated report records C01/C02/C03 as NO-GO on their reported metrics. Those failures remain in the historical record.
- Synthetic-only evidence must not be described as botanical, field, hardware, or physical-safety validation.

## Implemented in this recovery branch
- Added tools/observed_motion_forecast.py: past-observation-only constant-velocity hazard forecasting, residual/process-noise inflation, conservative grid rasterization, and fail-closed behavior when observations are absent/invalid.
- Added tests/test_observed_motion_forecast.py for velocity, horizon progression, uncertainty inflation, missing history, duplicate timestamps, and invalid parameters.
- Added tools/run_v3_observed_forecast_campaign.py: paired static, observation-only forecast, and explicitly labelled oracle upper-bound benchmark.
- Added tests/test_v3_observed_forecast_campaign.py and wired the new campaign into Coconut Research CI.
- Enabled push-triggered Coconut Research CI on isolated recovery branches so the exact recovery head can be verified without relying on PR readiness state.
- This is an implementation building block for C03; it does not by itself close C03 or replace the integrated planner comparison.

## Remaining implementation queue — do not mark PASS
### C01
- Replace simulator-instance-mask ROI dependence with a deployable RGB/depth proposal stage.
- Add explicit proposal recall/precision, per-family held-out evaluation, proposal-to-classifier end-to-end metrics, OOD AUROC/AUPR and risk-coverage.
- Re-run illumination, texture, occlusion, viewpoint, geometry and unknown-class stress across multiple seeds.
- Existing OOD threshold selection on validation known+unknown samples is retained; test data must remain untouched.

### C02
- Reduce trunk/frond/background false proposals with a validated geometry/depth proposal filter; do not tune on test families.
- Add detector-level precision/recall and candidate-level failure taxonomy, including invalid depth, merged components and fragmentation.
- Report joint 3D uncertainty coverage in addition to marginal axis coverage; preserve UNKNOWN reachability until product geometry is complete.
- Do not infer a production robot envelope from the preliminary reference geometry.

### C03
- Integrate observed_motion_forecast into the paired planner benchmark and compare against static A*, oracle-future upper bound (clearly labelled), and observation-only forecast planner.
- Add acceleration/turning/missed-detection/track-switching stress, forecast horizon error and calibration.
- Extend dynamic collision verification to geometry-aware swept-volume checks; current grid and sampled capsule/sphere checks are not continuous proofs.
- Preserve STOP_HOLD on insufficient tracks or unsupported states.

## Required full Fast Track after integration
1. Source and protocol audit across all three papers.
2. Generator/schema/contract tests and synthetic data integrity checks.
3. Family-disjoint train/validation/test audit and leakage checks.
4. Multi-seed runs; baseline and ablation comparisons.
5. Nuisance, OOD, sensor-noise, missing-data, and adversarial stress campaigns.
6. Cluster-aware confidence intervals, effect sizes, and calibration metrics.
7. Manuscript/table/figure regeneration from machine-readable results.
8. SHA-256, provenance, exact command/environment, and artifact audit.
9. CI rerun on the exact recovery head; inspect every job and artifact.
10. Independent final readiness audit. Any unmet criterion remains FAIL/HOLD.

## Current decision
RECOVERY IN PROGRESS — NOT PUBLICATION READY. The new modules are not claimed PASS until the repository CI executes on the exact recovery commit and all test evidence is inspected. C01 and C02 implementation are still outstanding; this is a partial technical implementation, not a completed three-paper recovery.
