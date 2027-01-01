# Integrated Three-Volume Fresh-Seed Rerun Report — 2026-12-31

**Repository:** [Pui89/Coconut-Harvest-AI](https://github.com/Pui89/Coconut-Harvest-AI)  
**Branch:** `research/three-volume-parallel-plan-20261228`  
**CI run:** [Coconut Research CI #52820934589](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52820934589)  
**Tested source commit:** `0c7dd505fb6a7ac3f5e90d6782855ea86c175853`  
**Post-run code synchronization commit:** `7ae83aa139e7eaaf56940ccfada53310457975f9` (restores the V3 evaluator/tests to the exact tested source content and corrects only the V2 matcher-description string; no algorithm behavior changed).  
**Evidence artifact:** [18270791114](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52820934589/artifacts/18270791114)  
**Artifact ZIP SHA-256:** `a6563617092098646e0dbe01a428caed2c168e630690640c17061267d3a22b22`

## 1. Execution result

- Standard-library tool tests: **24/24 passed**.
- Three-volume regression tests: **116/116 passed**.
- Total: **140/140 passed**.
- PR workflow checks: **12/12 succeeded**.
- Shared synthetic metadata audit: 5,000 records / 1,000 families; train 4,035, validation 460, test 505; audit passed.
- Rendering audit: **800/800 scenes passed**, no manifest errors.
- Integrated V1, V2 nominal/stress, V3 planner, dynamic-retreat and compound-fault campaigns completed.
- Separate V3 fault campaign: 140 scenarios; separate 2D grid campaign: 120 scenarios.
- No physical hardware or actuator commands were used.

## 2. Corrective changes included in the tested source

1. **C01 OOD calibration:** threshold is selected on validation known and unknown examples using balanced accuracy; held-out test labels are not used for threshold selection. Validation stratum counts and calibration rates are recorded.
2. **C02 assignment:** candidate-to-ground-truth matching is exact maximum-cardinality one-to-one assignment, then minimum total 3D distance, replacing candidate-order greedy matching.
3. **C02 frame integrity:** aggregate localization metrics reject mixed coordinate frames.
4. **C03 metric integrity:** false-safe decisions are separated from unsafe outcomes (collision/exclusion-zone violation); impossible fault/recovery flag combinations are rejected. A verified replanned path after a dynamic hazard is not incorrectly labelled false-safe simply because no stop occurred.
5. Regression tests cover each correction. The final source CI run passed.

Two intermediate CI attempts exposed an incorrect threshold tie-break expectation and an over-broad interpretation of `safe_stop=false`; both were corrected before the final successful run. The final regression suite includes tests for the corrected semantics.

## 3. Volume 1 — appearance-state and open-set recognition

**Design:** 300 scene families / 1,500 3D point-splat scenes; family-disjoint split 1,095 train / 190 validation / 215 test; 43 held-out test families (172 known and 43 unknown records). 7-nearest-neighbour with train-only standardization. 500 family-cluster bootstrap replicates.

| Feature mode | Known coverage | Accepted-known accuracy | Macro-F1 with abstention penalty (95% family CI) | Unknown rejection | Unknown false acceptance |
|---|---:|---:|---:|---:|---:|
| RGB histogram | 0.785 | 0.578 | 0.507 (0.436–0.584) | 0.651 | 0.349 |
| RGB moments | 0.820 | 0.638 | **0.575 (0.494–0.658)** | 0.628 | 0.372 |
| Combined | 0.785 | 0.622 | 0.545 (0.461–0.621) | 0.651 | 0.349 |

Class-prior baseline accuracy was 0.25. RGB moments achieved the best macro-F1, but falsely accepted 16/43 unknown records. Histogram/combined rejected 28/43 unknown records but had lower macro-F1.

Validation calibration used 152 known and 38 unknown examples:
- Histogram: threshold 1.331; known acceptance 0.829; unknown rejection 0.711; balanced accuracy 0.770.
- Moments: threshold 0.619; known acceptance 0.868; unknown rejection 0.684; balanced accuracy 0.776.
- Combined: threshold 1.577; known acceptance 0.816; unknown rejection 0.711; balanced accuracy 0.763.

For RGB moments, held-out nuisance slices gave macro-F1 0.682 (low illumination), 0.530 (mid), 0.492 (high); high-occlusion 0.593 and low-occlusion 0.541. These are descriptive slices of the same held-out set, not independent cohorts.

**Still not passed:** unknown false acceptance remains 0.372 for the best macro-F1 mode; high-illumination macro-F1 is 0.492; oracle instance-mask ROI remains; labels are simulator appearance codes, not botanical maturity; no natural orchard or field validation. C01 remains **NO-GO for submission**.

## 4. Volume 2 — depth-only localization and uncertainty

**Design:** 180 scene families; 29 held-out test families per condition; exact one-to-one matching; fixed 0.35 m centre tolerance; 500 family-cluster bootstrap replicates.

| Condition | Precision (95% CI) | Recall (95% CI) | F1 (95% CI) | Mean centre error (95% CI) | p95 error | False proposals |
|---|---:|---:|---:|---:|---:|---:|
| Nominal, σ=5 mm, 5% dropout | 0.266 (0.235–0.299) | 0.875 (0.800–0.944) | 0.408 (0.370–0.448) | 0.152 m (0.143–0.161) | 0.241 m | 135 |
| Stress, σ=20 mm, 25% dropout | 0.152 (0.128–0.173) | 0.893 (0.810–0.965) | 0.259 (0.223–0.291) | 0.152 m (0.139–0.167) | 0.241 m | 280 |

Raw marginal 95% axis coverage (x/y/z):
- Nominal: [0.816, 0.980, 0.020].
- Stress: [0.740, 0.880, 0.000].

Validation-only bias/scale correction:
- Nominal: 63 matched targets per axis; bias [0.007, 0.003, −0.140] m; scale [4.37, 1.00, 3.74]; held-out marginal coverage [0.918, 0.980, 0.898].
- Stress: 61 matched targets per axis; bias [0.007, −0.001, −0.129] m; scale [4.76, 1.73, 2.24]; held-out marginal coverage [0.980, 0.940, 1.000].

These are marginal axis-wise intervals, not joint 3D calibration. The large scale corrections and depth-axis bias show that raw uncertainty is poorly specified.

**Artifact metadata caveat:** the V2 JSON descriptor's matcher label is stale; inspect the tested source commit and regression test for the actual exact assignment implementation. The branch metadata string is corrected, but the run artifact was not regenerated. **Still not passed:** precision remains low (0.266 nominal / 0.152 stress); false proposals remain high (135 / 280); raw depth-axis coverage remains 0.020 / 0.000; calibrated marginal coverage is not joint 3D calibration; product-specific reachability remains **UNKNOWN** because the complete robot/tool/stabilizer/mass/CoG/payload/soil model is absent. C02 remains **NO-GO for submission**.

## 5. Volume 3 — dynamic hazards, retreat and fail-closed supervision

**Paired dynamic-grid planner:** 200 scenarios / 50 hazard families. Static A* had 74/200 dynamic collisions (0.370; Wilson 95% CI 0.306–0.439; family-cluster CI 0.335–0.405). Time-expanded A* with and without waiting had 0/200 (Wilson upper 0.01885; family-cluster interval 0–0) while receiving exact future occupancy (oracle). Paired exact McNemar p = 1.06 × 10⁻²² (74 discordant pairs, none reverse).

**Separate 2D grid hazard/fault campaign:** 120 scenarios; 42 dynamic-hazard scenarios; 28 hazard safe-stops and 14 verified replanned paths; 48/48 injected faults detected; zero collisions, exclusion-zone violations or false-safe decisions; minimum abstract clearance 0.1036 m. This is tied to a 0.25 m grid cell and one-cell footprint, not mechanical clearance.

**Separate fault/recovery campaign:** 140 scenarios; 122/122 injected faults detected; 126 safe-stops; 18 recovery attempts, 14 successful (0.778); zero collisions, exclusion-zone violations or false-safe decisions. Four unsuccessful attempts remain unsuccessful outcomes.

**Dynamic retreat verifier:** 500 generic DH-arm scenarios; dense reference flagged 173 collision scenarios (0.346; Wilson 95% CI 0.306–0.389); 252 verified retreats (0.504; Wilson 95% CI 0.460–0.548); 248 STOP_HOLD; 75 conservative stops; 22,178 hazard pairs; zero false-safe against the 50-subdivision sampled reference. Exact one-sided 95% upper bound for 0/500 is 0.00597 (Wilson upper 0.00762).

**Compound-fault supervisor:** 500 scenarios / 1,400 injected fault events; STOP_HOLD 500/500; zero false-safe; no actuator commands. Exact one-sided 95% upper bound for 0/500 is 0.00597.

**Still not passed:** time-expanded planner receives oracle future occupancy; the robot is a generic two-link DH fixture; the retreat reference is sampled, not continuous-time proof; no physical braking/actuator/human/animal dynamics or hardware safety chain; 14/18 recovery attempts succeeded, not all. Zero false-safe in finite synthetic scenarios is not a physical safety guarantee or certification. C03 remains **NO-GO for submission**.

## 6. Final decision and remaining gates

**Software/simulator verification: PASS. Scientific and publication validation: HOLD / NO-GO.**

All three manuscripts remain working drafts. Remaining gates:
- C01: non-oracle detector, lower OOD false acceptance, illumination and morphology/texture/background robustness, and independent reproduction.
- C02: substantial false-positive reduction, realistic depth sensor error, joint 3D uncertainty calibration, complete product-specific robot/tool geometry and reachability.
- C03: non-oracle hazard perception/prediction, matched-information planner comparison, product-specific 3D swept-volume verification, continuous or conservatively bounded collision analysis, and independent safety review.
- Cross-volume: clean-checkout independent reproduction; provenance/licence/origin audit; systematic literature screening and reference/DOI audit; final journal scope/format/fees checks; author-confirmed declarations.

No botanical maturity, field performance, product reachability, physical safety, conformity or certification claim is supported by this run.
