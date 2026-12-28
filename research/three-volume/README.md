# Coconut Harvest AI — Three-Volume Research Programme

**Status:** programme architecture and protocols; not completed manuscripts, experimental results, journal submissions, or accepted publications.  
**Branch:** `research/three-volume-parallel-plan-20261228`  
**Research mode:** CPU-first, local-first, free-only, simulation-first, synthetic data with deterministic simulator ground truth.

## Three independent research volumes

| Volume | Proposed English title | Core research question | Primary evidence |
|---|---|---|---|
| 1 | **Synthetic-Data-Driven Coconut Appearance-Stage Classification with Deterministic Ground-Truth Generation** | Can controlled synthetic visual scenes support reproducible appearance-stage classification, uncertainty handling, and robustness analysis? | Scene parameters, render metadata, masks/boxes, deterministic visual labels, held-out scene/source tests |
| 2 | **Deterministic 3D Ground-Truth Generation for Coconut-Bunch Localization and Robotic Harvest Reachability Assessment** | Can a reproducible synthetic orchard benchmark quantify 3D localization error and distinguish target visibility from mechanically feasible reachability? | Camera/depth calibration, 3D coordinates, uncertainty, robot workspace, collision and reachability truth |
| 3 | **Safety-Aware Robotic Coconut Harvest Planning and Recovery in Synthetic Orchard Environments** | Can fail-closed planning and recovery policies reject unsafe or infeasible harvest proposals and recover safely in simulation? | Hazard scenarios, collision/clearance truth, state transitions, fault injection, recovery outcomes and logs |

The volumes share a simulator, schema, provenance and test infrastructure, but each has separate hypotheses, splits, baselines, metrics, figures and conclusions. Do not recycle the same headline result as three contributions. Cross-volume shared infrastructure must be cited and described transparently.

## Non-negotiable research rules

1. **No fabricated results.** Planned, generated, executed, evaluated, independently verified and externally validated are different states.
2. **Synthetic truth is simulator truth only.** It can establish exact scene geometry and simulator state, not biological maturity, real-orchard generalization, crop quality, or physical harvesting performance.
3. **Automated labels only.** Generate labels deterministically from known simulator parameters and geometry. No human image annotation, manual correction, expert-assigned image labels, or pseudo-labels presented as ground truth.
4. **Abstain safely.** Unknown, ambiguous, invalid, out-of-distribution or low-evidence cases remain `UNKNOWN` / `NOT_EVALUABLE`; never force a class.
5. **Rights and provenance gate.** Synthetic assets, software, fonts, textures, code, model weights and all external data must have documented origin, licence, permitted commercial/derivative use and SHA-256. Unclear or incompatible rights block use.
6. **Zero-China-origin / zero-China-control (ZCOR-6).** Exclude China-origin or China-controlled models, weights, software services, compute, cloud, hardware, sensors, parts, materials, suppliers, factories and critical dependencies. Any unresolved origin/control is a rejection, not a pending candidate.
7. **Free-only.** No paid API, cloud, GPU, dataset, software, service, subscription, journal fast-track or publication service. Use local CPU-first tools and only genuinely free journal routes.
8. **No Kaggle.** No Kaggle datasets, notebooks or compute.
9. **No unsafe actuation.** This research programme is simulation and decision-support only. No direct actuator commands, harvest authorization or claim of a certified safety controller.
10. **No premature publication claim.** Q1/Q2/Q3 status, indexing, fees and journal scope must be rechecked against official sources at the time of submission.

## Repository starting point

This programme extends rather than replaces existing material:
- `docs/PUI89_COCONUT_MATURITY_MODEL_V0.2.md` — appearance-only C01 boundary and existing baseline.
- `docs/COCONUT_MATURITY_LOCATION_HARVEST_REQUIREMENTS.md` — detection/location/reachability decision requirements.
- `docs/RESEARCH_EVIDENCE_MATRIX.md` and `docs/RESEARCH_EVIDENCE_CHECKLIST.md` — evidence/claim controls.
- `docs/COCONUT_STAGE_ROADMAP.md`, `docs/PUI89_BENCHMARK.md` and engineering docs — existing engineering groundwork.

These are not proof that all experiments have run. The C01 model document explicitly says real-image training is not run and real-image accuracy is not measured.

## Control documents

- [Master Completeness & Evidence Audit](MASTER_COMPLETENESS_AUDIT.md) — item-by-item audit for governance, data, experiments, code, publication and final release.
- [Journal Screening & Zero-Cost Publication Policy](JOURNAL_SCREENING_ZERO_COST_POLICY.md) — exact ranking, indexing, fee and review-speed verification gates.
- [Volume 1 Protocol](VOLUME_1_PROTOCOL.md)
- [Volume 2 Protocol](VOLUME_2_PROTOCOL.md)
- [Volume 3 Protocol](VOLUME_3_PROTOCOL.md)
- [Research Evidence Checklist](../../docs/RESEARCH_EVIDENCE_CHECKLIST.md) — aligned to deterministic simulator truth; no human image annotation or manual label correction.

## Current implementation and run instructions

