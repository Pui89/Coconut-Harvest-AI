# Reproducibility CI and Statistical Audit — 2026-12-31

**Repository:** `Pui89/Coconut-Harvest-AI`  
**Branch:** `docs/full-research-article-standard-20261231`  
**CI commit:** `1965980cc681722a88abc0e4480170b8df749a19`  
**Decision:** Software/synthetic campaign verification PASS; international journal submission remains NO-GO.

## 1. GitHub Actions execution

- Workflow: [Coconut Research CI](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52816427360)
- Status: **SUCCESS**
- Runner: Ubuntu 26.04.1, image `ubuntu-26.04` version `20261214.36.1`
- Python: CPython 3.11.18
- Unit/regression tests: 24 tool tests + 110 tests in `research/three-volume/tests` = **134 passed**.
- Additional push workflows on the same commit: PUI89 Automated Verification, PUI89 Three-Layer Security Baseline and PUI89 Pitfall Detector Checks all completed SUCCESS.
- The local container could not resolve `github.com`; execution was therefore performed by GitHub Actions rather than claiming a local run.

The research workflow completed every step:
1. Three-volume regression suites.
2. 5,000-record / 1,000-family shared synthetic metadata generation and split/hash audit — PASS; 3,940 train, 550 validation, 510 test.
3. Procedural render and manifest audit — PASS for 800 scenes.
4. C01 appearance smoke benchmark.
5. C02 camera/kinematics smoke fixture.
6. C03 fault campaign and metrics.
7. Integrated C01/C02/C03 synthetic campaigns.
8. Evidence artifact upload — SUCCESS.

## 2. Evidence artifact

- Artifact: [coconut-research-ci-evidence, ID 18266864739](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52816427360/artifacts/18266864739)
- Size: 2,272,670 bytes
- SHA-256: `8a7d38f6993cde18a5375971b6bbdfdf0ffbc83b68b42eb214845574d8b62d61`
- Includes integrated JSON summaries, raw scenario logs, 800 rendered scene assets, render manifest, source SHA-256 manifest and exact checkout commit.
- Artifact checkout commit: `1965980cc681722a88abc0e4480170b8df749a19`.

## 3. Integrated benchmark results

### C01 — Synthetic appearance classification

- 300 scene families / 1,500 scenes; split 1,060 / 215 / 225; 45 held-out test families.
- RGB histogram: macro-F1 0.6061; known coverage 0.8889; accepted-known accuracy 0.6438; unknown rejection 0.5556; unknown false acceptance 0.4444.
- 500-resample family-cluster 95% interval for histogram macro-F1: 0.5539–0.6468.
- RGB moments macro-F1 0.5685; combined features 0.5621.
- Histogram macro-F1: 0.7476 in low illumination vs 0.4966 in high illumination.
- GPT-side post-hoc check reproduced the 0.70 validation-threshold operating point: unknown rejection 0.6444, known coverage 0.8056, macro-F1 0.5794 and accepted-known accuracy 0.6483.

**Interpretation:** Within-renderer exploratory result only. The oracle instance-mask ROI remains an upper bound, and the 0.444 unknown false-acceptance rate is a material weakness. No botanical maturity, harvest readiness or field generalization is established.

### C02 — Depth-only localization and uncertainty

| Metric | Nominal: 5 mm / 5% dropout | Stress: 20 mm / 25% dropout |
|---|---:|---:|
| Precision | 0.2798 | 0.1596 |
| Recall | 0.9000 | 0.8833 |
| F1 | 0.4269 | 0.2704 |
| False proposals | 139 | 279 |
| Mean matched-centre error | 0.1484 m | 0.1593 m |
| p95 matched-centre error | 0.1936 m | 0.2360 m |
| Raw marginal 95% coverage, z axis | 0/54 | 0/53 |
| Validation-calibrated marginal z coverage | 54/54 | 48/53 |

