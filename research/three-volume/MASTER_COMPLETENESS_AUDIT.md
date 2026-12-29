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
| CODE-02 | Automated unit/integration tests | All | Passing logs and test coverage map | IMPLEMENTED_TESTED_NOT_REPRODUCED |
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


| INFRA-01 | Shared synthetic-data contract | All | Versioned contract and review | IMPLEMENTED_TESTED |
| INFRA-02 | JSON Schema for scene metadata; generator/schema required-field alignment corrected | All | Schema contract regression test; full Draft 2020-12 validation still pending | IMPLEMENTED_NOT_TESTED |
| INFRA-03 | Deterministic CPU scene metadata generator | All | Fixed-seed byte-identical output and sample manifest | IMPLEMENTED_TESTED_NOT_REPRODUCED |
| INFRA-04 | Family-level split leakage auditor with hash, numeric and deterministic split checks | All | Adversarial fixtures authored; execution log pending | IMPLEMENTED_TESTED_NOT_REPRODUCED |
| INFRA-05 | Classification metrics evaluator with abstention | Vol. 1 | Hand-calculated fixture comparison | IMPLEMENTED_TESTED_NOT_REPRODUCED |
| INFRA-06 | Fail-closed simulation safety supervisor | Vol. 3 | Missing/invalid/fault and safe-retreat tests | IMPLEMENTED_TESTED_NOT_REPRODUCED |
| INFRA-07 | Integrated experiment execution plan | All | Workstream-to-artifact acceptance review | IMPLEMENTED |
| INFRA-08 | Dependency-free toy renderer producing RGB/depth/instance-mask proxies | All | Deterministic PPM/PGM outputs and SHA-256 manifest; not calibrated RGB-D or physical simulation | IMPLEMENTED_TESTED_NOT_REPRODUCED |
| INFRA-09 | Robot kinematics/collision/reachability implementation | Vol. 2 | Validated robot model, solver and test suite | NOT_STARTED |
| INFRA-10 | Path planner and fault-injection simulator | Vol. 3 | Deterministic scenario logs and safety metrics | NOT_STARTED |
| INFRA-11 | End-to-end clean-checkout execution | All | Independent run log from pinned commit | NOT_STARTED |
| INFRA-12 | 3D localization and reachability metrics evaluator | Vol. 2 | `tools/evaluate_localization_reachability.py`; known-answer and invalid-input fixtures authored | IMPLEMENTED_TESTED_NOT_REPRODUCED |
| INFRA-13 | Safety and recovery metrics evaluator | Vol. 3 | `tools/evaluate_safety_recovery.py`; hazard, false-safe, clearance and recovery fixtures authored | IMPLEMENTED_TESTED_NOT_REPRODUCED |
| INFRA-14 | Deep scene schema/label/range/split auditor | All | Required-field, label, numeric, family-split and SHA-256 checks; tests authored, not run | IMPLEMENTED_TESTED_NOT_REPRODUCED |
| INFRA-15 | Rendered RGB/depth/mask bundle integrity auditor | All | Local-path, SHA-256, PPM/PGM dimensions, pixel ranges, non-empty mask and depth-mask consistency checks | IMPLEMENTED_TESTED_NOT_REPRODUCED |
| TEST-01 | Regression suite for deterministic generation, schema-key alignment, tampered hashes, numeric edge cases, evaluators and safety gates | All | 59 authored unit tests (24 tool-suite tests + 35 three-volume regression tests); all passed in CI run 52333402010 | IMPLEMENTED_TESTED_NOT_REPRODUCED |
| TEST-02 | Full JSON Schema Draft 2020-12 validation with valid/invalid records | All | Standards-compliant validator run and retained output | NOT_STARTED |
| TEST-03 | Procedural renderer output, manifest and byte-determinism regression tests | All | Two authored tests; execution log pending | IMPLEMENTED_TESTED_NOT_REPRODUCED |
| TEST-04 | Render bundle auditor pass and tamper-detection regression tests | All | Two authored tests; execution log pending | IMPLEMENTED_TESTED_NOT_REPRODUCED |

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

### Volume 2 — 3D localization and reachability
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


## Manuscript and publication additions — 2026-12-28

