# Full Fast-Track Remediation Register — PUI89-PSP-C01/C02/C03

**Updated:** 2027-01-01  
**Branch:** `docs/full-research-article-standard-20261231`  
**Scope:** Software research, synthetic simulation, experiments, reproducibility and manuscripts. This register is a control document, not evidence that an open scientific gate has passed.

## User-confirmed portfolio priority

- **Primary promotion-preparation papers:** PUI89-PSP-C01 and PUI89-PSP-C02.
- **Backup paper:** PUI89-PSP-C03. Retain and develop it as a genuine fallback; do not silently retire it.
- **Journal objective:** all three papers remain intended for journal publication.
- **Administrative status:** these papers have not been registered as Department of Agriculture research projects and have no Department approval/recognition letter. Treat them as independently initiated research; do not backdate or imply endorsement.
- **Permanent IDs and exact titles:** unchanged unless the author explicitly approves a change.

## Confirmed scope boundary — software work at ICT

These three papers are software/AI research conducted through synthetic data, algorithms, simulation, statistical evaluation and reproducibility. They do **not** require the author to perform mechanical engineering, product CAD, actuator selection, factory procurement, physical robot integration, or hardware certification.

- C01: image-based software detection/classification, synthetic visual appearance, OOD and shortcut analysis.
- C02: software 3D localization, coordinate-frame correctness, depth/RGB-D proposals, measurement error and uncertainty calibration under declared virtual-sensor assumptions.
- C03: software planning, occupancy prediction, simulated collision screening, fail-closed supervision and recovery logic using explicitly declared generic simulation fixtures.

Physical sensors, real robot geometry, factory/COO checks, product reachability and physical safety certification are outside these manuscripts' acceptance criteria. Any physical-world claim must remain explicitly out of scope until separately validated. Synthetic sensor parameters and simulated geometry must be documented as assumptions; they do not need to be converted into procurement or mechanical-design tasks.

## Evidence boundary

- Full Scientific Fast Track run **53021234666** passed **8/8 jobs** on its exact earlier head. It included regression suites, C01/C02/C03 campaigns and fresh-runner replay, but its seed counts were C01=2, C02=3, C03=2. It is software verification evidence, not final five-seed scientific acceptance.
- The confirmatory workflow was expanded to **five independent seeds per paper**. Current seed matrix: C01 20270116–20270120; C02 20270113–20270115 plus 20270121–20270122; C03 20270123–20270127.
- The current five-seed Full Fast Track is pending/running on the canonical branch. Do not report it as passed until every job and fresh-runner replay completes successfully on the exact same head.
- C02 protocol v1.4 now uses training-only bias estimation, validation-family maximum nonconformity scores and family-level split conformal thresholds. Families with any missed target count as uncovered; target-level coverage includes all ground-truth targets. Tests explicitly cover partial misses. Earlier v1.3 validation-fitted covariance results remain exploratory only.
- PR #449 remains open/draft/unmerged and the branch is not approved for integration. No merge, rebase or history rewrite is authorized.

A green CI run establishes only that the executed software checks passed on that exact commit. It does not establish scientific adequacy, independent reproduction, journal readiness, promotion eligibility or physical performance.

## Mandatory remediation workflow

1. GPT-first: inspect exact current source, protocol, tests, raw outputs, figure lineage and manuscript claims before changing anything.
2. State the failure mode and a falsifiable acceptance criterion before implementation.
3. Add regression tests that fail on the old defect and pass only when the correction works.
4. Run deterministic/unit/schema tests on the cheapest available CPU path.
5. Run bounded pilots; inspect raw outputs, denominators and family splits before scaling.
6. Freeze confirmatory seeds, family splits, configurations and thresholds before opening test results.
7. Run the complete five-seed campaign; retain every seed, failure, raw output, configuration, environment and hash.
8. Regenerate affected tables/figures from machine-readable outputs and verify checksums.
9. Update Thai and English manuscripts together; every numerical claim must map to retained output and exact code/config revision.
10. Run GitHub Actions for execution/replay that cannot be verified reliably in the GPT-side/local path. Inspect logs, fix root causes and run a new full workflow after substantive fixes.
11. Re-run claim-to-evidence, provenance, reference, author, journal and promotion-eligibility checks. Do not mark PASS from documentation edits or green CI alone.

