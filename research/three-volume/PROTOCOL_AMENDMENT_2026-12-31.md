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