| ID | Required item | Applies to | Completion evidence | Current status |
|---|---|---|---|---|
| MS-01 | English full-manuscript working draft | Vol. 1 | `manuscripts/VOLUME_1_MANUSCRIPT_EN.md` | IN_PROGRESS — results pending |
| MS-02 | Thai full-manuscript working draft | Vol. 1 | `manuscripts/VOLUME_1_MANUSCRIPT_TH.md` | IN_PROGRESS — results pending |
| MS-03 | English full-manuscript working draft | Vol. 2 | `manuscripts/VOLUME_2_MANUSCRIPT_EN.md` | IN_PROGRESS — 3D implementation/results pending |
| MS-04 | Thai full-manuscript working draft | Vol. 2 | `manuscripts/VOLUME_2_MANUSCRIPT_TH.md` | IN_PROGRESS — 3D implementation/results pending |
| MS-05 | English full-manuscript working draft | Vol. 3 | `manuscripts/VOLUME_3_MANUSCRIPT_EN.md` | IN_PROGRESS — planner/fault simulation/results pending |
| MS-06 | Thai full-manuscript working draft | Vol. 3 | `manuscripts/VOLUME_3_MANUSCRIPT_TH.md` | IN_PROGRESS — planner/fault simulation/results pending |
| PUB-10 | Cross-volume overlap and novelty assessment | All | `PUBLICATION_READINESS_AND_PARALLEL_WORKPLAN.md` | IN_PROGRESS — novelty not established |
| PUB-11 | Journal-specific zero-fee route approval | Each | Dated official publisher fee and ranking evidence | NOT_STARTED |
| PUB-12 | Submission-ready manuscript | Each | Complete executed results, figures, verified references, declarations, journal compliance | BLOCKED |
| PUB-13 | Claim-to-evidence traceability | Each | Every claim linked to retained raw experiment outputs | NOT_STARTED |

**Important:** Creating a manuscript draft does not satisfy the final release gate. All three volumes remain NO-GO for journal submission until results, novelty, reproducibility, provenance, and journal checks are complete.

## Additional implementation — 2026-12-28

| ID | Required item | Applies to | Completion evidence | Current status |
|---|---|---|---|---|
| INFRA-16 | Timestamp-aware fail-closed safety gate | Vol. 3 | `tools/safety_supervisor.py::assess_timestamped`; freshness and invalid-time checks | IMPLEMENTED_TESTED_NOT_REPRODUCED |
| INFRA-17 | Localization and reachability log evaluator | Vol. 2 | `tools/evaluate_localization_reachability.py` | IMPLEMENTED_TESTED_NOT_REPRODUCED |
| INFRA-18 | Safety/fault/recovery log evaluator | Vol. 3 | `tools/evaluate_safety_recovery.py` | IMPLEMENTED_TESTED_NOT_REPRODUCED |
| TEST-05 | Localization/reachability evaluator regression tests | Vol. 2 | `tests/test_localization_reachability_metrics.py` | IMPLEMENTED_TESTED_NOT_REPRODUCED |
| TEST-06 | Safety/recovery evaluator regression tests | Vol. 3 | `tests/test_safety_recovery_metrics.py` | IMPLEMENTED_TESTED_NOT_REPRODUCED |
| TEST-07 | Timestamp freshness and fail-closed regression tests | Vol. 3 | `tests/test_timestamped_safety_supervisor.py` | IMPLEMENTED_TESTED_NOT_REPRODUCED |

These new evaluators summarize supplied logs only. They do not implement RGB-D calibration, 3D reconstruction, robot kinematics, collision planning, orchard hazard simulation, or physical safety validation. Tests have been authored but no execution log is yet available.

## Parallel implementation additions — 2026-12-28

| ID | Required item | Applies to | Completion evidence | Current status |
|---|---|---|---|---|
| INFRA-19 | PPM feature extraction and synthetic appearance model training/evaluation | Vol. 1 | `tools/train_synthetic_appearance.py`; simulator-only 2D render input; held-out family split | IMPLEMENTED_TESTED_NOT_REPRODUCED |
| INFRA-20 | Deterministic pinhole depth-camera projection, z-buffer, noise/dropout and unprojection | Vol. 2 | `tools/rgbd_camera_model.py` | IMPLEMENTED_TESTED_NOT_REPRODUCED |
| INFRA-21 | Parameterized DH forward kinematics, position-only damped least-squares IK and sphere-link collision checks | Vol. 2 | `tools/robot_kinematics.py`; illustrative fixture only | IMPLEMENTED_TESTED_NOT_REPRODUCED |
| INFRA-22 | Deterministic A* grid planner with footprint inflation and diagonal corner protection | Vol. 3 | `tools/grid_hazard_planner.py` | IMPLEMENTED_TESTED_NOT_REPRODUCED |
| INFRA-23 | Seeded simulation fault-campaign generator | Vol. 3 | `tools/fault_campaign.py` | IMPLEMENTED_TESTED_NOT_REPRODUCED |
| TEST-08 | Synthetic appearance feature/model regression tests | Vol. 1 | `tests/test_appearance_proxy_experiment.py` | IMPLEMENTED_TESTED_NOT_REPRODUCED |
| TEST-09 | RGB-D camera projection/unprojection tests | Vol. 2 | `tests/test_rgbd_camera_model.py` | IMPLEMENTED_TESTED_NOT_REPRODUCED |
| TEST-10 | DH FK/IK and collision regression tests | Vol. 2 | `tests/test_robot_kinematics.py` | IMPLEMENTED_TESTED_NOT_REPRODUCED |
| TEST-11 | A* path and footprint-inflation tests | Vol. 3 | `tests/test_grid_hazard_planner.py` | IMPLEMENTED_TESTED_NOT_REPRODUCED |
| TEST-12 | Deterministic fault campaign tests | Vol. 3 | `tests/test_fault_campaign.py` | IMPLEMENTED_TESTED_NOT_REPRODUCED |
| TEST-13 | End-to-end PPM render → synthetic training → held-out evaluation test | Vol. 1 | `tests/test_synthetic_appearance_pipeline.py` | IMPLEMENTED_TESTED_NOT_REPRODUCED |

