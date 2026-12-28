# Master Completeness & Evidence Audit — Three Research Volumes

**Rule:** every row must have an explicit status, evidence location, reviewer/check date and blocking issue. Never infer completion from a planned document, source code existing, or a generated dataset merely being present.

Status vocabulary: `NOT_STARTED`, `PLANNED`, `IN_PROGRESS`, `GENERATED_NOT_CHECKED`, `EXECUTED_NOT_REPRODUCED`, `VERIFIED`, `BLOCKED`, `NOT_APPLICABLE_WITH_REASON`, `IMPLEMENTED_NOT_TESTED`, `IMPLEMENTED_TESTED_NOT_REPRODUCED`, `REPRODUCED`.

| ID | Required item | Applies to | Completion evidence | Initial status |
|---|---|---|---|---|
| GOV-01 | Approved English title, scope, research question and contribution | All | Signed/versioned scope record | PLANNED |
| GOV-02 | Novelty map against current peer-reviewed literature | All | Search log, inclusion/exclusion criteria, comparison matrix | NOT_STARTED |
| GOV-03 | No overlap / salami-slicing audit across three manuscripts | All | Claim-to-volume matrix and independent editorial review | NOT_STARTED |
| GOV-04 | Author/contributor roles, affiliations, ORCID and AI-use disclosure policy | All | Authorship confirmation; no invented affiliation/credentials | NOT_STARTED |
| GOV-05 | Ethics, safety, conflicts, funding and data availability statements | All | Journal-specific completed declarations | NOT_STARTED |
| GOV-06 | No fabricated claims, citations, experiments or publication status | All | Claim-to-evidence audit | PLANNED |
| DATA-01 | Dataset specification, schema and version | All | Versioned schema and example records | PLANNED |
| DATA-02 | Procedural scene generator and fixed random-seed policy | All | Source, deterministic rerun and test logs | PLANNED |
| DATA-03 | Asset/software/texture/font/model provenance and licence audit | All | Per-asset register, URLs, licence text, SHA-256 | NOT_STARTED |
| DATA-04 | ZCOR-6 origin/control audit for every dependency and input | All | Supplier/maintainer/origin evidence; exclusion log | PLANNED |
| DATA-05 | Automated deterministic labels from simulator state only | All | Label code, derivation spec, consistency tests | PLANNED |
| DATA-06 | Explicit UNKNOWN / invalid / ambiguous handling | All | Unit and adversarial tests | PLANNED |
| DATA-07 | Source-group, scene-family and tree-instance IDs | All | Manifest and split audit | PLANNED |
| DATA-08 | Train/validation/test split frozen before model selection | All | Immutable manifests and hashes | NOT_STARTED |
| DATA-09 | Exact/near-duplicate and leakage checks | All | Audit report and thresholds | NOT_STARTED |
| DATA-10 | Dataset counts, class balance, distributions and exclusions | All | Machine-generated report | NOT_STARTED |
| EXP-01 | Baselines, ablations, sensitivity and robustness protocol | All | Versioned experiment plan | PLANNED |
| EXP-02 | CPU-only feasibility, runtime and memory budget | All | Benchmark logs on declared hardware | PLANNED |
| EXP-03 | Raw per-example predictions, simulator state and run configs | All | Immutable run bundle | NOT_STARTED |
| EXP-04 | Statistical analysis and uncertainty intervals | All | Script, assumptions, output and limitations | NOT_STARTED |
| EXP-05 | Failure analysis and negative/adversarial cases | All | Curated cases linked to raw logs | NOT_STARTED |
| EXP-06 | Independent clean-checkout rerun | All | Reproduction log from pinned commit | NOT_STARTED |
| EXP-07 | Synthetic-vs-real claim boundary | All | Explicit limitations and evidence classification | PLANNED |
| CODE-01 | Environment, dependency and licence lock | All | Reproducible environment manifest | NOT_STARTED |
| CODE-02 | Automated unit/integration tests | All | Passing logs and test coverage map | NOT_STARTED |
| CODE-03 | Static checks, input validation and numerical stability | All | Tool versions and reports | NOT_STARTED |
| CODE-04 | README, run commands, expected outputs and troubleshooting | All | Tested instructions | NOT_STARTED |
| PUB-01 | Related work, verified citations and reference metadata | All | DOI/URL and bibliographic audit | NOT_STARTED |
| PUB-02 | Journal scope and article-type fit | Each | Official aims/scope and editor policy | NOT_STARTED |
| PUB-03 | Current Q1/Q2/Q3 ranking and subject category | Each | Dated Scopus/SJR or JCR evidence | NOT_STARTED |
| PUB-04 | Submission/APC/page/colour/overlength/optional-OA fee audit | Each | Official publisher fee policy, dated | NOT_STARTED |
| PUB-05 | Review/publication speed evidence (not promises) | Each | Publisher-reported median/estimate with date | NOT_STARTED |
| PUB-06 | Author instructions, template, word/figure limits | Each | Journal-specific compliance report | NOT_STARTED |
| PUB-07 | Cover letter, highlights, graphical abstract if required | Each | Final journal-specific files | NOT_STARTED |
| PUB-08 | Preprint, copyright, licence and self-archiving compatibility | Each | Policy comparison and author approval | NOT_STARTED |
| PUB-09 | Submission receipt / decision / DOI | Each | Official system record | NOT_STARTED |
| FINAL-01 | Complete manuscript with tables, figures and supplements | Each | Final version hash | NOT_STARTED |
| FINAL-02 | Complete code/data/evidence archive | Each | Archive manifest and SHA-256 | NOT_STARTED |
| FINAL-03 | Claim-to-evidence traceability matrix | Each | Every quantitative claim maps to run ID | NOT_STARTED |
| FINAL-04 | Final cross-volume consistency and completeness audit | All | Signed audit report | NOT_STARTED |

