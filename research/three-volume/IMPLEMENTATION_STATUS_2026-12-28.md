# Implementation Status — 2026-12-28

**Repository:** `Pui89/Coconut-Harvest-AI`  
**Branch:** `research/three-volume-parallel-plan-20261228`  
**Status:** research utilities and corrective hardening committed to this branch; no merge to main.

## Implemented in this branch
- Shared synthetic data / automated label contract.
- JSON Schema for procedural scene metadata; corrected to declare the generator's `simulator_version` field and align required fields with generated records.
- Deterministic CPU-only metadata generator with fixed seed, scene-family IDs and family-level split assignment.
- Hardened dataset auditor checking required contract fields, simulator-only source, appearance-code/label consistency, finite numeric ranges, deterministic family split assignment, duplicate IDs and SHA-256 integrity.
- Classification metrics evaluator with explicit abstention coverage.
- 3D localization error and reachability confusion / false-safe evaluators.
- Safety and recovery metrics evaluator with collision, exclusion-zone, stop, clearance and recovery summaries.
- Fail-closed simulation-only safety supervisor and guarded retreat transition.
- Integrated execution plan for three parallel volume workstreams.
- Expanded Master Completeness Audit with implementation-vs-verification states.
- Dependency-free deterministic toy renderer producing ASCII PPM RGB, PGM depth proxies and PGM fruit instance masks, with per-file SHA-256 manifest.\n- Render-bundle auditor validating manifest structure, local paths, per-file hashes, PPM/PGM dimensions and pixel ranges, non-empty masks, and depth/mask agreement.\n- Renderer documentation states the strict 2D proxy limitations and blocks photorealistic, calibrated RGB-D, biological maturity and physical robot claims.\n- Regression tests expanded to cover generator/schema field compatibility, deterministic generation, simulator-truth compatibility, family split isolation, tampered hashes, boolean-as-numeric rejection, classification abstention, 3D localization, reachability false-safe handling, safety metrics, recovery gating and renderer determinism/output files.

## Exact boundary of this implementation
The metadata generator produces procedural scene records. A separate toy renderer now produces low-resolution **2D proxy** RGB, constant-per-fruit depth and instance masks. It is not a calibrated RGB-D or physically based 3D renderer; it does not create point clouds, train models, run robot kinematics, calculate physical reachability, execute a path planner, or establish field performance. These remain open blockers.

## Verification status
- The schema, auditor and regression-test updates were committed to this branch and their GitHub file contents were fetched back for inspection.
- **24 unit tests across four suites are authored (14 research-tool tests + 6 simulator-truth tests + 2 renderer tests + 2 render-auditor tests) but have not been executed.** No passing test suite, clean-checkout run or CI result is claimed.
- The schema contract test checks that every generated record key is declared and every required schema key is generated; full JSON Schema Draft 2020-12 validation still requires an available validator or a dedicated dependency-free validator.
- No rendered dataset, trained model, benchmark result, manuscript result, journal submission, acceptance or publication is claimed.
- GitHub Actions execution is not assumed available; use local CPU execution and preserve logs. Do not spend unavailable Actions minutes.

## Commands for a local CPU run
From `research/three-volume/tools`:

```bash
python -m unittest -v test_synthetic_truth.py test_research_tools.py test_procedural_renderer.py test_render_manifest_audit.py
python generate_scene_records.py --count 1000 --seed 20261228 --output ../data/scene_records.jsonl
python audit_dataset_splits.py ../data/scene_records.jsonl --report ../data/split_audit.json\npython render_procedural_scenes.py ../data/scene_records.jsonl --output-dir ../data/rendered\npython audit_render_manifest.py ../data/rendered/render_manifest.json --report ../data/rendered/render_audit.json
```

The generated records are metadata fixtures, not rendered training images. A successful metadata audit does not establish visual model performance.

## Next blockers in dependency order
1. Execute the 22 tests and fix any failures; add a dependency-free full schema validator or use an already-installed standards-compliant validator.
2. Add a renderer only after every asset/software licence and origin passes the provenance gate.
3. Generate and audit RGB/depth/masks/point-cloud assets and frozen group splits.
4. Implement separate Volume 1, Volume 2 and Volume 3 experiment modules.
5. Implement a named robot model, kinematics and collision geometry before any reachability claims.
6. Implement simulation-only planning and fault injection before safety/recovery claims.
7. Run experiments, uncertainty/statistics, clean reproduction, novelty review and claim-to-evidence audit.
8. Verify journal quartile, indexing and every mandatory/optional fee for the exact submission route immediately before submission.

## No-omission rule
Every deliverable must be tracked in `MASTER_COMPLETENESS_AUDIT.md` with status, evidence, reviewer/check date and blocker. Never promote a planned or merely implemented item to verified without its acceptance evidence.


## Bilingual book and promotion portfolio update (2026-12-28)

