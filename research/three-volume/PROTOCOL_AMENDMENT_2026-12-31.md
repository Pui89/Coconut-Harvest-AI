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
