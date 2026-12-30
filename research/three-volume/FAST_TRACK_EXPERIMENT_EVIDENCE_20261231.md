# Fast-Track Experimental Evidence — 2026-12-31

**Canonical topics:** PUI89-PSP-C01 / C02 / C03  
**Branch:** `docs/full-research-article-standard-20261231`  
**Latest source commit at audit:** `1552bafa06ab6e6aeabb57a4f13d5594d025285a`  
**Decision:** Software/synthetic evidence improved; all three journal submissions remain **NO-GO**.

## Execution and artifact provenance

| Run | Commit | Scope | Result |
|---|---|---|---|
| [52823458393](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52823458393) | `730af211dce3db7dbefe2f68476de332f5cb136f` | C01 primary paired palette, C02 primary nominal/stress, C03 planner/retreat/fault, integrated research CI | SUCCESS |
| [52825227533](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52825227533) | `1b0cf8a40530e59df0b3d2e7c6cb221ef0dc1de9` | C01/C02 multi-seed matrices; C03 non-oracle and interval campaigns | Matrix jobs SUCCESS; fresh-runner replay failed only because its final cleanliness check counted generated report files as source changes |
| [52828322332](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52828322332) | `1552bafa06ab6e6aeabb57a4f13d5594d025285a` | Corrected structure audit, full regression/integrated tests, C01-C03 matrices and fresh-runner replay | IN PROGRESS at time of this report; do not claim final PASS until completed |

The earlier matrix artifacts are retained in Actions. The main integrated artifact from run 52823458393 is artifact [18270487707](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52823458393/artifacts/18270487707), SHA-256 `1e8fca371d99803b336a80a29edb3602d5cb94be942b8e553f08dcaf462a9d8d`. C01/C02/C03 matrix artifacts are listed in the repository CI run and artifact records; the raw JSON hashes are recorded in the figure-lineage register.

## C01 — paired palette shortcut intervention

The primary seed 20261231 used 300 families / 1,500 scenes and 43 held-out families. Two additional paired seeds used 180 families each (29 and 26 held-out families). The same family IDs, labels, split, geometry and nuisance protocol were retained within each pair; only the palette mode changed.

| Seed | Test families | Class-correlated histogram macro-F1 | Label-independent macro-F1 | Paired difference | Paired family-cluster 95% interval |
|---|---:|---:|---:|---:|---:|
| 20261231 | 43 | 0.5073 | 0.1402 | 0.3671 | 0.2697–0.4664 |
| 20261232 | 29 | 0.6190 | 0.2091 | 0.4099 | 0.2850–0.5228 |
| 20261233 | 26 | 0.6625 | 0.2467 | 0.4158 | 0.3028–0.5258 |

Each paired interval used 10,000 scene-family bootstrap resamples (seed 20261236). All three intervals excluded zero. Median macro-F1 was 0.6190 with class-correlated hue and 0.2091 with label-independent hue. Unknown rejection was less stable and should not be used as the sole conclusion. In the primary seed, RGB moments had macro-F1 0.5755, histogram 0.5073 and combined features 0.5454.

**Interpretation:** the renderer's class-correlated hue prior is a substantial shortcut. This is a negative result for robust appearance recognition and should remain visible in the paper. It is not a botanical-maturity or real-orchard result.

## C02 — pooled depth-noise and dropout sensitivity

The primary seed 20261231 supplied nominal and stress conditions; seeds 20261232 and 20261233 supplied nominal, intermediate and stress conditions. Pooled estimates were recomputed from held-out scenario logs using 10,000 bootstrap resamples of the `(seed, scene_family_id)` cluster.

| Condition | Seeds | Held-out families | Precision (95% CI) | Recall (95% CI) | F1 (95% CI) | Mean centre error (95% CI) | p95 centre error | Raw z-axis 95% coverage |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Nominal 5 mm / 5% | 3 | 99 | 0.2602 (0.2428–0.2782) | 0.8513 (0.8066–0.8977) | 0.3986 (0.3755–0.4218) | 0.1515 m (0.1468–0.1563) | 0.2231 m | 0.0060 |
| Intermediate 10 mm / 15% | 2 | 70 | 0.1947 (0.1770–0.2131) | 0.8489 (0.7868–0.9077) | 0.3168 (0.2911–0.3428) | 0.1506 m (0.1434–0.1586) | 0.2492 m | 0.0000 |
| Stress 20 mm / 25% | 3 | 99 | 0.1574 (0.1450–0.1700) | 0.8872 (0.8469–0.9271) | 0.2674 (0.2488–0.2857) | 0.1533 m (0.1476–0.1594) | 0.2405 m | 0.0173 |

Pooled false proposals were 472 nominal, 488 intermediate and 926 stress. Validation-only axis-wise correction raised z-axis marginal coverage to 0.9277, 0.9492 and 0.9827, respectively, but did not establish joint 3D calibration. Product-specific reachability remains UNKNOWN.

## C03 — non-oracle prediction and interval screening

**Oracle planner baseline:** static A* collided in 74/200 scenarios (37.0%; 50 families); time-expanded A* had 0/200 collisions only when supplied the exact future occupancy schedule. This is an upper-bound comparator, not deployable prediction.

**Non-oracle prediction:** two seeds, 400 scenarios total. The constant-velocity predictor saw only obstacle positions at t=0 and t=1, used one-cell inflation and was scored against hidden actual future occupancy. Predicted planner collisions were 148/400 (37.0%), exactly equal to static A* at 148/400; oracle planner collisions were 0/400. Mean forecast error was 2.147 cells and maximum 3.906 cells. The predictor did not improve the static baseline.

**Interval-bounded collision screening:** two seeds, 480 planar two-link / spherical-hazard intervals. The checker reported 298 COLLISION, 182 CERTIFIED_CLEAR and 0 UNCERTAIN_STOP. There were zero false-certified-clear outcomes against an independently coded 1,000-step dense numerical reference. This is bounded to linear interpolation and the declared planar geometry; it is not physical validation or a general 3D proof.

**Generic retreat:** 500 scenarios; 173 sampled-reference collision scenarios, 252 accepted retreats, 248 STOP_HOLD, 75 conservative stops and zero false-safe against the sampled reference. The reference is finite temporal sampling, not continuous proof.

**Compound faults:** 500 scenarios / 1,400 injected fault events; 500/500 STOP_HOLD, zero false-safe and no actuator commands.

## What these results do and do not close

- **Closed at software/synthetic level when run 52828322332 completes:** multi-seed C01 paired palette intervention; C02 three-level depth sensitivity and pooled family bootstrap; C03 non-oracle occupancy baseline; interval-bounded planar screening; manuscript structure and regression suite; fresh-runner clean-checkout replay.
- **Not closed:** independent third-party reproduction; real sensor/field/biological validation; product-specific robot reachability; product-specific 3D collision proof; calibrated future-occupancy predictor; raw-output-to-figure lineage and checksums until generated from the retained raw evidence; complete dependency/data licence/ownership/COO audit; final DOI/reference sign-off; author declarations; journal selection and journal-specific formatting.
- A clean checkout on a separate GitHub-hosted runner is a reproducibility replay, not independent third-party reproduction.
- No results here establish botanical maturity, harvest readiness, yield, field accuracy, physical safety, risk reduction, certification, Q1 readiness or acceptance.

**Release decision: NO-GO for journal submission for C01, C02 and C03.**