**Evidence boundary:** Volume 1 uses the repository's toy 2D orthographic renderer and simulator-native palette labels. Volume 2 uses pinhole math and a generic two-link fixture, not a selected product robot or calibrated physical sensor. Volume 3 uses a 2D occupancy grid and deterministic event fixtures, not a full orchard physics/safety simulator. Comprehensive CI is pending.

| INFRA-24 | Oracle-mask RGB-D target localization with simulator point IDs and abstention | Vol. 2 | `tools/depth_mask_localization.py` | IMPLEMENTED_TESTED_NOT_REPRODUCED |
| INFRA-25 | Integrated 2D grid hazard replan and fault campaign | Vol. 3 | `tools/run_grid_safety_campaign.py`; no actuator interface | IMPLEMENTED_TESTED_NOT_REPRODUCED |
| TEST-14 | RGB-D depth-mask localization and transform tests | Vol. 2 | `tests/test_depth_mask_localization.py` | IMPLEMENTED_TESTED_NOT_REPRODUCED |
| TEST-15 | Integrated grid hazard/replan/fault campaign tests | Vol. 3 | `tests/test_grid_safety_campaign.py` | IMPLEMENTED_TESTED_NOT_REPRODUCED |

| TEST-16 | Hazard-conditioned safe-stop-rate denominator regression | Vol. 3 | `tests/test_safety_recovery_metrics.py::test_safe_stop_rate_uses_only_hazard_scenarios` | PASSED — CI 52333402010 |

## Executed evidence snapshot — 2026-12-28

- CI run: https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52333402010
- Test suites: 24 tool tests + 35 three-volume tests = 59 passed.
- Shared synthetic metadata: 5,000 records; 1,000 scene families; train 3,940 / validation 550 / test 510; hash/split audit passed with zero errors.
- Volume 1: 800 procedural 2D scenes rendered; manifest integrity audit passed; 530 known-class training samples; 74 known-class held-out samples; 16 unknown held-out samples; known accuracy/coverage/macro-F1 1.00; unknown rejection 13/16 (0.8125). **Toy 2D palette only; not a real-world result.**
- Volume 2: pinhole smoke fixture 5 valid depth pixels; oracle-mask localization error 0.000 m on a symmetric noise-free target fixture; generic two-link IK position error 0.0000311 m. **Mathematical fixture only; not a selected robot or calibrated sensor.**
- Volume 3: standalone fault campaign 140 scenarios, 126/126 injected faults detected, 14 retreat requests, 7 verified retreat successes, safe-stop rate 133/140 (0.95); grid campaign 120 scenarios, 39 dynamic-hazard scenarios, 55/55 faults detected, hazard-conditioned safe-stop rate 20/39 (0.5128), zero grid path collisions/false-safe decisions, minimum grid clearance 0.103553 m. **2D simulation only; not physical safety evidence.**
- Artifact: https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52333402010/artifacts/18065747592
- Artifact ZIP SHA-256: `675db612de908d522450820ec0ca5d781d8b7e4aac3f02173096161e63938eaf`

The corrected evaluator now counts only hazard-conditioned safe stops in the numerator and denominator. All 59 tests passed after the correction. This does not complete the full scientific benchmark or journal submission gates.

| TEST-16 | Hazard-conditioned safe-stop-rate denominator regression | Vol. 3 | `tests/test_safety_recovery_metrics.py::test_safe_stop_rate_uses_only_hazard_scenarios` | IMPLEMENTED_TESTED_NOT_REPRODUCED |

| SEC-01 | Core Python dependency vulnerability audit after requirements remediation | All | `pip-audit -r requirements.txt` on updated manifest | IMPLEMENTED_TESTED_NOT_REPRODUCED |
| SEC-02 | Pillow optional dependency status | Legacy image tools | CVE-2026-137940 has no fixed upstream version in current advisory; removed from core requirements | BLOCKED |
| SEC-03 | Transformers minimum version | Model tooling | `transformers>=5.25.0,<6.0.0` to avoid CVE-2026-145808 affected range | IMPLEMENTED_TESTED_NOT_REPRODUCED |

