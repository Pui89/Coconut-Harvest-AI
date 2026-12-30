# Three-Volume Manuscript & Publication Readiness Plan

**Review date:** 2026-12-29  
**Status:** All six English/Thai full-text working manuscripts are Draft C and have been harmonized to the current integrated synthetic benchmark evidence. GPT-side documentation pass is complete for the current evidence baseline. This is not a submission approval; all three remain NO-GO for submission.

## 1. Manuscript inventory

| Volume | English manuscript | Thai manuscript | Current manuscript status |
|---|---|---|---|
| 1 | [VOLUME_1_MANUSCRIPT_EN.md](manuscripts/VOLUME_1_MANUSCRIPT_EN.md) | [VOLUME_1_MANUSCRIPT_TH.md](manuscripts/VOLUME_1_MANUSCRIPT_TH.md) | English/Thai Draft C full text; 300-family synthetic pilot; submission NO-GO |
| 2 | [VOLUME_2_MANUSCRIPT_EN.md](manuscripts/VOLUME_2_MANUSCRIPT_EN.md) | [VOLUME_2_MANUSCRIPT_TH.md](manuscripts/VOLUME_2_MANUSCRIPT_TH.md) | English/Thai Draft C full text; depth-only stress pilot; reachability UNKNOWN; submission NO-GO |
| 3 | [VOLUME_3_MANUSCRIPT_EN.md](manuscripts/VOLUME_3_MANUSCRIPT_EN.md) | [VOLUME_3_MANUSCRIPT_TH.md](manuscripts/VOLUME_3_MANUSCRIPT_TH.md) | English/Thai Draft C full text; planner/retreat/fault simulation campaigns; submission NO-GO |

The Thai and English drafts are parallel working texts, not certified translations. Their methods, discussion and evidence boundaries have been harmonized; terminology, references and journal style still require final editorial review.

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

## 6. Publication target screen — dated 2026-12-28; no journal approved

Quartiles below are **SCImago SJR 2025** category results, not a blanket claim of JCR quartile. The category must be matched to the author's promotion criteria and journal record at the actual submission date.

| Journal | SJR 2025 evidence | Scope fit | Published OA APC | Zero-fee subscription route | Current disposition |
|---|---|---|---:|---|---|
| Computers and Electronics in Agriculture | Q1, including Animal Science and Zoology; SJR 2.165 | Strongest agricultural-computing fit for Volume 1; also possible for Vol. 2/3 if technical novelty is substantial | USD 3,680 | Subscription options exist, but the official no-mandatory-author-charge route is not conclusively documented in this audit | POTENTIAL LEAD; Volume 1 currently too low-fidelity for this journal |
| Biosystems Engineering | Q1, including Animal Science and Zoology; SJR 1.299 | Engineering in biological systems; potentially Vol. 2/3 | USD 2,750 | Not conclusively verified | HIGH-RISK LEAD; publisher excludes AI/ML without independent operational validation and models based mainly on assumptions |
| Journal of Field Robotics | Q1 in Control and Systems Engineering and Computer Science Applications; SJR 1.141 | Strong fit for a genuinely novel field-robotics contribution in Vol. 2/3 | USD 3,600 | Wiley page confirms the APC applies when Open Access is selected; exact no-fee subscription policy still needs written/official confirmation | POTENTIAL LEAD only after robot-specific evidence and validation |
| Robotics and Autonomous Systems | Q1 in 2025 across its listed SJR categories; SJR 1.436 | Strong fit for fundamental autonomous robotics methods, particularly Vol. 2/3 | USD 3,050 | Elsevier Journal Finder explicitly lists Subscription: No publishing charge | BEST VERIFIED ZERO-PUBLISHING-CHARGE ROUTE CANDIDATE for Vol. 2/3, but current A*/grid methods are far below its novelty bar |
| International Journal of Robotics Research | Ranking/category and current fee policy not reverified in this review | Only if the contribution becomes fundamental robotics | Not verified | Not verified | UNVERIFIED LEAD |

### Decision rules

- **Volume 1:** CEIA is the most natural agricultural-computing target, but the 64×64 orthographic renderer and simulator-palette classification are preliminary. The 2026 agricultural synthetic-data benchmark already reports high-fidelity procedural generation and systematic real/synthetic comparisons. Our synthetic-only restriction means the paper must not claim sim-to-real transfer. A 2D smoke experiment alone is not Q1-ready.
- **Volume 2:** JFR or RAS are plausible only after a real 3D scene/scene-graph benchmark, calibrated virtual RGB-D, non-oracle localization, a fully specified product-relevant robot model, IK/swept-volume collision validation, baselines and uncertainty analysis. The current generic two-link fixture is not a robot contribution.
- **Volume 3:** RAS is the strongest no-publishing-charge candidate if the work becomes a fundamental safety-aware planning/recovery method. CEIA or Biosystems Engineering would require strong agricultural-system relevance and validation. A 2D A* grid and standalone fault campaign are not enough.
- A no-fee subscription route does not necessarily mean no costs of any kind. Before submission, verify any page, colour, excess-length, data, language-editing, or optional services charges; do not select Open Access if it triggers an unaffordable APC.
- Record the exact journal, article type, SJR/JCR category and year, official APC, subscription policy, mandatory charges, and author instructions as dated evidence. Recheck immediately before submission.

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

