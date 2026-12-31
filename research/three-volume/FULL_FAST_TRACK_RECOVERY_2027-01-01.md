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
- C01: replaced oracle instance-mask feature extraction in the primary classifier path with RGB/depth crops from the largest depth-only proposal, selected without ground-truth access. Ground-truth IoU >= 0.10 is used only to assign positive supervised training examples; validation/test crop selection remains non-oracle. CI run 53016523871 verified this pipeline. Its single-seed held-out result was NO-GO: proposal precision 0.176 / recall 0.976; combined classifier macro-F1 0.157, known coverage 0.779, accuracy among covered 0.284, and unknown false-acceptance 0.674. Five-seed run 53017251459 confirmed the weakness: mean end-to-end macro-F1 0.175 (between-seed 95% t interval 0.122–0.227), proposal precision 0.175, recall 0.984, known coverage 0.664±0.204 and unknown false-acceptance 0.423±0.246. This is materially worse than the former oracle-ROI result and correctly exposes the end-to-end gap.
- C02: fixed geometry-only depth-component filter; raw baseline now retains every localizer candidate before geometry filtering. Added paired family-cluster bootstrap for filtered-minus-raw precision/recall deltas and candidate failure taxonomy (invalid-depth scenes, merged components, fragmentation, geometry rejection reasons). Added full-covariance 3D Mahalanobis coverage with scalar inflation calibrated on validation families only; new code/tests await CI.
- Added regression assertions for C01/C02 proposal outputs, C02 paired-filter inference and taxonomy, and C03 motion/tracking stress.
- Follow-up CI run 53015095265 failed 1 of 127 regression tests: forecast rasterization omitted a cell when a hazard disk intersected a cell corner but not its centre. Corrected the implementation by conservatively expanding the rasterized radius by half the cell diagonal. A fresh CI run is triggered by this fix; not yet verified.
- Enabled push-triggered Coconut Research CI on isolated recovery branches so the exact recovery head can be verified without relying on PR readiness state.
- C03 now supports past-only constant-velocity and quadratic constant-acceleration fits. Excessive observation gaps and explicit track-ID changes fail closed with STOP_HOLD. A stress campaign covers constant velocity, acceleration, turning, missed detections, and identity switches. Geometry-aware generic DH-arm link/hazard collision evaluation remains sampled, not continuous.

## Remaining implementation queue — do not mark PASS
### C01
- Depth-only proposals are now measured on held-out families, but are not yet integrated into classifier feature extraction/training.
- Improve the non-oracle proposal-crop classifier: current held-out macro-F1 is only 0.157 and unknown false-acceptance is 0.674.
- Add OOD AUROC/AUPR and risk-coverage.
- Re-run illumination, texture, occlusion, viewpoint, geometry and unknown-class stress across multiple seeds.
- Existing OOD threshold selection on validation known+unknown samples is retained; test data must remain untouched.

### C02
- Five-seed between-seed mean precision delta was +0.0121 nominal (95% t interval +0.0092 to +0.0151) and +0.0056 stress (+0.0031 to +0.0081); mean nominal recall delta was −0.0049 (interval −0.0184 to +0.0087), stress recall delta 0. These are between-seed intervals, not paired family-cluster inference.
- Execute the new paired family-cluster bootstrap and inspect its confidence intervals. If precision improvement is not statistically supported or recall non-inferiority fails, tune thresholds on validation families only and re-evaluate untouched test families.
- Report joint 3D uncertainty coverage in addition to marginal axis coverage; preserve UNKNOWN reachability until product geometry is complete.
- Do not infer a production robot envelope from the preliminary reference geometry.

### C03
- Execute the new acceleration/turning/missed-detection/track-switching stress campaign and inspect forecast horizon error; improve arbitrary maneuvers and track re-acquisition. The quadratic acceleration fit is only a simplified turning model.
- Extend dynamic collision verification to geometry-aware swept-volume checks; current grid and sampled capsule/sphere checks are not continuous proofs.
- Preserve STOP_HOLD on insufficient tracks or unsupported states.

## Required full Fast Track after integration
1. Source and protocol audit across all three papers.
2. Generator/schema/contract tests and synthetic data integrity checks.
3. Family-disjoint train/validation/test audit and leakage checks.
4. Five-seed coordinated runs; baseline/ablation comparisons and between-seed uncertainty.
5. Nuisance, OOD, sensor-noise, missing-data, and adversarial stress campaigns.
6. Cluster-aware confidence intervals, effect sizes, and calibration metrics.
7. Regenerate results appendices, tables and SVG figures from machine-readable results; integrate verified values into all six EN/TH manuscripts only after the multi-seed artifact audit.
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
RECOVERY IN PROGRESS — NOT PUBLICATION READY. CI passed the proposal-crop C01 head and integrated single-seed smoke campaigns. A five-seed runner is committed and its current CI execution is in progress. C01 end-to-end performance is NO-GO, C02 filter benefit is not statistically established, C03 acceleration/turning/tracking stress and continuous geometry checks are pending verification. Results appendices and figures are not full journal manuscripts; integrate into all six EN/TH manuscripts only after the final evidence audit.