| SEC-04 | Transformers/Hugging Face Hub resolver compatibility | All | `transformers>=5.25.0,<6.0.0` with `huggingface-hub>=2.4.0,<3.0`; CI resolver and pip-audit result pending | IMPLEMENTED_TESTED_NOT_REPRODUCED |

| SEC-05 | Core requirements pip-audit and Bandit security scan | All | CI run 52334458036; no known vulnerabilities and no Bandit issues | IMPLEMENTED_TESTED_NOT_REPRODUCED |

| SEC-06 | CodeQL static analysis for Python and GitHub Actions | All | CI run 52334458036 completed successfully | IMPLEMENTED_TESTED_NOT_REPRODUCED |


## Parallel CPU-only continuation — 2026-12-28

| ID | Required item | Applies to | Completion evidence | Current status |
|---|---|---|---|---|
| INFRA-26 | Non-oracle depth-only connected-component localization baseline | Vol. 2 | `tools/depth_component_localization.py`; consumes depth + intrinsics only, no simulator point IDs or instance masks | IMPLEMENTED |
| TEST-17 | Depth-only localization, ambiguity abstention, depth-prior, noise filtering and invalid-input regression tests | Vol. 2 | `tests/test_depth_component_localization.py`; 6 local CPU tests passed in the authoring environment; clean-checkout reproduction pending | EXECUTED_NOT_REPRODUCED |

**Evidence boundary:** this is a simple depth-discontinuity connected-component baseline, not a trained RGB segmentation model, calibrated physical RGB-D system, coconut detector, or field-validated localization system. It is deliberately conservative: if more than one qualifying component remains after an optional depth prior, it abstains.


| INFRA-27 | Scene-family cluster bootstrap for held-out appearance metrics | Vol. 1 | `tools/cluster_bootstrap_metrics.py`; deterministic percentile intervals resample complete scene families | IMPLEMENTED |
| TEST-18 | Cluster bootstrap determinism, family mapping, minimum-cluster and abstention tests | Vol. 1 | `tests/test_cluster_bootstrap_metrics.py`; 4 local CPU tests passed in the authoring environment | EXECUTED_NOT_REPRODUCED |

**Evidence boundary:** bootstrap intervals describe only the supplied synthetic scene-family population. They do not establish orchard, cultivar, sensor, site, seasonal or biological generalization. The evaluator requires at least two scene families and never treats individual images as independent bootstrap units.


| INFRA-28 | Deterministic compound-fault campaign using timestamp-aware fail-closed supervisor | Vol. 3 | `tools/compound_fault_campaign.py`; 1–4 simultaneous failed preconditions plus stale-state combinations | IMPLEMENTED |
| TEST-19 | Compound-fault determinism, fail-closed response, review-only nominal state and configuration validation | Vol. 3 | `tests/test_compound_fault_campaign.py`; 3 local CPU tests passed in the authoring environment | EXECUTED_NOT_REPRODUCED |

**Evidence boundary:** this campaign tests only the software supervisor's decision logic with synthetic state records. A nominal state yields `REVIEW_REQUIRED`, never authorization. It does not model physical sensors, actuator dynamics, orchard hazards, or certified safety.


| INFRA-29 | Deterministic joint-grid forward-kinematics workspace voxelization with sphere-obstacle collision filtering | Vol. 2 | `tools/sample_workspace.py`; explicit sample budget and limitations | IMPLEMENTED |
| TEST-20 | Workspace determinism, obstacle filtering and configuration-budget tests | Vol. 2 | `tests/test_sample_workspace.py`; included in PR validation run; see failure note below | IMPLEMENTED_TESTS_ADDED |

| INFRA-30 | Time-expanded A* for supplied dynamic occupancy schedules with wait action and finite horizon | Vol. 3 | `tools/time_expanded_hazard_planner.py`; simulation-only known-future schedule | IMPLEMENTED |
| TEST-21 | Dynamic blocker waiting, static obstacle, finite horizon, no-wait and blocked-state tests | Vol. 3 | `tests/test_time_expanded_hazard_planner.py`; two test expectation defects corrected in follow-up commit | CORRECTED_PENDING_RECHECK |

**Evidence boundary:** Volume 2 workspace voxels are a finite sampled approximation of a supplied generic DH model; they omit orientation, dynamics, payload and continuous swept collision. Volume 3's time-expanded planner assumes the future occupancy schedule is already known; it does not perceive or predict hazards and is not a physical motion planner.


## Parallel implementation addition — 2026-12-29