- [Implementation status and blockers](IMPLEMENTATION_STATUS_2026-12-28.md)
- [Shared synthetic-data contract](common/SYNTHETIC_DATA_CONTRACT.md)
- [Dataset manifest JSON Schema](common/dataset_manifest.schema.json)
- [Deterministic scene metadata generator](tools/generate_scene_records.py)\n- [Procedural RGB/depth/instance-mask toy renderer](tools/render_procedural_scenes.py)\n- [Rendered bundle integrity auditor](tools/audit_render_manifest.py)\n- [Renderer scope and limitations](PROCEDURAL_RENDERER.md)
- [Dataset split / integrity auditor](tools/audit_dataset_splits.py)
- [Classification metrics evaluator](tools/evaluate_classification.py)
- [3D localization and reachability evaluator](tools/evaluate_3d_reachability.py)
- [Safety and recovery run evaluator](tools/evaluate_safety_runs.py)
- [Fail-closed simulation safety supervisor](tools/safety_supervisor.py)
- [Research utility tests](tools/test_research_tools.py)
- [Integrated experiment execution plan](EXPERIMENT_EXECUTION_PLAN.md)

Run from `research/three-volume/tools` with local Python (standard library only):

```bash
python -m unittest -v test_research_tools.py test_synthetic_truth.py test_procedural_renderer.py test_render_manifest_audit.py
python generate_scene_records.py --count 1000 --seed 20261228 --output ../data/scene_records.jsonl
python audit_dataset_splits.py ../data/scene_records.jsonl --report ../data/split_audit.json\npython render_procedural_scenes.py ../data/scene_records.jsonl --output-dir ../data/rendered\npython audit_render_manifest.py ../data/rendered/render_manifest.json --report ../data/rendered/render_audit.json
```

The metadata generator creates scene records; the separate toy renderer creates low-resolution 2D proxy RGB, depth and fruit masks. These are not calibrated RGB-D data, physically based scenes, or evidence of model performance. The 24 tests are authored but have not yet been run in a clean checkout.

## Workstreams (parallel)

- **WS-A — Common infrastructure:** scene schema, deterministic seed policy, provenance, manifest, split/leakage audit, run registry, reproducibility.
- **WS-B — Volume 1:** visual appearance classes, renderer domain randomization, deterministic visual labels, classification/abstention benchmark.
- **WS-C — Volume 2:** coordinate frames, camera calibration, depth/point-cloud truth, 3D localization, kinematics/workspace, reachability and collision benchmark.
- **WS-D — Volume 3:** hazard taxonomy, fail-closed decision logic, path planning, collision margins, fault injection, safe recovery state machine.
- **WS-E — Publication:** novelty map, related-work review, journal scope/index/fee audit, manuscript templates, ethics and reporting checklists.
- **WS-F — QA:** tests, code/data audit, reproducibility rerun, claims audit and final completeness gate.

Parallel work may share schemas and code only through versioned interfaces. Freeze common interfaces before comparing final results.

## Publication strategy

Aim first for a genuinely suitable Q1 journal with a verified no-fee subscription/traditional route; consider Q2 then Q3 if fit is better or review strategy requires it. Do not equate “free to publish” with “Q1 indexed.” Do not choose a journal solely because it advertises rapid decisions. Recheck the exact subject category, ranking year, Scopus Sources / SCImago or JCR status, publisher fee policy, optional OA charges, page/colour charges, licence and scope immediately before submission.

Candidate routes to investigate (not confirmed target selections):
- SAGE subscription journals such as *The International Journal of Robotics Research* (official author instructions state no fee to submit or publish; extremely high novelty/scope bar): https://journals.sagepub.com/author-instructions/ijr
- *Outlook on Agriculture* (SAGE author guidance states no fee to submit or publish; assess subject fit and current quartile): https://journals.sagepub.com/
- *SALAGA Journal* advertises no submission fee/APC and a 4–6 week estimated first decision, but its Q1/Q2/Q3 indexing/rank must be independently verified before it can satisfy the ranking requirement: https://agritech.unhas.ac.id/ojs/index.php/salaga/
- *Digital Agriculture* states no publication fee for 2026; this does not establish a free route for 2027 or any Q ranking: https://www.pivotscipub.com/da/about

A no-fee journal without verified Q1–Q3 status is only a fallback venue, not a qualifying ranked target. A ranked journal with mandatory charges is excluded under the user's zero-cost constraint. No acceptance or review-speed guarantee is possible.

## Completion definition

A volume is **submission-ready** only after the manuscript, novelty and citation audit, complete methods, executable code, data/provenance manifests, frozen splits, executed tests, raw run logs, independent rerun, limitations, figures/tables, journal formatting and final checklist are all present and reviewed. It is **submitted** only with a submission receipt; **accepted** only with the editor's decision; **published** only with the final article/DOI evidence.


## Bilingual academic book and promotion portfolio

- [Integrated Thai-English three-study book draft](promotion-portfolio/BOOK_TH_EN_MASTER_DRAFT.md)
- [Journal manuscript 1 — appearance classification](promotion-portfolio/MANUSCRIPT_1_APPEARANCE_CLASSIFICATION_TH_EN.md)
- [Journal manuscript 2 — 3D localization and reachability](promotion-portfolio/MANUSCRIPT_2_3D_LOCALIZATION_REACHABILITY_TH_EN.md)
- [Journal manuscript 3 — safety-aware planning and recovery](promotion-portfolio/MANUSCRIPT_3_SAFETY_PLANNING_RECOVERY_TH_EN.md)
- [Special-professional promotion evidence register](promotion-portfolio/PROMOTION_EVIDENCE_AND_COMPLETENESS_REGISTER.md)

These are structured bilingual drafts, not completed experimental papers or proof of promotion eligibility. See the promotion register for official-evidence requirements and separation of Department duties from independent PUI89 work.