- 180 generated families per condition; 29 held-out test families per condition.
- Product reachability computation was explicitly disabled; reachability remains UNKNOWN.
- GPT-side independent 10,000-resample family bootstrap (seed 20261236) gave nominal precision 0.238–0.322, recall 0.814–0.980, F1 0.372–0.481 and mean error 0.141–0.156 m; stress precision 0.138–0.181, recall 0.797–0.964, F1 0.238–0.302 and mean error 0.150–0.169 m.

**Interpretation:** The localizer has low precision and many false proposals. The raw depth-axis uncertainty model is severely miscalibrated. Marginal post-calibration coverage is not joint 3D calibration and is not reachability evidence.

### C03 — Dynamic hazards, retreat and fail-closed supervision

- Planner: 200 scenarios / 50 families. Static A* had 77/200 dynamic collisions (0.385; Wilson 95% interval 0.320–0.454; family-bootstrap interval 0.35–0.42). Both time-expanded variants had 0/200 recorded collisions, conditional on exact future occupancy being supplied.
- GPT-side exact paired McNemar audit: 77 discordant pairs in favour of time-expanded A* and zero in the reverse direction; two-sided exact `p = 1.323 × 10^-23`.
- Retreat: 500 generic two-link DH scenarios; 248 accepted, 252 STOP_HOLD, 166 sampled-reference collision scenarios, 86 conservative stops, zero false-safe outcomes against the sampled reference, 22,723 checked hazard pairs.
- Compound faults: 500 scenarios / 1,426 injected fault events; 500/500 STOP_HOLD; zero false-safe scenarios; no actuator commands.
- GPT-side exact one-sided 95% upper bound for zero events in 500 trials: 0.005974.

**Interpretation:** Synthetic software verification only. Future occupancy is oracle information; the arm is generic; the temporal reference is sampled. These finite scenarios do not prove continuous-time safety, physical risk reduction, certification or field reliability.

## 4. GPT-side artifact checks

The downloaded ZIP was opened and inspected, not merely trusted from the green workflow badge. Checks included:
- JSON parsing of all integrated summaries.
- Confirmation that the artifact commit equals the workflow checkout commit.
- Confirmation that the source SHA-256 manifest is present.
- Recalculation of C01 threshold sensitivity from retained predictions.
- Independent 10,000-resample C02 family-cluster bootstrap from held-out scenario records.
- Exact paired McNemar calculation for C03 planner outcomes.
- Exact one-sided binomial upper bound for zero false-safe outcomes in 500 synthetic trials.
- SVG files in the repository were separately checked for existence and descriptive metadata; this CI artifact does not prove raw-output-to-SVG lineage.

## 5. Evidence boundaries and remaining gates

| Gate | Status after this run |
|---|---|
| Python unit/regression suites | PASS — 134 tests |
| Shared data split/hash audit | PASS |
| Render manifest audit | PASS — 800 scenes |
| Integrated synthetic benchmark execution | PASS — C01/C02/C03 |
| Evidence artifact and source hashes | PASS — artifact retained |
| Independent reproduction by a separate party/environment | NOT VERIFIED |
| Physical robot, sensor and orchard validation | NOT PERFORMED |
| C01 unknown false-acceptance weakness | OPEN |
| C02 proposal precision and depth uncertainty | OPEN |
| C02 product-specific reachability | UNKNOWN / NOT COMPUTED |
| C03 uncertain occupancy and continuous-time safety | OPEN |
| Figure raw-output lineage and checksums | NOT VERIFIED |
| Complete bibliographic/licence/COO audit | OPEN |
| Author declarations and journal-specific package | PENDING |

A successful CI run verifies that the declared software and synthetic campaigns execute on the recorded runner. It does not establish independent scientific reproducibility, real-world validity, physical safety or journal acceptance.

## 6. Release decision

**Software verification: PASS.**  
**Synthetic pilot execution: PASS.**  
**Scientific readiness for international journal submission: NO-GO.**

Continue with C01 shortcut/OOD improvements, C02 proposal selectivity and uncertainty calibration, and C03 non-oracle occupancy and stronger safety verification before submission.