| ID | Required item | Applies to | Completion evidence | Current status |
|---|---|---|---|---|
| INFRA-31 | Multiclass confidence calibration, Brier score and reliability bins | Vol. 1 | `tools/appearance_calibration.py`; strict probability validation and fixed-bin ECE | IMPLEMENTED_NOT_TESTED |
| INFRA-32 | Selective risk/coverage curve for confidence-based abstention | Vol. 1 | `tools/appearance_calibration.py`; thresholds are supplied explicitly; choose thresholds on validation only | IMPLEMENTED_NOT_TESTED |
| INFRA-33 | First-order pixel/depth/intrinsic uncertainty propagation to 3D covariance | Vol. 2 | `tools/pose_uncertainty.py`; Jacobian propagation with optional camera-to-world rotation | IMPLEMENTED_NOT_TESTED |
| INFRA-34 | Joint-space interpolated capsule/sphere trajectory collision screening | Vol. 3 | `tools/swept_volume_verifier.py`; sample budget and obstacle inflation by declared uncertainty margin | IMPLEMENTED_NOT_TESTED |
| TEST-22 | Calibration/ECE/Brier/selective-risk regression tests | Vol. 1 | `tests/test_appearance_calibration.py`; clean-checkout run pending | IMPLEMENTED_NOT_TESTED |
| TEST-23 | Pose covariance and input-validation regression tests | Vol. 2 | `tests/test_pose_uncertainty.py`; clean-checkout run pending | IMPLEMENTED_NOT_TESTED |
| TEST-24 | Intermediate-configuration collision and uncertainty-margin regression tests | Vol. 3 | `tests/test_swept_volume_verifier.py`; clean-checkout run pending | IMPLEMENTED_NOT_TESTED |

**Evidence boundary:** Volume 1 calibration metrics apply only to supplied held-out synthetic predictions. Volume 2 covariance is a first-order approximation assuming independent input errors and does not include calibration correlations, segmentation uncertainty or non-Gaussian effects. Volume 3 checks sampled joint configurations with capsule/sphere approximations; a sampled-clear result is not a continuous collision proof and does not establish physical safety.


## Manuscript Draft B and publication evidence audit — 2026-12-29

| ID | Required item | Applies to | Completion evidence | Current status / blocker |
|---|---|---|---|---|
| PUB-10 | Three English full-text narratives with abstract, introduction, methods, results, discussion, limitations, conclusion, declarations and references | All | `manuscripts/VOLUME_1_MANUSCRIPT_EN.md`, `VOLUME_2_MANUSCRIPT_EN.md`, `VOLUME_3_MANUSCRIPT_EN.md` | IMPLEMENTED; still working drafts, not submission-ready |
| PUB-11 | Thai companion texts scientifically harmonized with English Draft B | All | Three `*_MANUSCRIPT_TH.md` files; commit `e361ee66bf2ff157d7597d2a3b086cb7c03e8ed2` | IMPLEMENTED; editorial terminology/reference check remains |
| PUB-12 | Results section maps every numeric statement to retained run evidence | All | CI artifact/run references and experiment records | PARTIAL; pilot/smoke evidence only, full benchmarks absent |
| PUB-13 | Discussion states actual interpretation and does not leave editorial prompts | All | English Draft B discussions | IMPLEMENTED; requires independent scientific review |
| PUB-14 | Volume 1 calibration metrics applied to frozen held-out predictions | Vol. 1 | Brier/ECE/reliability/risk-coverage report | BLOCKED; full prediction bundle not generated |
| PUB-15 | Volume 2 3D orchard and robot-specific reachability benchmark | Vol. 2 | Scene graph, non-oracle localization, product robot model and held-out results | BLOCKED |
| PUB-16 | Volume 3 integrated 3D dynamic-hazard and recovery benchmark | Vol. 3 | 3D scenarios, independent retreat verification, dynamic/compound fault logs | BLOCKED |
| PUB-17 | Independent clean-checkout reproduction of Draft B evidence | All | Pinned commit, environment and raw logs | NOT_STARTED |
| PUB-18 | Final references, declarations, author approvals and journal formatting | All | Journal-specific submission checklist | NOT_STARTED |

**Current decision: NO-GO FOR SUBMISSION.** Draft B is a complete narrative revision, not proof that the experiments or novelty gates are complete.


## Manuscript and protocol harmonization — 2026-12-29