Added and fetched back from the research branch:
- promotion-portfolio/BOOK_TH_EN_MASTER_DRAFT.md — integrated Thai-English book draft with title, abstracts, introduction, contents, methods, evaluation plan, conclusion and starter references.
- promotion-portfolio/MANUSCRIPT_1_APPEARANCE_CLASSIFICATION_TH_EN.md
- promotion-portfolio/MANUSCRIPT_2_3D_LOCALIZATION_REACHABILITY_TH_EN.md
- promotion-portfolio/MANUSCRIPT_3_SAFETY_PLANNING_RECOVERY_TH_EN.md
- promotion-portfolio/PROMOTION_EVIDENCE_AND_COMPLETENESS_REGISTER.md
- README index updated; Master Completeness Audit expanded.

These are structured manuscript drafts, not completed journal submissions. Experiments/results remain pending. The three older private-repository works requested in prior conversations are not all identified; do not claim these new Coconut Harvest AI volumes are the same three until repository provenance confirms it. Official DOA/OCSC criteria, journal quartiles, fees and promotion eligibility require separate verification.

## Parallel implementation update — 2026-12-28

Additional CPU-only research modules added:
- Volume 1: `tools/train_synthetic_appearance.py` extracts 30-dimensional RGB histogram/mean/std features directly from ASCII PPM outputs, trains the existing standard-library logistic-regression model using simulator-native labels from the training split, and evaluates held-out known-class samples plus unknown rejection. It uses the existing 2D toy renderer; it is not a real-image, photorealistic or biological-maturity result.
- Volume 2: `tools/rgbd_camera_model.py` adds deterministic pinhole projection, nearest-depth z-buffer, optional Gaussian depth noise/dropout, and unprojection. `tools/robot_kinematics.py` adds parameterized DH forward kinematics, position-only damped least-squares IK and sphere/link collision checks. The included two-link smoke fixture is illustrative only; no product robot geometry or physical sensor calibration has been selected.
- Volume 3: `tools/grid_hazard_planner.py` adds deterministic A* on a 2D occupancy grid with conservative footprint inflation. `tools/fault_campaign.py` adds seeded simulation-only fault/retreat events. These are not a 3D orchard planner, dynamic physics simulator, swept-volume safety case or actuator interface.
- Added regression suites for the new modules and an end-to-end synthetic PPM training pipeline test.
- Dedicated CI is being expanded to run the original 24 tool tests plus 27 tests in `research/three-volume/tests`, generate a 5,000-record metadata audit, render and train on an 800-scene 2D synthetic sample, run the Volume 2 geometry fixture and evaluate a 140-scenario Volume 3 fault campaign.

**Verification:** the initial 13-test + 5,000-record metadata CI passed. A later 140-scenario fault campaign and the first numeric-feature proxy also ran successfully, but they are not the full renderer-trained experiment. The comprehensive CI for the new 51-test and rendered pipeline is pending; do not promote the new modules to tested/verified until its logs are reviewed.

- Volume 2 addition: `tools/depth_mask_localization.py` estimates a 3D median from simulator point-ID masks and depth, explicitly an oracle-mask baseline rather than RGB segmentation. Rotation matrices are now checked for right-handed orthonormality. Added abstention and transform regression tests.
- Volume 3 addition: `tools/run_grid_safety_campaign.py` couples deterministic 2D A* replanning with dynamic blocked-cell insertion and fail-closed injected faults. It is grid-level simulation only, not a 3D orchard or physical safety validation.
- Test inventory now: 24 existing tests in the tools suite plus 34 tests under `research/three-volume/tests` (58 authored in total). The latest comprehensive CI run must confirm these exact counts and the rendered Volume 1 pipeline.

## Executed CI evidence — 2026-12-28 (run 52333402010)

**59/59 tests passed:** 24 tests in the original tool suite and 35 tests in the three-volume regression suite.

- Shared generator: 5,000 records / 1,000 families; train 3,940, validation 550, test 510; deterministic split/hash audit passed with no errors.
- Volume 1: 800 2D procedural scenes rendered; manifest audit passed; 530 known-class training records; 74 known held-out records; 16 unknown held-out records. Accuracy, coverage and macro-F1 were 1.00 on known test samples; unknown rejection was 13/16 (0.8125). This is a low-fidelity palette task only and is not evidence of biological maturity or field generalization.
- Volume 2: 9×9 pinhole camera fixture yielded five valid target pixels; oracle point-ID mask localization returned the exact [0,0,2] m centre on a symmetric noise-free fixture (0.000 m fixture error); generic two-link DH IK error was 0.0000311 m. These are mathematical code-path checks, not sensor calibration or a real robot reach test.
- Volume 3: standalone fault campaign (140 scenarios) detected 126/126 injected faults; 14 retreat requests included 7 verified successes; 133/140 STOP_HOLD (0.95). Grid campaign (120 scenarios) included 39 dynamic hazards and 55 injected faults; all 55 faults were detected; 20/39 hazard scenarios entered STOP_HOLD (0.5128); grid-path collisions and false-safe decisions were zero; minimum grid clearance was 0.103553 m. These are simulation-relative metrics, not real-world safety evidence.
- A safe-stop metric denominator error was identified in the earlier run, corrected, covered by a new regression test, and rerun successfully. The corrected hazard-conditioned rate is 20/39 for the grid campaign.

