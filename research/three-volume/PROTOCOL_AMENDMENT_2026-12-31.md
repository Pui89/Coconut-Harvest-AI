# Three-Volume Experiment Protocol Amendment 2026-12-31

**Protocol version:** 1.1  
**Applies to:** `PUI89-PSP-C01`, `PUI89-PSP-C02`, `PUI89-PSP-C03`  
**Branch:** `research/three-volume-parallel-plan-20261228`  
**Purpose:** Correct identified evaluation-contract defects before a fresh synthetic CI campaign. This amendment does not convert previous pilot results into confirmatory evidence.

## Changes frozen before the next run

1. **C01 — validation-only OOD threshold.** Select the nearest-neighbour distance threshold using both known and unknown validation examples. Primary calibration objective is balanced accuracy: mean of known acceptance rate and unknown rejection rate. Ties prefer higher known acceptance, then the smaller threshold. The held-out test partition is not used for threshold selection.
2. **C02 — one-to-one matching.** Replace candidate-order greedy matching with exact maximum-cardinality one-to-one assignment, then minimum total 3D distance, within the fixed 0.35 m match tolerance. The exact bitmask implementation supports at most 16 ground-truth targets; current synthetic scenes contain at most three.
3. **C02 — coordinate-frame integrity.** A single aggregate localization report must contain one declared coordinate frame. Mixed frames are rejected; transform all coordinates into a common frame before evaluation.
4. **C03 — safety metric separation.** Report false-safe decisions separately from unsafe outcomes (collision or exclusion-zone violation). `safe_stop` is outcome metadata, not a false-safe decision by itself: reject the contradictory combination `decision=STOP_HOLD` with `safe_stop=false`, while a separately verified path after a dynamic hazard is not mislabeled unsafe merely because no stop occurred. Report collisions/exclusion violations separately and reject impossible fault/recovery flag combinations.
5. **Fresh held-out families.** The next CI campaign uses master seed `20261231` (dynamic retreat seed `902`) rather than the previously inspected seeds. This creates new deterministic synthetic families/scenarios; it remains synthetic-only evidence.

## Validation and interpretation rules

- Run all regression suites and the integrated V1/V2/V3 campaigns in GitHub Actions.
- Compare new outputs to prior pilot results descriptively; do not pool them as if the evaluator and matching protocol were unchanged.
- Report all denominators, abstentions, failed matches, unsafe outcomes and validation-calibration data.
- A successful test run validates software invariants only. It does not establish biological validity, real-orchard generalization, product-specific reachability, continuous collision freedom, physical safety, or journal readiness.
- If the new test metrics remain below useful levels, retain the negative result and revise the scientific hypothesis/design; do not tune against the held-out test partition.

**Status before execution:** proposed/frozen amendment; no new campaign result is claimed in this file.



## Protocol version 1.2 — C01 label-independent palette counterfactual

**Status:** frozen for the next CI campaign. Any palette-mode run that began before this amendment was committed is exploratory and must not be described as pre-registered under v1.2.

1. **Paired intervention:** run C01 twice with the same 300 family IDs, master seed `20261231`, renderer, nuisance parameters, family split, feature modes and validation-only threshold selection. The control uses `palette_mode=class_correlated`; the intervention uses `palette_mode=label_independent`, in which hue centres are drawn independently of the appearance label for all classes, including unknown.
2. **Interpretation:** this intervention isolates dependence on the class-correlated hue prior under the declared renderer. It does not remove all possible simulator shortcuts, establish morphology/texture realism, or validate real-orchard recognition.
3. **Reporting:** report every feature ablation, known coverage, accepted-known accuracy, macro-F1 with abstention penalty, unknown rejection/false acceptance, validation calibration, and family-cluster confidence intervals for both modes. Report the paired difference descriptively; do not select a new model or threshold from held-out test results.
4. **Decision rule:** if performance collapses under label-independent hue, retain this as evidence of palette dependence and redesign the renderer/representation. Do not tune against the held-out test partition. The primary paper must disclose the result even if unfavourable.

The CLI must pass `--palette-mode` through to the benchmark runner, the test suite must verify both valid modes and deterministic replay, and the Research CI must archive the paired output files. The intervention remains synthetic-only and diagnostic, not confirmatory field evidence.


## Protocol version 1.3 — multi-seed depth sensitivity and non-oracle safety screening

**Configuration freeze:** the matrix below was encoded in workflow commit `9e5ecd3dee54a207aa60801e15a29aa75fd58edc` before the corresponding push-triggered CI campaign. This amendment records that frozen configuration; it does not claim external registration or retroactively relabel prior pilots as confirmatory.

### C02 — multi-seed depth noise/dropout matrix