| ID | Required item | Applies to | Completion evidence | Current status / blocker |
|---|---|---|---|---|
| PUB-19 | Three Thai full-text manuscripts harmonized to English Draft B | All | Three `manuscripts/VOLUME_*_MANUSCRIPT_TH.md` files; commit `e361ee66bf2ff157d7597d2a3b086cb7c03e8ed2` | IMPLEMENTED; editorial terminology/reference check remains |
| PUB-20 | Prospective experiment preregistration and per-volume evaluation matrix | All | `EXPERIMENT_PREREGISTRATION_AND_EVALUATION_MATRIX.md`; commit `1d1c70bd97058bf7033fa84fa103e37227663850` | IMPLEMENTED; protocol is prospective, confirmatory runs not executed |
| PUB-21 | Bilingual manuscript claim-to-evidence consistency audit | All | English/Thai paired review against retained smoke artifacts and protocol | IN_PROGRESS; independent reviewer required |
| PUB-22 | Novelty and reference verification against current peer-reviewed work | All | Expanded 2024–2026 publisher/index-checked literature register and six manuscript related-work updates | IN_PROGRESS; focused review expanded, systematic database search and complete DOI/metadata audit still BLOCKING |
| PUB-23 | Complete figures/tables generated from raw confirmatory outputs | All | Machine-generated source data and figure scripts | BLOCKED; full confirmatory outputs absent |

The Thai manuscripts were revised to replace future-tense editorial prompts with evidence-bounded discussion, incorporate the relevant calibration/uncertainty/planning tools, and explicitly state their limitations. This is harmonization, not certified translation or new experimental evidence.

The new experiment preregistration defines shared run identity, family-level splits, statistical handling, raw artifact retention, per-volume factors/baselines/metrics/negative controls and stop/go gates. It is prospective and must not be described as an executed experiment.


## 3D implementation additions (2026-12-29)

| INFRA-16 | Deterministic low-fidelity 3D coconut/orchard renderer with pinhole projection, z-buffer depth, instance masks and object-level simulator truth | Vol. 1–2 | `tools/coconut_3d_scene.py`; 5 focused tests passed in ChatGPT-side Python; independent reproduction and geometric validation pending | IMPLEMENTED_TESTED_NOT_REPRODUCED |
| INFRA-17 | Deterministic 3D moving-hazard schedule and fail-closed Cartesian retreat screen | Vol. 3 | `tools/orchard_hazard_3d.py`; 6 focused tests passed in ChatGPT-side Python; not robot-link or dynamics verification | IMPLEMENTED_TESTED_NOT_REPRODUCED |
| EXP-3D-01 | Full V1 3D family-disjoint confirmatory benchmark with nuisance/OOD/calibration and cluster intervals | Vol. 1 | Frozen family split, raw run bundle, complete baselines and uncertainty report | NOT_STARTED |
| EXP-3D-02 | Non-oracle V2 RGB-D localization and robot-specific reachability benchmark | Vol. 2 | Non-oracle estimator, sensor model and dimensioned robot/tool/base CAD or URDF | BLOCKED |
| EXP-3D-03 | Integrated V3 3D robot-link dynamic-hazard campaign and independently implemented retreat verifier | Vol. 3 | Dynamic scenario logs, robot geometry, independent verifier and false-safe audit | IN_PROGRESS |
| REPRO-3D-01 | Clean-checkout reproduction of new 3D modules and generated evidence bundle | All | Independent run log from pinned commit | NOT_STARTED |

These additions are implementation milestones only. Do not upgrade the manuscript submission gate until confirmatory runs, independent reproduction, reference verification, figures/tables, provenance audit and author/journal checks are complete.


## Dynamic 3D robot-link verification — 2026-12-29

| ID | Required item | Applies to | Completion evidence | Current status / blocker |
|---|---|---|---|---|
| INFRA-18 | Time-aligned DH joint-trajectory verifier against moving 3D spherical hazards with conservative motion inflation | Vol. 3 | `tools/dynamic_robot_retreat.py`; 8 focused GPT-side tests passed; current-head CI pending for this commit | IMPLEMENTED_TESTED_NOT_REPRODUCED |
| EXP-3D-04 | Deterministic 500-scenario dynamic retreat pilot with dense temporal reference | Vol. 3 | `tools/run_dynamic_retreat_campaign.py`; seed 901; 166 dense-reference collision scenarios; 248 sampled-verified retreats; 252 STOP_HOLD; 0 false-safe against the dense sampled reference | PILOT_ONLY_NOT_CONFIRMATORY; generic two-link fixture |

The new verifier is separate from the Cartesian retreat screen but shares the repository DH forward-kinematics/capsule collision implementation. The dense reference is a high-resolution temporal sampler, not a formal continuous proof or an independent physical validation. Product-specific robot geometry, non-oracle hazard perception/prediction, dynamics, independent clean-checkout reproduction and family-level confirmatory statistics remain blockers.


## Expanded literature and pilot evidence status — 2026-12-29