## Executed smoke evidence — 2026-12-28

Latest full run: [CI 52333402010](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52333402010). All 59 tests passed (24 tool tests + 35 three-volume tests). Machine-readable evidence is retained in [CI artifact](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52333402010/artifacts/18065747592), SHA-256 `675db612de908d522450820ec0ca5d781d8b7e4aac3f02173096161e63938eaf`.

| Volume | Executed smoke evidence | Interpretation / limits |
|---|---|---|
| 1 | 800 2D procedural scenes; manifest audit passed; 530 train known, 74 held-out known, 16 held-out unknown; known accuracy/coverage/macro-F1 1.00; unknown rejection 13/16 (0.8125) | Toy 64×64 orthographic palette classification only. Perfect score signals a simple task; no biological, real-image or field claim. |
| 2 | Pinhole depth fixture: 5 valid pixels; oracle-mask centre error 0.000 m on a symmetric noise-free fixture; generic 2-link DH IK error 0.0000311 m | Code-path/known-answer check only; no calibrated RGB-D, non-oracle localization, product robot, or physical reach. |
| 3 | Fault campaign 140 scenarios: 126/126 faults detected, 7/14 retreat requests verified, 133/140 STOP_HOLD. Grid campaign 120 scenarios: 39 dynamic hazards, 55/55 faults detected, 20/39 hazard-conditioned STOP_HOLD, zero grid collisions/false-safe, minimum grid clearance 0.103553 m | 2D deterministic simulation only; not physical risk, safety certification, or real orchard performance. |

A safe-stop metric denominator defect in the first grid campaign report was corrected and regression-tested. The corrected rate is 20/39 (0.5128), not the earlier invalid value above 1.0. All tests passed after correction.

**Publication decision remains NO-GO for all three volumes.** Smoke-test outputs do not replace the full scientific experiments, novelty validation, 3D/robot models, independent validation, or journal-specific compliance.


## 10. Draft B full-text revision — 2026-12-29

The three English manuscripts have been revised in parallel as complete narrative working texts. The revision replaces internal “discussion to be written later” prompts with evidence-bounded interpretation, adds the recently implemented evaluation tools to the methods, and states what the current results do and do not establish.

| Volume | Added to the full text | Evidence status |
|---|---|---|
| 1 | Brier score, fixed-bin ECE, reliability bins, selective risk/coverage and family-level uncertainty analysis | Evaluator and focused tests implemented; full held-out prediction calibration results not yet generated |
| 2 | First-order 3D pose covariance propagation; sampled joint-grid workspace estimation; explicit oracle-mask boundary | Utilities and focused tests implemented; no full 3D orchard, product-specific robot or empirical sensor calibration experiment |
| 3 | Time-expanded A* with supplied dynamic occupancy; sampled joint-trajectory capsule/sphere collision screening; guarded retreat interpretation | Utilities and focused tests implemented; no integrated 3D orchard dynamics or continuous collision proof |

The English manuscripts are located at:
- [Volume 1 full text](manuscripts/VOLUME_1_MANUSCRIPT_EN.md)
- [Volume 2 full text](manuscripts/VOLUME_2_MANUSCRIPT_EN.md)
- [Volume 3 full text](manuscripts/VOLUME_3_MANUSCRIPT_EN.md)

The Thai companions were harmonized to Draft B in commit `e361ee66bf2ff157d7597d2a3b086cb7c03e8ed2`. These manuscripts are complete working narratives, not submission-ready papers. Author declarations, journal-specific formatting, final citation verification, complete figures/tables, raw experiment bundles, novelty review and independent reproduction remain open.

## 11. Updated software-test evidence and boundary

Commit `7905f7a1f3d6c99b3bec1456fe980acd1e3e744b` passed the automatically triggered Coconut Research CI on both push and pull-request events: 24 existing tool tests plus 71 three-volume tests, 95/95 per run. This validates the tests executed at that commit, not the scientific hypotheses or manuscript claims. Commit `cab4ef2e22947a47d7e2fab2d1700828256fb0b3` subsequently corrected a root README integrity link; its complete repository-wide CI result must be checked independently.

**Publication decision remains NO-GO for all three volumes.** Do not submit these Draft B texts as if their smoke-test results were full benchmark studies.


## 12. Expanded literature review and GPT-side pilot diagnostics — 2026-12-29