## Implementation additions (2026-12-28)


| INFRA-01 | Shared synthetic-data contract | All | Versioned contract and review | IMPLEMENTED_NOT_TESTED |
| INFRA-02 | JSON Schema for scene metadata; generator/schema required-field alignment corrected | All | Schema contract regression test; full Draft 2020-12 validation still pending | IMPLEMENTED_NOT_TESTED |
| INFRA-03 | Deterministic CPU scene metadata generator | All | Fixed-seed byte-identical output and sample manifest | IMPLEMENTED_NOT_TESTED |
| INFRA-04 | Family-level split leakage auditor with hash, numeric and deterministic split checks | All | Adversarial fixtures authored; execution log pending | IMPLEMENTED_NOT_TESTED |
| INFRA-05 | Classification metrics evaluator with abstention | Vol. 1 | Hand-calculated fixture comparison | IMPLEMENTED_NOT_TESTED |
| INFRA-06 | Fail-closed simulation safety supervisor | Vol. 3 | Missing/invalid/fault and safe-retreat tests | IMPLEMENTED_NOT_TESTED |
| INFRA-07 | Integrated experiment execution plan | All | Workstream-to-artifact acceptance review | IMPLEMENTED |
| INFRA-08 | Dependency-free toy renderer producing RGB/depth/instance-mask proxies | All | Deterministic PPM/PGM outputs and SHA-256 manifest; not calibrated RGB-D or physical simulation | IMPLEMENTED_NOT_TESTED |
| INFRA-09 | Robot kinematics/collision/reachability implementation | Vol. 2 | Validated robot model, solver and test suite | NOT_STARTED |
| INFRA-10 | Path planner and fault-injection simulator | Vol. 3 | Deterministic scenario logs and safety metrics | NOT_STARTED |
| INFRA-11 | End-to-end clean-checkout execution | All | Independent run log from pinned commit | NOT_STARTED |
| INFRA-12 | 3D localization and reachability metrics evaluator | Vol. 2 | Known-answer vector and false-safe fixtures | IMPLEMENTED_NOT_TESTED |
| INFRA-13 | Safety and recovery metrics evaluator | Vol. 3 | Hazard, collision, clearance and recovery fixtures | IMPLEMENTED_NOT_TESTED |
| INFRA-14 | Deep scene schema/label/range/split auditor | All | Required-field, label, numeric, family-split and SHA-256 checks; tests authored, not run | IMPLEMENTED_NOT_TESTED |
| INFRA-15 | Rendered RGB/depth/mask bundle integrity auditor | All | Local-path, SHA-256, PPM/PGM dimensions, pixel ranges, non-empty mask and depth-mask consistency checks | IMPLEMENTED_NOT_TESTED |
| TEST-01 | Regression suite for deterministic generation, schema-key alignment, tampered hashes, numeric edge cases, evaluators and safety gates | All | 24 authored unit tests across four suites (14 + 6 + 2 + 2); no execution evidence yet | IMPLEMENTED_NOT_TESTED |
| TEST-02 | Full JSON Schema Draft 2020-12 validation with valid/invalid records | All | Standards-compliant validator run and retained output | NOT_STARTED |
| TEST-03 | Procedural renderer output, manifest and byte-determinism regression tests | All | Two authored tests; execution log pending | IMPLEMENTED_NOT_TESTED |
| TEST-04 | Render bundle auditor pass and tamper-detection regression tests | All | Two authored tests; execution log pending | IMPLEMENTED_NOT_TESTED |

Statuses above distinguish implementation from test verification. `IMPLEMENTED_NOT_TESTED` is not a passing test and cannot satisfy a release gate.