| ID | Required item | Applies to | Completion evidence | Current status / blocker |
|---|---|---|---|---|
| PUB-24 | Direct coconut appearance/detection, perception-actionability, dynamic planning and fault-recovery literature integrated into all six manuscripts | All | Updated six manuscripts and LITERATURE_NOVELTY_GAP_REGISTER.md; publisher/index DOI records checked for cited additions | IMPLEMENTED_PARTIAL; exhaustive systematic review, deduplication and independent reference audit pending |
| PUB-25 | Narrow novelty claims to exclude established coconut maturity classification, coconut cluster/picking-point detection, generic RGB-D planning and generic dynamic recovery | All | Related-work updates in all six manuscripts and revised novelty firewall | IMPLEMENTED; independent academic review pending |
| EXP-3D-05 | GPT-side 1,000-scene V1 mask-conditioned kNN diagnostic | Vol. 1 | 200 scene families; 735/125/140 family split; 28 held-out test families; 92.9% known coverage, 78.8% accepted accuracy, 0.771 macro-F1 with abstention penalty, 100% unknown rejection | DIAGNOSTIC_ONLY_NOT_CONFIRMATORY; oracle mask, local renderer reimplementation, no clean-checkout bundle |
| EXP-3D-06 | GPT-side V2 depth-only point-cloud proposal diagnostic on current point-splat renderer | Vol. 2 | 100-scene nominal run: precision 0.305, recall 0.460; 100-scene stress run: precision 0.179, recall 0.490 | FAIL / REDESIGN; high false positives and low recall; no robot reachability claim |

The V1 pilot is an oracle-mask classification upper bound and does not validate non-oracle detection. The V2 proposal pilot is a diagnostic of the current renderer/proposal combination and is not a publishable result. These rows record failures and limits so they cannot be silently omitted from later manuscript revisions.


## Source-level scientific implementation audit — 2026-12-29

**Audit basis:** direct inspection of the current branch source at `cb2856779a35bc959369565ee2063b3a7a6244fc`. This is a code-reading audit only. No new experiment, test, benchmark, or independent reproduction is claimed in this section.

| ID | Source-level finding | Affected volume | Required correction / evidence | Status |
|---|---|---|---|---|
| SRC-V1-01 | `tools/coconut_3d_scene.py` uses class-associated hue palettes (`CLASS_HUE`) with limited colour perturbation. The renderer configuration does not consume illumination or occlusion nuisance controls; those controls therefore do not change rendered pixels through this renderer. | Vol. 1 | Implement and test actual illumination direction/intensity/colour, shadowing, geometric occlusion, texture/background variation and class-overlap controls. Add paired-seed tests showing each factor changes the intended RGB/depth/mask outputs while preserving simulator object identity and exact ground truth. | BLOCKED — renderer redesign required |
| SRC-V1-02 | The 3D point-splat renderer is not yet connected to the Volume 1 training/evaluation pipeline. Existing V1 manuscript results describe a separate 2D palette renderer. | Vol. 1 | Integrate one versioned renderer-to-dataset-to-model path; freeze a new family split and protocol; retain raw predictions and per-scene render bundles. Do not combine 2D pilot results with future 3D results. | BLOCKED — end-to-end integration required |
| SRC-V2-01 | `tools/depth_component_localization.py` is a depth-only connected-component baseline. It abstains whenever more than one qualifying component exists; it does not solve semantic object identity or multi-target association. | Vol. 2 | Add non-oracle candidate proposal and association methods; test single/multiple targets, foliage, touching surfaces, range, calibration perturbation, depth noise/dropout and invalid depth. Report precision/recall/F1, abstention, 3D centre error and family-cluster uncertainty. | BLOCKED — estimator redesign/evaluation required |
| SRC-V2-02 | `tools/pose_uncertainty.py` uses a first-order pinhole Jacobian and independent input variances. It does not model correlated calibration errors, lens distortion, segmentation error, occlusion or non-Gaussian tails. | Vol. 2 | Compare predicted covariance with empirical Monte Carlo errors under declared perturbations; report coverage of 3D confidence ellipsoids and failure of assumptions. Keep the method labelled as an approximation until validated. | IN_PROGRESS — analytical fixture only |
| SRC-V2-03 | The inspected kinematics/reachability evidence uses a generic two-link DH fixture, not a dimensioned coconut-harvester base, mast, arm, tool, stabilizer or joint-limit model. | Vol. 2 | Require a versioned product-specific robot model with dimensions, mass/COM, joint limits, tool centre point, collision geometry and base/stabilizer envelope. Until independently checked, reachability must remain UNKNOWN / NOT VERIFIED. | BLOCKED — product geometry absent |
| SRC-V3-01 | `tools/run_dynamic_retreat_campaign.py` models a generic two-revolute-joint DH arm (0.60 m and 0.40 m links) with prescribed spherical hazard trajectories. Its reference checks 50 temporal subdivisions per interval; this is a sampled comparator, not a continuous-time proof. | Vol. 3 | Add compound fault × moving-hazard × perception/prediction delay scenarios, robot-specific link/tool/base geometry, independent verifier implementation, time-step convergence analysis and adversarial boundary cases. | BLOCKED — generic sampled pilot only |
| SRC-V3-02 | The campaign has no physical dynamics, actuator response, payload, structural deflection, base stability, sensor/perception uncertainty or physical emergency-stop evidence. | Vol. 3 | Keep claims limited to the exact synthetic scenario and verifier assumptions. Do not claim physical risk reduction, certified safety, or safe live cutting. | BLOCKED — physical evidence absent |
| SRC-SHARED-01 | Existing passing CI verifies code paths and regression contracts; it does not establish the scientific hypotheses, independent reproduction, external validity or journal readiness. | All | Preserve separate software / simulator-experiment / physical-validation evidence levels in every manuscript table, abstract and conclusion. | VERIFIED AS CLAIM BOUNDARY |