The dated literature register and all six manuscript related-work sections now include coconut maturity classification, occlusion-aware multi-class coconut detection, coconut climbing robot design, the harvesting perception-to-actionability review, dynamic-geometry agricultural control, and fruit-harvester fault recovery. The review explicitly removes any unsupported “first” claims for coconut maturity classification, cluster detection, picking-point localization, generic RGB-D planning, dynamic collision checking or generic recovery.

GPT-side CPU-only diagnostics were also executed in parallel:
- V1: 1,000 scenes / 200 families, oracle fruit instance-mask features, kNN k=15 and validation-derived distance/vote thresholds; 92.9% known coverage, 78.8% accepted accuracy, macro-F1 with abstention penalty 0.771, 100% unknown rejection on 28 held-out test families. This is an upper-bound synthetic classification pilot, not non-oracle detection or field evidence.
- V2: depth-only point-cloud proposals on the current point-splat renderer gave low precision/recall (nominal 0.305/0.460; stress 0.179/0.490 in 100-scene diagnostic runs). The pipeline needs redesign; no target localization or robot reachability claim is supported.
- V3: the 500-scenario generic two-link dynamic-retreat pilot and eight fail-closed tests are documented above; no product robot or physical validation is present.

These are diagnostic pilots, not confirmatory manuscript results. Do not promote them into final Results sections until the exact experiment runners, raw outputs and hashes are committed and a clean-checkout reproduction is completed. The literature review remains focused rather than systematic; Scopus/Web of Science/IEEE Xplore/CAB Abstracts searches and inclusion/exclusion records remain required.


## Final documentation closeout — 2026-12-29

The GPT-authored documentation pass for the current evidence baseline is complete. The six full-text manuscripts, three volume protocols (EN/TH), experiment preregistration/evaluation matrix, shared synthetic-data contract, renderer documentation, literature/novelty register, journal zero-cost screening policy, figures, research README and master audit are linked in the [Documentation Completion Register](DOCUMENTATION_COMPLETION_REGISTER.md).

Latest current-head evidence: [Research CI run 52487767811](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52487767811), [artifact 18129828513](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52487767811/artifacts/18129828513), SHA-256 `c4a25f6eb7a662ce8ae9bc6051acdd6584481faba34e74dbd96f1c025330d2f3`; 134/134 research regression tests passed and integrated evidence-generation steps completed. The full PR workflow set also passed.

**No further GPT-only document formatting or status-synchronization task is currently open for this evidence snapshot.** New numerical results, independent reproduction, physical validation, exhaustive systematic review, complete publisher/Crossref audit, journal selection, and author-confirmed declarations are substantive external gates. Accordingly, all three papers remain **NO-GO for submission**.


## 2026-12-29 journal positioning update

A candidate matrix is now maintained in [JOURNAL_POSITIONING_AND_TARGET_MATRIX.md](JOURNAL_POSITIONING_AND_TARGET_MATRIX.md). Candidates include Smart Agricultural Technology / Computers and Electronics in Agriculture for V1, Robotics and Autonomous Systems / Computers and Electronics in Agriculture for V2, and Safety Science / Robotics and Autonomous Systems for V3. Q1 labels refer to SCImago SJR 2025 categories, not a guaranteed JCR quartile. Subscription publication may avoid author APCs at selected Elsevier journals; Smart Agricultural Technology is fully open access and lists an APC. No journal has been selected and all three remain NO-GO.

## 11. International journal full-text revision — 2026-12-31

This dated update supersedes earlier manuscript-length and method-status notes above where they conflict.

The three English manuscripts have now been restructured as journal-neutral full-text working papers. Their Methods sections describe the actual executed synthetic campaigns; Results, Discussion, Limitations and Conclusions have been aligned to the recorded evidence. The current English titles and paper-specific gaps are maintained in [INTERNATIONAL_JOURNAL_SUBMISSION_GAP_REGISTER.md](INTERNATIONAL_JOURNAL_SUBMISSION_GAP_REGISTER.md).

Important corrections to earlier planning notes:
- Volume 1 now has an executed 3D point-splat synthetic appearance pilot with 300 families / 1,500 scenes; the older 64×64 orthographic renderer is not the experiment underlying the current headline classification results.
- Volume 2 now has an executed depth-component localization stress campaign and first-order uncertainty analysis. Product-specific reachability remains UNKNOWN and was not computed.
- Volume 3 now has executed dynamic-grid, generic-arm retreat and compound-fault software campaigns. The planner's exact future-occupancy input is oracle information; the retreat reference is sampled; no physical safety validation exists.
- Six linked SVG figures are present in the repository. Their raw-output lineage and cryptographic checksums remain NOT VERIFIED.
- The English manuscripts are journal-neutral; no target journal or journal-specific template has been approved. The Thai companion drafts have not yet been fully harmonized to every latest English revision.

**Submission decision remains NO-GO** until the paper-specific experiments, independent reproduction, provenance, final references, figure lineage, author declarations, target-journal scope and zero-cost publication route are verified.