## Volume-specific audit

### Volume 1 — Appearance-stage classification
- [ ] Visual class semantics are explicitly appearance-only: `young_green`, `mature_green`, `yellow`, `brown_aging`.
- [ ] These labels are not described as botanical maturity, internal quality or harvest readiness.
- [ ] Rendering parameters include lighting, camera, scale, pose, occlusion, cultivar/shape variation and background variation.
- [ ] Deterministic labels are derived from simulator metadata and declared appearance rules; label rule version is stored per sample.
- [ ] Unknown/out-of-domain scenes abstain rather than force a class.
- [ ] Baselines include simple colour/texture features and at least one appropriately justified model.
- [ ] Metrics include per-class precision/recall/F1, macro-F1, confusion matrix, calibration/abstention coverage, robustness and CPU latency.
- [ ] Test scenes/source families are unseen during training and tuning.
- [ ] No self-generated pseudo-label score is presented as independent biological ground truth.

### Volume 2 — C02 3D localization and geometric reconstruction
- [ ] Coordinate frames, units, handedness, origin and transforms are fully declared.
- [ ] Camera intrinsics/extrinsics and depth noise/dropout are documented and deterministic.
- [ ] Ground-truth target position, bounding geometry and uncertainty are machine-generated from scene geometry.
- [ ] Localization estimates are compared to exact simulator coordinates on held-out scene families.
- [ ] Metrics include 3D Euclidean error, axis-wise error, failure/abstention rate and error vs distance/occlusion.
- [ ] Robot kinematics, joint limits, collision geometry, base footprint and stabilizer assumptions are explicit.
- [ ] Reachable/unreachable/unknown derives from validated workspace and collision checks, not visual detection alone.
- [ ] Reachability metrics include precision/recall, false-safe rate, clearance margin and conservative unknown rate.
- [ ] 30 m orchard/tree-height envelope is never equated with a verified 30 m robot reach.

### Volume 3 — Safe planning and recovery
- [ ] Hazard taxonomy includes people, overhead lines, unstable base, wind/environmental limits, obstacles, sensor faults, stale state, communication loss, target uncertainty, dropped/unsupported bunch and blocked path.
- [ ] Fail-closed rule: missing, invalid, stale, contradictory or non-finite safety input means STOP/HOLD.
- [ ] Planning and recovery are simulation-only and have no actuator command path.
- [ ] Collision checking, swept volume, clearance, exclusion zones and stopping/recovery states are modelled.
- [ ] Fault injection covers sensor dropout, localization jump, obstacle appearance, blocked route, actuator-model fault and emergency stop.
- [ ] Recovery state machine includes detect fault, stop, stabilize, retreat only if verified safe, replan, require supervised reset.
- [ ] Metrics include collision/violation rate, minimum clearance, task success, safe-stop rate, recovery success, false-safe rate and time/cost.
- [ ] Safety claims are limited to the simulator and tested scenarios; no certification or real-world safety claim.

## Final release gate

No document or volume can be marked complete while a required row is missing evidence. Any unresolved rights, origin, dependency, leakage, safety, novelty, journal fee or indexing issue blocks the affected item. If evidence cannot be generated within free/local constraints, document the limitation rather than inventing it.


## Promotion portfolio deliverables (added 2026-12-28)

| ID | Required item | Evidence | Status |
|---|---|---|---|
| PROMO-01 | Integrated Thai-English three-study book draft | promotion-portfolio/BOOK_TH_EN_MASTER_DRAFT.md | IMPLEMENTED_DRAFT_NOT_COMPLETE |
| PROMO-02 | Independent manuscript 1: appearance classification | promotion-portfolio/MANUSCRIPT_1_APPEARANCE_CLASSIFICATION_TH_EN.md | IMPLEMENTED_DRAFT_NOT_COMPLETE |
| PROMO-03 | Independent manuscript 2: coconut fruit detection/counting | promotion-portfolio/MANUSCRIPT_2_DETECTION_COUNTING_TH_EN.md | IMPLEMENTED_DRAFT_NOT_COMPLETE |
| PROMO-04 | Independent manuscript 3: coconut harvest decision support | promotion-portfolio/MANUSCRIPT_3_HARVEST_DECISION_SUPPORT_TH_EN.md | IMPLEMENTED_DRAFT_NOT_COMPLETE |
| PROMO-05 | Official promotion evidence and no-omission register | promotion-portfolio/PROMOTION_EVIDENCE_AND_COMPLETENESS_REGISTER.md | IMPLEMENTED_DRAFT_NOT_COMPLETE |
| PROMO-06 | Retrieve the three previously created private-repository works | Exact original repository/file/commit evidence | PRESERVED/INDEXED: three original private-repository works are identified in ORIGINAL_RESEARCH_REPOSITORIES_TH.md; historical methods remain distinct from the synthetic-only track |
| PROMO-07 | Confirm current DOA eligibility, work group, required work count/type, authorship rules and submission window | Current official forms and written HR confirmation | NOT_STARTED |
| PROMO-08 | Verify Q1-Q3 journal quartile, scope and total zero-fee route for each target | Dated official ranking and publisher policy evidence | NOT_STARTED |
| PROMO-09 | Complete experiments, results, figures, statistics and reproducibility package for each manuscript | Raw run bundles, clean rerun logs and hashes | NOT_STARTED |
| PROMO-11 | Thai-language zero-omission master register covering original-work retrieval, book, three papers, experiments, journal checks and promotion evidence | promotion-portfolio/MASTER_COMPLETENESS_REGISTER_TH.md | IMPLEMENTED_DRAFT_NOT_COMPLETE |
| PROMO-10 | Evidence that work is attributable to official duties and provides agricultural benefit | Authorization, assignment, supervisor confirmation, utilization evidence | NOT_STARTED |

