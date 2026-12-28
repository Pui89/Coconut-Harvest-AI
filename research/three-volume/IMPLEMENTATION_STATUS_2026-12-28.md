# Implementation Status — 2026-12-28

**Repository:** `Pui89/Coconut-Harvest-AI`  
**Branch:** `research/synthetic-only-two-coconut-q1-20261228` (created from `research/three-volume-parallel-plan-20261228`)  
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
- promotion-portfolio/MANUSCRIPT_2_DETECTION_COUNTING_TH_EN.md
- promotion-portfolio/MANUSCRIPT_3_SAFETY_PLANNING_RECOVERY_TH_EN.md
- promotion-portfolio/PROMOTION_EVIDENCE_AND_COMPLETENESS_REGISTER.md
- README index updated; Master Completeness Audit expanded.

These are structured manuscript drafts, not completed journal submissions. Experiments/results remain pending. The three original private-repository works are separate historical/source records indexed in promotion-portfolio/ORIGINAL_RESEARCH_REPOSITORIES_TH.md; do not conflate them with C01/C02. Official DOA/OCSC criteria, journal quartiles, fees and promotion eligibility require separate verification.


## Scope correction — two active synthetic-only AI Coconut Q1 targets (2026-12-28)

The governing scope is now recorded in [ACTIVE_12_TOPIC_COCONUT_Q1_ALIGNMENT.md](ACTIVE_12_TOPIC_COCONUT_Q1_ALIGNMENT.md).

- **C01:** C01 / Volume 1 — synthetic-only Automatic Coconut Appearance-Group Classification under Visual Variations, with deterministic simulator labels.
- **C02:** C02 / Volume 2 — synthetic-only Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction. Robot reachability is not the canonical C02 research question.
- These are two Q1-target manuscripts inside the canonical 12-topic programme. Q1 remains a target; journal ranking, scope, indexing and all fees are not yet verified for a final submission route.
- The earlier three-topic real-image set (real-image maturity classification; real-image fruit detection/localization; real-image robotic harvest planning/integration) is CANCELLED and excluded from active scope. It must not be revived by renaming or merging.
- The three original private-repository works and the promotion-portfolio book/manuscripts remain separate historical/source records. Their original methods are not silently converted into synthetic-only work. See the promotion portfolio's original-repository index.
- Volume 3 simulation-only safety/recovery material is preserved but is not one of the two active AI Coconut Q1 manuscripts. It is outside the canonical 12-topic count and is not a replacement for the cancelled real-image topic.
- The complete 12-topic crosswalk is recorded in CANONICAL_12_TOPIC_CROSSWALK.md and must remain aligned with the controlling programme register.

**Current evidence boundary:** the 2D proxy renderer and code utilities do not constitute a calibrated RGB-D dataset, trained model, completed experiment, physical reachability validation, field validation, journal submission or publication. Existing authored tests remain unexecuted unless a separate retained test log proves otherwise.


## Canonical 12-topic parity
The exact Coconut topic IDs/titles are C01 — Automatic Coconut Appearance-Group Classification under Visual Variations and C02 — Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction. The full crosswalk is in CANONICAL_12_TOPIC_CROSSWALK.md. The historical promotion-portfolio fruit detection/counting manuscript is not C02. Volume 3 is technical R&D outside the canonical 12 topics.