### Immediate execution order

1. **V1 first:** correct the renderer so nuisance factors are real pixel-level interventions; add renderer contract tests; integrate the 3D renderer end-to-end; then execute a new preregistered family-disjoint benchmark with transparent baselines, validation-only threshold selection, OOD and stress slices.
2. **V2 second:** replace the abstain-on-multiple-components dead end with a measurable non-oracle proposal/association pipeline; validate uncertainty coverage; do not report mechanical reachability until a dimensioned product model exists.
3. **V3 third:** promote the generic dynamic campaign to a reproducible scenario suite with independent checker, convergence and compound faults; keep physical safety claims explicitly out of scope.
4. Reconcile all six EN/TH manuscripts against the exact run bundles and the claim-to-evidence matrix. Every number in Results must resolve to a run ID, immutable configuration, raw per-case output and reproducible metric script.
5. Complete systematic literature search, reference/DOI audit, provenance/licence/origin audit, independent clean-checkout reproduction, figures/tables and journal/author/fee checks before changing any paper from NO-GO.

**Current decision:** all three manuscripts remain working drafts / **NO-GO for submission**. Passing CI and source-code presence are not substitutes for the blocked scientific experiments above.


## Additional implementation — 2026-12-29

| ID | Required item | Applies to | Completion evidence | Current status |
|---|---|---|---|---|
| INFRA-24 | Deterministic image-formation nuisance transform: illumination gradient, vignette, texture, and foreground occluder that updates depth/instance buffers and visible-object metadata | Vol. 1 | `tools/render_nuisance.py`; regression suite passed in Coconut Research CI run 52476753282 | IMPLEMENTED_TESTED_NOT_REPRODUCED |
| TEST-14 | Nuisance-factor regression tests: illumination changes RGB; occlusion changes depth/mask visibility; geometry remains unchanged; invalid controls rejected | Vol. 1 | `tests/test_render_nuisance.py`; included in successful regression-suite step in run 52476753282 | IMPLEMENTED_TESTED_NOT_REPRODUCED |
| INFRA-25 | Seeded Monte Carlo consistency evaluator comparing empirical pinhole XYZ covariance to first-order analytic propagation under explicit independent Gaussian input assumptions | Vol. 2 | `tools/validate_pose_uncertainty.py`; regression suite passed in Coconut Research CI run 52476753282 | IMPLEMENTED_TESTED_NOT_REPRODUCED |
| TEST-15 | Deterministic Monte Carlo replay and invalid sample-budget tests | Vol. 2 | `tests/test_pose_uncertainty_monte_carlo.py`; included in successful regression-suite step in run 52476753282 | IMPLEMENTED_TESTED_NOT_REPRODUCED |

**Execution status:** These additions were committed to the existing research branch, but have not been executed in this session. They must not be described as passing tests or experimental results. The nuisance renderer is a controllable synthetic image-formation proxy, not a physically calibrated renderer. The Monte Carlo tool validates numerical consistency only under its declared independent Gaussian input model.


**Verification update (2026-12-29):** Coconut Research CI run [52476753282](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52476753282) completed with conclusion `success`. The regression-suite step, shared synthetic metadata generation/audit, Volume 1 render/evaluation, Volume 2 camera/kinematics smoke fixture, Volume 3 fault campaign/metrics, and reproducibility artifact upload all completed successfully. Artifact: `coconut-research-ci-evidence`, ID `18125473601`, SHA-256 `6ec1428bb2e8f62f6a860690eb59d258d9285a30ffb0c5cd3473f67fdaa5d39a`. This is repository CI verification, not independent clean-checkout reproduction, external validation, or evidence that the research hypotheses are established.
