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
- C01: replaced oracle instance-mask feature extraction in the primary classifier path with RGB/depth crops from the largest depth-only proposal, selected without ground-truth access. Ground-truth IoU >= 0.10 is used only to assign positive supervised training examples; validation/test crop selection remains non-oracle. CI run 53016523871 verified this pipeline. Its held-out result remains NO-GO: proposal precision 0.176 / recall 0.976; combined classifier macro-F1 0.157, known coverage 0.779, accuracy among covered 0.284, and unknown false-acceptance 0.674. This is materially worse than the former oracle-ROI result and correctly exposes the end-to-end gap.
- C02: added a fixed geometry-only depth-component proposal filter and changed the stress runner to report raw unfiltered baseline metrics alongside filtered metrics; test-family scores remain held out.
- Added regression assertions for the new C01/C02 outputs.
- Follow-up CI run 53015095265 failed 1 of 127 regression tests: forecast rasterization omitted a cell when a hazard disk intersected a cell corner but not its centre. Corrected the implementation by conservatively expanding the rasterized radius by half the cell diagonal. A fresh CI run is triggered by this fix; not yet verified.
- Enabled push-triggered Coconut Research CI on isolated recovery branches so the exact recovery head can be verified without relying on PR readiness state.
- This is an implementation building block for C03; it does not by itself close C03 or replace the integrated planner comparison.

## Remaining implementation queue — do not mark PASS
### C01
- Depth-only proposals are now measured on held-out families, but are not yet integrated into classifier feature extraction/training.
- Improve the non-oracle proposal-crop classifier: current held-out macro-F1 is only 0.157 and unknown false-acceptance is 0.674.
- Add OOD AUROC/AUPR and risk-coverage.
- Re-run illumination, texture, occlusion, viewpoint, geometry and unknown-class stress across multiple seeds.
- Existing OOD threshold selection on validation known+unknown samples is retained; test data must remain untouched.

### C02
- Current single-seed raw-vs-filtered deltas are small (+0.014 nominal precision, +0.005 stress precision) and statistical significance is unknown.
- Add paired family-cluster bootstrap confidence intervals for precision/recall deltas and candidate-level failure taxonomy, including invalid depth, merged components and fragmentation.
- Report joint 3D uncertainty coverage in addition to marginal axis coverage; preserve UNKNOWN reachability until product geometry is complete.
- Do not infer a production robot envelope from the preliminary reference geometry.

### C03
- Add acceleration/turning/missed-detection/track-switching stress, forecast horizon error and calibration. Current forecaster remains constant-velocity only.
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

## Verification failures and corrective actions
- First exact-head regression run exposed a coordinate-axis indexing defect in the new motion regression (x/y means indexed as 1/2 into a two-element vector). Fixed by mapping point axes 1/2 to mean indices 0/1.
- The next run exposed a test expectation error: the expected occupied cells were calculated from the first observation rather than the last observed position. Corrected the expected cells using the recorded track.
- The Volume 2 test also assumed the first scenario log row belonged to the test split. Corrected the assertion to check all split rows and made raw/filtered candidate counts available in every split.
- A later CI run (53015095265) still failed the forecast-cell assertion (1 failure / 127 tests). Root cause: centre-only cell inclusion under-approximated the occupied cell area. Fixed in commit b12e4b30a7cb33a821133de14d0dcde9293defc5 by adding a conservative half-cell-diagonal coverage margin.
- Follow-up CI run 53016050381 passed all 127 regression tests and completed shared synthetic metadata audit, Volume 1 render/evaluation, Volume 2 geometry smoke, Volume 3 fault campaign, and integrated three-volume benchmark smoke campaigns. Artifact uploaded (SHA-256 1f1d5d2f4fe4a4798096d63e498fdb1fddbf7bc13b20830de40a957f70f434bb).
- CI run 53016523871 passed all 127 regression tests and all integrated single-seed smoke campaigns on the proposal-crop C01 head; artifact uploaded (SHA-256 7ced1654885b635b7e1bf7a7c694ec747b3460c37d9947fff9a1aaddab8c5481). C01's low end-to-end metrics above are retained as a NO-GO result, not hidden.
- These are recorded as FAIL-then-FIX events; no failed run is erased or represented as PASS. The latest recovery head still requires a fresh CI result after these fixes.

## Current decision
RECOVERY IN PROGRESS — NOT PUBLICATION READY. CI passed the exact proposal-crop C01 head and integrated single-seed smoke campaigns, but C01 end-to-end performance is NO-GO, C02 filter benefit is not statistically established, and C03 advanced motion/continuous geometry checks remain open. A five-seed coordinated runner and result-generated Markdown/SVG artifacts are being added; it must execute and be inspected before the multi-seed gate can pass.
