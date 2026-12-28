# Three-Volume Manuscript & Publication Readiness Plan

**Review date:** 2026-12-28  
**Status:** Six working manuscript drafts created (three English, three Thai). This is not a submission approval. Results and core simulation implementations remain incomplete.

## 1. Manuscript inventory

| Volume | English manuscript | Thai manuscript | Current manuscript status |
|---|---|---|---|
| 1 | [VOLUME_1_MANUSCRIPT_EN.md](manuscripts/VOLUME_1_MANUSCRIPT_EN.md) | [VOLUME_1_MANUSCRIPT_TH.md](manuscripts/VOLUME_1_MANUSCRIPT_TH.md) | Draft A; introduction/methods drafted; results pending |
| 2 | [VOLUME_2_MANUSCRIPT_EN.md](manuscripts/VOLUME_2_MANUSCRIPT_EN.md) | [VOLUME_2_MANUSCRIPT_TH.md](manuscripts/VOLUME_2_MANUSCRIPT_TH.md) | Draft A; introduction/methods drafted; 3D implementation/results pending |
| 3 | [VOLUME_3_MANUSCRIPT_EN.md](manuscripts/VOLUME_3_MANUSCRIPT_EN.md) | [VOLUME_3_MANUSCRIPT_TH.md](manuscripts/VOLUME_3_MANUSCRIPT_TH.md) | Draft A; introduction/methods drafted; planner/fault simulation/results pending |

The Thai and English drafts are parallel working texts, not certified translations. Scientific terms and final journal style must be harmonized during the next revision.

## 2. Publication-readiness decision

**Current decision for all three manuscripts: NO-GO FOR SUBMISSION.**

A full journal article requires executed experiments, complete results, a verified novelty contribution, a current related-work review, complete references, reproducible code/data, and journal-specific compliance. Drafting prose cannot replace missing scientific evidence.

## 3. Cross-volume separation and anti-overlap

| Volume | Primary research object | Main outputs | Explicit exclusions |
|---|---|---|---|
| 1 | Visible appearance classification | Appearance labels, RGB images/masks, classifier predictions, uncertainty/abstention | Botanical maturity, internal quality, harvest readiness, 3D reachability |
| 2 | 3D target localization and robot-specific reachability | Coordinate-frame truth, RGB-D/point-cloud estimates, kinematic/collision feasibility, false-safe audit | Appearance-stage classification as the main contribution; physical reach claims without hardware validation |
| 3 | Safety-aware task planning and fault recovery | Hazard scenarios, safety-state transitions, stop/recovery traces, safety metrics | Repeating Volume 2 localization or claiming physical safety certification |

A claim-to-volume map must be maintained. Shared generator infrastructure is a common method, not a separate scientific result to be counted three times. Each manuscript must have a distinct primary research question, independent evaluation protocol, and non-overlapping headline contribution.

## 4. Novelty assessment — preliminary and critical

### Volume 1
- Existing agricultural synthetic-data work already includes procedural crop scenes, automatically generated labels, domain randomization, and comparisons against real images.
- A 2026 agricultural computer-vision benchmark reports multiple datasets and a multi-task benchmark across real and simulated domains. This raises the novelty bar substantially.
- A simple four-colour palette classifier or low-resolution 2D toy renderer is not enough for a strong Q1 contribution.
- Required novelty gate: a materially new coconut-specific, parameter-grounded scene/appearance model or a rigorously defined uncertainty/benchmark method; realistic 3D rendering; defensible held-out evaluation; and, if claims extend beyond the simulator, separately rights-cleared validation evidence.
- Current status: **NOVELTY NOT ESTABLISHED / HIGH RISK**.

### Volume 2
- Prior work already addresses RGB-D fruit localization, geometry-aware grasp estimation, collision-aware workspace modelling, and reachability/inverse-reachability maps for harvesting robots.
- Therefore, “a reachability map for coconut harvesting” alone is not a defensible novelty claim.
- Required novelty gate: a reproducible scene-graph ground-truth benchmark with a rigorously specified coordinate/calibration contract, uncertainty and invalid-depth semantics, robot-specific collision/clearance feasibility, and independently audited false-safe/unknown behaviour; compare directly with existing methods.
- Current status: **NOVELTY NOT ESTABLISHED / HIGH RISK**. The 3D camera and robot kinematics/collision pipeline are not yet implemented.

### Volume 3
- Fail-safe principles and agricultural machinery safety standards are established; the state machine alone is not novel.
- Required novelty gate: a reproducible fault-injection benchmark and measurable recovery protocol with independently checked retreat feasibility, compound faults, dynamic hazards, false-safe analysis, and clear comparison against baseline planners. Claims must remain simulation-bounded.
- Current status: **NOVELTY NOT ESTABLISHED / HIGH RISK**. Integrated planner, hazard simulator, and executed fault campaign are missing.

## 5. Technical implementation and evidence blockers