## C01 — Family-Disjoint Synthetic Benchmarking of Coconut Appearance-State Recognition with Open-Set Abstention

**Current finding:** the non-oracle RGB-D detector performs well in the latest two-seed development campaign, but the classifier remains sensitive to hue/morphology interventions and unknown false acceptance is high. Robust appearance classification is **NOT PASS**.

**Implementation update:** a 2×2 hue-by-shape factorial summary now reports every feature ablation, abstention-aware macro-F1, known coverage, accepted-known accuracy, unknown rejection/false acceptance and paired scene-family bootstrap intervals. Five-seed confirmation is pending.

| Open item | Required software remediation | Acceptance evidence | Status |
|---|---|---|---|
| Label–palette shortcut | Keep hue correlated/independent factorial controls and report every ablation; do not change synthetic labels/ranges merely to force a higher score | Five-seed paired results, per-condition metrics and exact generator hashes | NOT PASS |
| Classifier robustness | Improve or clearly bound feature/model performance under hue-independent and morphology-independent interventions | Locked test macro-F1, known coverage, unknown false-acceptance, calibration and family-cluster intervals | NOT PASS |
| OOD/unknown | Retain validation-only threshold selection and report unknown rejection under each intervention | Five-seed locked test, confusion matrices and coverage-risk results | NOT PASS |
| Oracle ROI boundary | Keep mask-based appearance classification explicitly as an oracle-ROI upper bound; evaluate the separate non-oracle detector without labels/masks at inference | Source-level no-leakage tests and non-oracle detection metrics | PARTIAL — detector path implemented; classifier remains oracle-ROI |
| Scene diversity | Extend and document multiple fruits, orchard clutter, occlusion, illumination and family-disjoint scene generation | Five-seed retained renders, scene metadata and split audit | PARTIAL |

**Prohibited claims:** botanical maturity, harvest readiness, fruit quality, yield, real-image accuracy or field generalization.

## C02 — Family-Disjoint Stress Evaluation of Depth-Only Coconut-Bunch Localization and Pinhole Uncertainty in Synthetic Orchard Scenes

**Current finding:** depth-only proposals have low precision and substantial false proposals. The RGB-D comparator is stronger. Earlier v1.3 bias/covariance results are exploratory; v1.4 family split-conformal calibration is implemented and awaits the five-seed confirmatory run.

| Open item | Required software remediation | Acceptance evidence | Status |
|---|---|---|---|
| Proposal selectivity | Compare depth-only connected components with the non-oracle RGB-D comparator; report candidate burden, false proposals, misses and abstentions | Five-seed P/R/F1, exact TP/FP/FN, family-cluster intervals and per-scene audit | NOT PASS |
| Coordinate/measurement contract | Verify camera optical frame, units, axes, transforms, timestamps and one-to-one scoring | Transform/property tests, synthetic analytic fixtures and source-to-output lineage | PARTIAL |
| Bias estimation | Estimate componentwise 3D bias from training families only; never fit it on validation or test | Tests proving fit split is train-only; reported fit-family/matched-target counts | IMPLEMENTED — confirmatory run pending |
| Joint uncertainty | Use validation-family maximum nonconformity scores and finite-sample split-conformal thresholds at 90%/95%; any family with a missed target is uncovered; target denominator includes all ground-truth targets | Five-seed finite-threshold availability, calibration/test family counts, rank, threshold, family/target coverage and no-leakage tests | IMPLEMENTED — confirmatory run pending |
| Stress robustness | Evaluate range, occlusion, target separation, noise/dropout and family-level failures under frozen seeds | Five-seed raw outputs, coverage and failure accounting | NOT PASS |
| Sensor assumptions | Keep noise, dropout, intrinsics and pinhole assumptions explicit as simulator parameters; do not require physical sensor procurement or COO evidence for this software paper | Source-cited/declared simulator parameter table and limitations | PARTIAL |

**Prohibited claims:** physical sensor calibration, field localization, grasp feasibility, robot reachability or harvesting success.