Draft existence is not evidence of experimental completion, journal acceptance, publication, or promotion eligibility.


## Scope-governance additions — 2026-12-28

The active two-paper scope and cancelled real-image set are governed by `ACTIVE_12_TOPIC_COCONUT_Q1_ALIGNMENT.md`. These rows prevent scope drift between the 12-topic programme, the synthetic technical track and the separate historical promotion portfolio.

| ID | Required item | Applies to | Completion evidence | Initial status |
|---|---|---|---|---|
| SCOPE-01 | Preserve exactly two active AI Coconut Q1-target manuscript IDs: C01 and C02 | 12-topic programme | ACTIVE_12_TOPIC_COCONUT_Q1_ALIGNMENT.md; Volume 1 and Volume 2 protocols | RECORDED |
| SCOPE-02 | C01 remains synthetic-only appearance-group classification | C01 | Simulator appearance/material code, deterministic label rule and versioned synthetic render manifest | IMPLEMENTED_PARTIAL; dataset/training/evaluation not verified |
| SCOPE-03 | C02 remains synthetic-only occlusion-aware 3D coconut localization/geometric reconstruction | C02 | Scene-graph coordinates, virtual sensor/calibration records, 3D reconstruction outputs and held-out evaluation | PROTOCOL_DEFINED; end-to-end implementation not verified |
| SCOPE-04 | Exclude the cancelled real-image maturity-classification topic | Cancelled set | Explicit cancellation record; no active manuscript, data pipeline or Q1 mapping | CANCELLED |
| SCOPE-05 | Exclude the cancelled real-image fruit detection/localization topic | Cancelled set | Explicit cancellation record; no active manuscript, data pipeline or Q1 mapping | CANCELLED |
| SCOPE-06 | Exclude the cancelled real-image robotic harvest planning/integration topic | Cancelled set | Explicit cancellation record; no active manuscript, data pipeline or Q1 mapping | CANCELLED |
| SCOPE-07 | Keep the three original private-repository promotion works as historical/source records; do not relabel their methods as synthetic-only | Promotion portfolio | Original repository index, immutable source history and explicit policy-conflict notes | PRESERVED; policy compatibility unresolved |
| SCOPE-08 | Keep Volume 3 safety/recovery utilities outside the canonical 12 topics and the two active Coconut Q1 manuscripts | Volume 3 | Topic-ID mapping and overlap review | OUTSIDE_CANONICAL_12; TECHNICAL_R&D_ONLY |
| SCOPE-09 | Verify exact Q1 journal category/year, scope, indexing and all fees for both target manuscripts | C01/02 | Dated authoritative ranking and publisher fee evidence | NOT_STARTED |
| SCOPE-10 | Preserve the other ten canonical research topics without renaming, renumbering or inferred replacement | 12-topic programme | Canonical 12-topic crosswalk file and controlling programme register | RECORDED; retain crosswalk parity |

**No-omission note:** The 12-topic crosswalk is recorded in CANONICAL_12_TOPIC_CROSSWALK.md; maintain parity with the controlling programme register. Q1-target status is not a journal ranking, submission, acceptance or publication.


## Canonical register parity correction — 2026-12-28

The canonical IDs and titles are C01 and C02, not local aliases. See CANONICAL_12_TOPIC_CROSSWALK.md for all 12 topic IDs and exact titles. C01 is appearance-group classification under visual variations; C02 is occlusion-aware 3D localization and geometric reconstruction. Volume 3 is technical R&D outside the canonical 12-topic count. The historical promotion-portfolio manuscript 2 (fruit detection/counting) is not C02.