| Workstream | Existing state from repository inspection | Required next evidence |
|---|---|---|
| Shared metadata generator | Implemented; test execution not evidenced | Determinism test logs, schema validation, valid split counts |
| Synthetic-truth normalizer | Implemented | Unit tests and adversarial test logs |
| Split leakage auditor | Implemented | Run against generated dataset; fix any findings; archive report |
| Toy renderer | Implemented; 2D orthographic proxy only | Integrity test logs; do not present as calibrated RGB-D |
| Volume 1 evaluator | Classification metrics utility exists | Baselines, training runs, held-out predictions, uncertainty and stress-slice results |
| Volume 2 3D pipeline | Localization/reachability log evaluator added; no verified 3D camera/point-cloud/robot solver | 3D sensor model, localization estimator, named robot model, IK/collision solver and executed tests |
| Volume 3 safety supervisor | Boolean gate extended with timestamp-aware fail-closed assessment; safety/recovery metrics evaluator added | Integrated planner, hazard model, fault injection, recovery tests and raw logs |
| End-to-end reproduction | Not evidenced | Clean-checkout run with pinned commit/environment |
| Provenance and licensing | Not complete | Asset/dependency register, licence evidence, origin/control audit, SHA-256 |
| Statistics | Not complete | Predeclared analysis, family-level uncertainty intervals, raw outputs |

## 6. Publication target screen — no journal approved

### Computers and Electronics in Agriculture
- Scope includes AI, sensors, machine vision, robotics, and simulation modelling in agriculture.
- Its publisher guidance emphasizes substantial novelty and says applying existing technology to a crop for the first time is not sufficient. It also describes previously published datasets as preliminary and calls for rigorous datasets collected by authors under controlled conditions.
- SCImago search result reports **SJR 2025 Q1 in Animal Science and Zoology**; quartile must always be recorded by exact category and year.
- Open-access APC is listed as USD 3,680 on the publisher page. A traditional/subscription no-fee route and all mandatory charges have **not** yet been conclusively verified.
- Disposition: **POTENTIAL Q1 LEAD ONLY; not approved**. Volume 1 in its current synthetic-only form is a weak fit; Volumes 2/3 need much stronger technical novelty and experiments.

### Biosystems Engineering
- Scope is engineering and physical sciences applied to biological systems.
- Publisher guidance states that AI/ML/DL applications without independent operational validation and/or analysis of impact on the biological application, and non-validated models based primarily on assumptions, are not suitable.
- SCImago 2025 Q1 lead requires exact category verification at submission. Publisher page lists an open-access APC; no-fee traditional route still needs confirmation.
- Disposition: **POTENTIAL Q1 LEAD ONLY; currently blocked by validation and fee gates**.

### The International Journal of Robotics Research
- Prior screening identified a potentially no-mandatory-fee route, but current journal ranking/category, exact fit, and official fee policy have not been reverified in this review.
- Disposition: **UNVERIFIED LEAD** for Volumes 2/3 only if the robotics contribution becomes fundamental rather than crop-application-only.

No Q1/Q2/Q3 status, zero-cost route, acceptance probability, or publication date is guaranteed. Do not submit until current indexing, category, fee, scope, article type, and publisher policies are archived as dated evidence.

## 7. Submission package required for each volume

- [ ] Final English manuscript and author-approved Thai companion text.
- [ ] Journal-specific title page, abstract, keywords, highlights, and cover letter.
- [ ] Graphical abstract only if required and supported by actual results.
- [ ] Final figures and tables generated from retained experiment outputs.
- [ ] Supplementary methods, parameter files, and raw logs.
- [ ] Code and data availability statement matching the actual release.
- [ ] Ethics, funding, conflict, authorship, and AI-use declarations confirmed by the real author(s).
- [ ] Complete DOI-verified references and similarity/overlap audit.
- [ ] Claim-to-evidence traceability matrix.
- [ ] Software, asset, data rights, dependency origin/control, and SHA-256 audits.
- [ ] Journal ranking, category, fee, indexing, and author-instruction audit dated at submission.
- [ ] Final clean-checkout reproduction and signed release checklist.

## 8. Execution order — parallel workstreams

1. **WS-A Shared data and provenance:** repair/validate schema, deterministic generator, family splits, provenance, dependency licensing/origin.
2. **WS-B Volume 1:** upgrade appearance parameterization and rendering; execute baselines, unknown handling, robustness and statistical evaluation.
3. **WS-C Volume 2:** implement 3D geometry/camera/point-cloud pipeline and robot-specific IK/collision/clearance feasibility.
4. **WS-D Volume 3:** implement deterministic hazard scenarios, path planning, fault injection, fail-closed supervisor and guarded recovery.
5. **WS-E Scientific writing:** expand literature review, verify novelty, update manuscripts only from actual outputs, create figures/tables and references.
6. **WS-F Reproducibility/publication:** tests, clean rerun, claim audit, journal/fee checks and final submission package.

Independent workstreams can progress in parallel, but final manuscript claims must wait for their evidence gates. Do not turn a planned experiment into a reported result.

## 9. Final release rule

A volume can be marked **submission-ready** only when every mandatory scientific, technical, rights, provenance, reproducibility, novelty, journal, and author-approval gate has evidence. If a gate cannot be satisfied under the free/local-first constraints, record the blocker and revise the target or scope; never fabricate evidence.