Evidence artifact: https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52333402010/artifacts/18065747592 (ZIP SHA-256: `675db612de908d522450820ec0ca5d781d8b7e4aac3f02173096161e63938eaf`).

**Remaining blockers:** full 3D orchard scene graph, non-oracle target localization, product-specific robot geometry and swept-volume collision checking, full dynamic 3D orchard safety simulation, broader baselines/stress tests, family-level confidence intervals, novelty proof, complete references, rights/provenance audits and journal-specific zero-fee verification.

## Dependency security remediation — 2026-12-28

A repository security CI run identified two vulnerable declarations: Pillow 13.0.0 (CVE-2026-137940) and Transformers 5.24.1 (CVE-2026-145808). Remediation applied:
- Removed Pillow from core `requirements.txt` because the current advisory reports no fixed upstream version. Legacy tools importing PIL are documented as blocked until a patched release is available.
- Raised the Transformers minimum to 5.25.0.
- Added `docs/DEPENDENCY_SECURITY_STATUS.md` and `requirements-optional-vision.txt` to document the unresolved optional dependency.
- The updated dependency audit is queued in the current PR checks; do not claim clean until `pip-audit` passes.

## Dependency security scan result — 2026-12-28

The updated core dependency manifest passed CI run [52334458036](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52334458036):
- `pip-audit -r requirements.txt`: no known vulnerabilities found.
- Bandit static analysis: no issues identified.
- Secret-pattern scan: passed.
- CodeQL analysis for Python and GitHub Actions: passed.

Pillow remains excluded from core because the current upstream advisory has no fixed version. Legacy PIL-based preview tools remain blocked; this is an explicit compatibility trade-off, not a claim that those tools were tested without Pillow. A full SBOM, model-weight provenance and origin/licence review remain open.


## Parallel CPU-only continuation — non-oracle Volume 2 baseline

Added `tools/depth_component_localization.py`: a depth-only connected-component baseline using 4-neighbour connectivity and an absolute-plus-relative depth discontinuity threshold. It projects candidate pixels with the existing pinhole intrinsics and reports a robust median XYZ estimate. It does not consume simulator instance IDs, RGB masks, semantic labels or point-cloud ground truth. When multiple components remain after optional depth-range filtering, it returns an explicit ambiguous abstention.

Added `tests/test_depth_component_localization.py` with six tests covering a single component, multiple-component abstention, depth-prior filtering, isolated-pixel rejection, invalid values/settings, and camera-intrinsics validation on empty frames. **Six local CPU tests passed** in the authoring environment. A clean-checkout reproduction and CI execution have not been performed; GitHub Actions were intentionally not triggered to conserve the repository quota.

This is a baseline implementation only. It is not calibrated sensor performance, a learned coconut detector, physical robot localization, or field evidence. It is a new starting point for later noise/occlusion/cluster-merge stress testing and comparison against the oracle-mask upper bound.


## Parallel CPU-only continuation — Volume 1 uncertainty

Added `tools/cluster_bootstrap_metrics.py`, a standard-library-only nonparametric bootstrap that resamples complete procedural scene families rather than individual images. It reports percentile 95% intervals for known-class coverage, covered accuracy, all-sample accuracy and macro-F1 with abstentions penalized. It validates scene-to-family mapping, duplicate scene IDs, unique class names and minimum independent family count; seed and replicate count are explicit.

Added `tests/test_cluster_bootstrap_metrics.py` covering deterministic seeded output, family-map failures, single-family rejection and abstention effects. **Four local CPU tests passed** in the authoring environment. A full-dataset run and clean-checkout reproduction remain pending; no Actions workflow was triggered.

The bootstrap cannot repair a weak or unrealistic synthetic renderer. It quantifies uncertainty only over the synthetic scene families supplied to it and must not be interpreted as real-orchard or biological generalization.


## Parallel CPU-only continuation — Volume 3 compound faults

Added `tools/compound_fault_campaign.py`, which generates deterministic scenarios with 1–4 simultaneous failed supervisor preconditions and periodic stale-state faults, then evaluates them through the timestamp-aware fail-closed supervisor. It records scenario/family IDs, injected fault fields, decision and reason; all rows explicitly state simulation-only and no actuator commands.

Added `tests/test_compound_fault_campaign.py` covering deterministic replay, compound-fault STOP_HOLD behavior, nominal REVIEW_REQUIRED-only behavior, and invalid campaign configuration. **Three local CPU tests passed** in the authoring environment. A clean-checkout reproduction and repository-wide run remain pending; GitHub Actions was not triggered.

This validates only supervisor decision logic over synthetic state records. It does not establish physical hazard detection, dynamic orchard safety, actuator safety, or certification.