## C03 — Scenario-Based Fail-Closed Dynamic-Hazard Verification and Recovery Planning for Robotic Coconut Harvesting in Synthetic Orchard Environments

**Current finding:** an initial unreflected constant-velocity predictor failed to improve on static A*. A reflection-aware predictor achieved 0/400 collisions against 126/400 static collisions in a separate, narrowly specified bounded-reflection simulator. This is a conditional software result, not a general orchard-motion or physical-safety result.

**Implementation update:** the confirmatory C03 workflow now includes out-of-family direction-reversal, stop-go and acceleration stress regimes. Their results are pending; motion-model validity remains **NOT PASS** until those results are reviewed.

| Open item | Required software remediation | Acceptance evidence | Status |
|---|---|---|---|
| Non-oracle prediction | Retain both failed unreflected and improved reflection-aware variants; compare with static and oracle baselines under identical scenario information | Five-seed paired scenario results, forecast error and confidence intervals | PARTIAL — five-seed confirmatory run pending |
| Motion-model validity | State the known boundary-reflection assumption and add alternative motion/noise/occlusion regimes so the predictor is not validated only on its own assumed model | Five-seed robustness matrix and failure cases under mismatched motion | NOT PASS |
| Collision screening | Verify interval-bounded software checks against dense numerical references and adversarial boundary cases; simulated planar geometry is a software fixture, not product CAD | Five-seed zero-false-certified-clear evidence within declared model, source tests and trajectory traces | PARTIAL |
| Dynamic constraints | Model latency, stopping and fault timing as explicit synthetic software parameters; no product actuator/sensor datasheet is required | Parameterized simulation, sensitivity analysis and bounded worst-case software tests | PARTIAL |
| Recovery validity | Count recovery only when independently verified feasible and completed without constraint violation; preserve STOP_HOLD outcomes | Per-scenario event logs and independent software verifier | PARTIAL |
| Scope/claims | Do not claim physical safety, product collision freedom, certification or standards conformity | Explicit simulation-only scope and limitations in both manuscripts | IMPLEMENTED IN MANUSCRIPT — final audit pending |

## Cross-cutting gates

| Gate | Required evidence | Status |
|---|---|---|
| Five-seed scientific campaigns | All declared seeds complete on exact source/configuration; failed jobs corrected and rerun | RUNNING/PENDING |
| Independent third-party reproduction | Independent operator/environment reproduces from clean checkout and retained raw data | NOT PASS |
| Dataset/asset provenance and rights | Synthetic generator provenance, source assets, licences and reuse rights documented | PARTIAL |
| Dependency SBOM/licence | Direct/transitive dependency inventory, licences and source hashes; apply ZCOR-6 where origin/control is relevant to PUI89 dependencies | HOLD |
| Reference verification | DOI/title/author/venue metadata, retraction/correction check, citation-to-claim coverage and reuse permissions | PARTIAL |
| Author declarations | Actual author names/order, affiliations, contributions, funding, conflicts, ethics and AI-use disclosures confirmed by authors | HOLD |
| Journal selection | Official scope, indexing/category/year, article type, peer-review model and mandatory charges checked | NOT STARTED |
| Promotion eligibility | Written clarification from Department personnel office on independently initiated work, duty relevance, authorship, publication and evidence requirements | HOLD |
| Full-paper quality | Complete Thai/English methods, results, discussion, limitations, reproducibility supplement, references, figures and declarations | WORKING DRAFT — NOT SUBMISSION READY |

## Completion decision rules

- A green CI run cannot close a scientific, rights, independent-reproduction, author, journal or promotion-eligibility gate.
- Negative results are retained and discussed; they are not rewritten as success.
- A failed experiment triggers root-cause analysis, code/test correction and a new preregistered confirmatory run.
- If a claim, reference, dataset right or author fact cannot be verified, status remains HOLD; do not invent or silently substitute.
- Physical hardware, mechanical CAD, factory selection, sensor procurement and independent safety-engineer sign-off are **not** prerequisites for these software-only papers.
- No paper is declared complete until all claims are traceable to immutable evidence and all relevant software/scientific/publication gates are checked.
- C01/C02 remain the promotion-preparation priorities; C03 remains the protected backup.