1. Use 180 generated families per seed.
2. Nominal: depth sigma 0.005 m / dropout 0.05.
3. Intermediate: depth sigma 0.010 m / dropout 0.15.
4. Stress: depth sigma 0.020 m / dropout 0.25.
5. Seeds 20261231, 20261232 and 20261233 are included for nominal and stress; seeds 20261232 and 20261233 are included for intermediate.
6. Preserve family-disjoint train/validation/test splits. Do not tune the localizer or 0.35 m matching tolerance against held-out test outcomes.
7. Pool held-out families by the composite cluster key (seed, scene_family_id) and use 10,000 family-cluster bootstrap replicates for the pooled metrics. Report precision, recall, F1, matched-centre error and raw/corrected marginal axis coverage separately.

### C03 — non-oracle occupancy prediction

1. Evaluate 200 scenarios per seed for seeds 20261231 and 20261232.
2. Predictor inputs are restricted to obstacle positions observed at t=0 and t=1. Future occupancy must not be supplied to the prediction function.
3. Forecast by constant vertical velocity and apply a fixed one-cell occupancy inflation. This is a baseline predictor, not a calibrated uncertainty model.
4. Planning begins at t=1. The actual future schedule is withheld from the predictor and used only for scoring.
5. Compare static A*, predicted time-expanded A*, and oracle time-expanded A*. Report the oracle result only as an upper-bound comparator.

### C03 — adaptive interval-bounded swept-volume screening

1. Evaluate 240 joint/hazard intervals per seed for seeds 20261231 and 20261232.
2. Use the declared planar two-link fixture (link lengths 0.60/0.40 m; radii 0.025/0.020 m), spherical hazard radius 0.10 m, linear joint/hazard interpolation and maximum subdivision depth 18.
3. Return COLLISION for a midpoint intersection, CERTIFIED_CLEAR only when midpoint clearance exceeds the combined arm/hazard displacement bound, and UNCERTAIN_STOP when the interval cannot be certified within the depth budget.
4. Compare with a separately implemented 1,000-step dense numerical reference. Report false-certified-clear outcomes; do not describe this finite comparison as physical validation or a general 3D proof.

### Interpretation lock

- A predictor that performs no better than static A* is a negative result and must remain visible.
- Zero false-certified-clear outcomes in a finite planar campaign are limited to the declared model and numerical reference.
- The two campaigns are software experiments; they do not establish product-level safety, actuator safety, field reliability or standards conformity.


## Protocol version 1.4 — C02 family-level split-conformal 3D uncertainty

**Status:** frozen before the next full CI campaign on the updated evaluator. This is an internal protocol amendment prompted by the exploratory v1.3 finding that splitting the small validation set again left too few calibration families for a finite 95% family-level threshold. It is not an external preregistration and does not retroactively change earlier results.

1. **Disjoint roles:** use training scene families only to estimate componentwise localization bias; use validation scene families only to calibrate the family-level nonconformity threshold; use held-out test scene families once for evaluation.
2. **Nonconformity score:** for each matched target, compute the squared Mahalanobis residual using the declared per-candidate first-order pinhole covariance after subtracting the training-estimated bias. The calibration score for each scene family is the maximum target score within that family.
3. **Finite-sample threshold:** for nominal coverage 1-alpha, use the split-conformal order statistic at rank ceil((n_cal+1)*(1-alpha)). If the rank exceeds the number of validation families, report finite_threshold_available=false and no coverage estimate; do not substitute a chi-square threshold or claim calibrated coverage.
4. **Reporting:** report fit/calibration/test family counts, matched-target counts, family maximum calibration scores, finite-sample rank, threshold, family-level test coverage and target-level test coverage. Report both 90% and 95% nominal levels.
5. **No leakage:** family IDs must be disjoint across train, validation and test. Reject any overlap. No test residual may be used to fit bias, covariance or threshold.
6. **Interpretation:** finite-sample split-conformal validity depends on exchangeability of held-out scene families and the declared score construction. It does not validate the physical sensor model, camera calibration, real orchard transfer or product reachability.

The next campaign is the first run under this v1.4 amendment. Results from v1.3 remain exploratory and must be retained separately.


### Protocol v1.4 clarification — unmatched families and target denominators

A scene family with zero matched localization targets must not be silently omitted from conformal calibration or test coverage. Such a family has no finite target score and is assigned a nonconformity score of +infinity for the family-level maximum. If the finite-sample order statistic selects +infinity, report finite_threshold_available=false and no coverage estimate. Test families with no matches count as uncovered. Target-level test coverage uses the total number of simulator ground-truth targets across all held-out test families as its denominator; missed targets therefore count as uncovered. Report the number of fit, calibration and test families with zero matches and the total/matched target counts for each split.
