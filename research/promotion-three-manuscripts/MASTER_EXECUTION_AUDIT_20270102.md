# MASTER EXECUTION AUDIT — Promotion Research Works 01–03
**Audit update:** 2 January 2027  
**Repository:** `Pui89/Coconut-Harvest-AI`  
**Branch:** `promotion/coconut-three-manuscripts-20270102`  
**Audited implementation snapshot:** `404f02ce9a5fa971cb554d4741b4a8f58e9765bf`  
**Scope lock:** exactly the three promotion works. No edits to PUI89-Research Q1 (12 topics) or the separate PSP-C03 journal track.

## 1. Executive result

**Overall release: NOT READY TO SUBMIT.** All work that can be completed from repository content and retained artifacts has been advanced: three Thai and three English working manuscripts; three experiment-protocol crosswalks; three DOA work-summary drafts; one conceptual proposal; public-disclosure synopsis drafts aligned to OCSC ว 3/2569; 33 reference entries checked; independent raw-output and bootstrap reanalysis; a non-oracle 2D segmentation baseline; an illustrative reference-arm reachability benchmark; an observable dynamic-hazard prediction benchmark; raw/machine-readable outputs; reproducible scripts; and CI unit tests.

External records, signatures, actual contribution percentages, rights/permissions, human editorial review and physical/field validation cannot be invented. The final package remains explicitly not ready for submission.

## 2. Scope integrity

| Check | Result | Evidence |
|---|---|---|
| Three separate promotion works retained | PASS | Three Thai and three English manuscripts |
| Work IDs/titles/objectives preserved | PASS | Manuscript headers and README |
| PSP-C01/C02 remain withdrawn from journal plan | PASS — scope control | Separate journal-plan files unchanged |
| PSP-C03 remains retained in its own journal track | PASS — scope control | No PSP-C03 publication-plan changes |
| PUI89-Research Q1 12 topics | OUT OF SCOPE / NOT MODIFIED | No writes to Pui89/PUI89-Research |
| Cross-project evidence substitution | PASS — scope control | Separate promotion protocols/evidence matrix |

## 3. Deliverables completed

| Deliverable | State | Location |
|---|---|---|
| Three Thai research manuscripts | Full-length working drafts with added protocol/disclosure/appendix sections | `01_...TH.md` to `03_...TH.md` |
| Three English manuscripts | Full translation working drafts; human technical/language review pending | `01_...EN.md` to `03_...EN.md` |
| Three experiment protocols | Existing preregistration/amendment crosswalks plus clearly separated supplemental runs | `PROTOCOL_COCONUT_PROMOTION_01/02/03.md` |
| Three DOA work summaries | Eleven-element structured drafts; personal fields blank | `DOA_WORK_SUMMARY_01/02/03_TH.md` |
| Separate conceptual proposal | Draft; not represented as approved agency work | `CONCEPTUAL_PROPOSAL_DOA_WORK_IMPROVEMENT_TH.md` |
| Public-disclosure synopses | Three work outlines and one proposal outline aligned to ว 3/2569 | `DOA_PUBLIC_DISCLOSURE_SYNOPSIS_TH.md` |
| Official promotion dossier | Eligibility, position mapping, current public criteria, forms, external actions and submission checklist | `OFFICIAL_PROMOTION_DOSSIER_TH.md` |
| Claim/evidence matrix | Updated through supplementary experiments and official rules | `CLAIM_TO_EVIDENCE_AND_COMPLETION_MATRIX_20270102.md` |
| Raw artifact reanalysis | Report, JSON and script | `RAW_ARTIFACT_REANALYSIS_20270102.md/.json`, `tools/reanalyze_coconut_ci_artifact.py` |
| Statistical reanalysis | Independent reproduction of stored bootstrap intervals and exploratory paired sensitivity | `STATISTICAL_REANALYSIS_20270102.md/.json`, `tools/reanalyze_cluster_uncertainty.py` |
| Work 01 non-oracle baseline | RGB-only segmentation on separate 800-image 2D toy-render audit | `NON_ORACLE_2D_RENDER_AUDIT_20270102.md/.json` |
| Work 02 reference robot model | Explicit illustrative model, IK/workspace/collision benchmark, raw result | `REFERENCE_ROBOT_BENCHMARK_*` |
| Work 03 observable hazard prediction | Constant-velocity prediction + validation-selected uncertainty inflation; raw held-out scenario logs | `DYNAMIC_HAZARD_PREDICTION_BENCHMARK_20270102.md`, `DYNAMIC_HAZARD_PREDICTION_RESULTS_20270102.json` |
| Reference verification | 33 references checked against publisher/official records; Ward citation corrected | `REFERENCE_VERIFICATION_REGISTER_20270102.md` |
| Regression tests for supplemental benchmarks | Two deterministic unit tests added and run in CI | `tests/test_benchmarks.py` |
| Figure links | Corrected in all six manuscripts | Six manuscript files |
| Master index | Links all deliverables | `README.md` |

## 4. Existing integrated CI evidence

- Coconut Research CI run: https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52820934589
- Run head SHA: `0c7dd505fb6a7ac3f5e90d6782855ea86c175853`
- Integrated source commit recorded inside artifact: `567a4e1b8f269dfa977e555997c99b4413ae85e1` (merge commit; second parent is the run head SHA).
- Artifact ID: `18270791114`
- ZIP SHA-256: `a6563617092098646e0dbe01a428caed2c168e630690640c17061267d3a22b22`
- Existing protocol amendment reports 140/140 tests (24 standard-library + 116 three-volume) and 12/12 PR checks successful.

### 4.1 Recomputed primary metrics
- V1 RGB moments: 172 known + 43 unknown held-out records; coverage 0.8198; accepted-known accuracy 0.6383; unknown rejection 0.6279; unknown false acceptance 0.3721 (16/43); macro-F1 0.5755.
- V2 nominal: TP/FP/FN 49/135/7; precision 0.2663; recall 0.8750; F1 0.4083; mean centre error 0.1519 m; p95 0.2414 m.
- V2 stress: TP/FP/FN 50/280/6; precision 0.1515; recall 0.8929; F1 0.2591; mean centre error 0.1524 m; p95 0.2405 m.
- V3 original dynamic grid: static A* collision 74/200 (0.370); time-expanded variants 0/200 with known future occupancy.
- V3 original dynamic retreat: 252 sampled retreats verified; 248 STOP_HOLD; 173 dense-reference collision scenarios; 75 conservative stops; zero false-safe against sampled reference.
- V3 compound fault: 500/500 STOP_HOLD; 1,400 fault events; no actuator-command scenarios.

### 4.2 Reproduced statistical intervals
A separate standard-library implementation reproduced all stored family-cluster confidence intervals to 1e-12:
- V1: three feature-ablation macro-F1 intervals (500 family-bootstrap replicates each).
- V2: nominal and stress precision, recall, F1 and mean centre-error intervals (500 replicates each).
- V3: static A*, time-expanded with wait and without wait collision-rate intervals (2,000 replicates each).
- Exploratory paired V1 feature differences include zero; no clear best feature set. V2 nominal-minus-stress precision/F1 differences are positive, while recall difference interval includes zero. These analyses are exploratory and not multiplicity-adjusted.
- V3 exact paired McNemar comparison: 74 discordant static-only collisions, zero reverse discordance; two-sided exact p = 1.0588e-22, conditioned on oracle future occupancy.
- Zero false-safe events in 500 synthetic retreat scenarios gives a one-sided exact 95% upper bound of 0.005974 within that simulator campaign only.

These checks reproduce calculations from stored records; they do not regenerate scenes or rerun the original classifier/planner.

## 5. Supplementary experiments implemented

### 5.1 Work 01 — non-oracle 2D segmentation
Separate 800-image 2D toy-render audit, family-disjoint split 635/85/80 images (127/17/16 families). A diagonal Gaussian RGB pixel model with 8-connected components used masks only for training/evaluation; inference received RGB only. Validation selected threshold 8 and minimum component area 4. Test object detection was 80 TP, 0 FP, 0 FN; pixel IoU 0.825. This perfect object score reveals an overly separable toy renderer. It is not the 3D integrated V1 dataset and does not remove the primary V1 oracle-ROI limitation.

### 5.2 Work 02 — illustrative reference-arm model
A fixed-base 3-DOF reference model was declared (links 1.40 m + 1.00 m + 0.25 m tool, yaw ±90°, shoulder −20° to 110°, elbow 5° to 145°, base height 1.20 m, assumed base 90 kg/CoG, four outriggers, tool 3 kg and payload 2 kg). Torque, tipping and soil bearing are not modelled. Workspace: 392 configurations, 390 collision-free, 367 0.1 m voxels. Synthetic target grid: 59 reachable within the model, 41 UNKNOWN, zero proven unreachable. This is not product reachability and is not tied directly to V2 target coordinates. Product-specific reachability remains UNKNOWN.

### 5.3 Work 03 — observable dynamic-hazard prediction
Separate 20×20 grid benchmark; predictor receives two observations, extrapolates constant velocity and uses uncertainty inflation selected on family-disjoint validation (radius 2 cells). Fifty families/four motion patterns; 10 validation families/40 scenarios, 40 held-out test families/160 scenarios. Test: static A* 88/160 collisions (0.550; Wilson 95% 0.473–0.625; mean path 17); predicted time-expanded A* 0/160 (Wilson 95% 0–0.023; exact one-sided upper bound 0.01855; mean path 22); oracle 0/160 (mean path 17.55). Prediction RMSE 6.59 cells, max 19. Minimal synthetic grid only; oracle receives true future occupancy; no sensor noise, occlusion, robot dynamics, braking or physical validation.

## 6. Reference integrity

All 33 bibliography entries were matched to publisher pages, official ISO records, PubMed/ASABE or authoritative institutional records. Ward & Moghadam (2020) citation was completed as *Computer Vision and Image Understanding, 197–198*, article 103009. Hu et al.'s DOI year segment differs from its 2026 publication year; the manuscript uses 2026. ISO 12100:2010 should be rechecked immediately before submission because a revision is in development.

**Gate outcome:** reference identity and major metadata PASS with recorded corrections; claim-to-reference interpretation and final style review still need human editorial review.

## 7. Official promotion criteria and DOA updates

Official sources reviewed:
- OCSC Circular ว 5/2567: https://ops.mhesi.go.th/th/personnel-services/personnel-evaluation/item/10455-11-2567
- OCSC Circular ว 3/2569 (20 February 2026) on title, outline/synopsis and public disclosure: https://www.ocsc.go.th/?p=117067&post_type=laws
- OCSC ว 3/2569 PDF: https://www.ocsc.go.th/wp-content/uploads/2026/02/w3-2569.pdf
- DOA HR announcements, including 6 July 2026 guidance on titles/outlines/public disclosure: https://www.doa.go.th/human/?page_id=12613
- DOA public disclosure page for selected-person title/outline/contribution: https://www.doa.go.th/human/?page_id=13749
- DOA internal rules dated 23 July 2024: https://www.doa.go.th/human/?p=16478
- DOA HR downloads: https://www.doa.go.th/human/?page_id=28646
- DOA procedure manuals: https://www.doa.go.th/human/?page_id=354

ว 3/2569 requires disclosure of titles, work outlines, conceptual proposal, actual contribution proportions and collaborator names as a default, subject to legal limits and privacy/data-protection review. A public-safe synopsis draft exists; DOA HR/authorized officers must approve actual publication. Older forms on the DOA downloads page must not be assumed current. DOA HR material describes a 60-day submission window for a particular special-professional dual-framework route; it is not universal and HR must confirm the applicant's route and deadline in writing.

General OCSC criteria include up to three works (or committee determination), same assessment round, at least one related to target position, one separate conceptual proposal, work-date/level and degree/thesis restrictions, actual contribution certification, and supervisor certification. Weighting is benefit 40, knowledge/skill/experience 30, quality 30, with stated minimum passing requirements and special-professional quality standard. Publication quartile is not assumed to be a universal requirement absent a current DOA rule for the applicant's route.

**Gate: HOLD.** Applicant's exact position, job family/group, personnel history, eligibility dates, current DOA route/forms, person-assessment selection and deadline remain unavailable.

## 8. Current branch CI evidence

On implementation snapshot `9d90d95311c8d4d731e92e2308359565bbeea145`, the three lightweight workflows passed:
- PUI89 Automated Verification: Python compilation and observability smoke test.
- PUI89 Pitfall Detector Checks.
- PUI89 Three-Layer Security Baseline.

After adding two promotion benchmark unit tests and updating the workflow, on commit `158a702f7bb008519e32ce03255d4ec703c95468`:
- PUI89 Automated Verification: SUCCESS; Python compilation, two promotion benchmark unit tests, observability smoke test, and verification report upload all passed.
- PUI89 Pitfall Detector Checks: SUCCESS.
- PUI89 Three-Layer Security Baseline: SUCCESS.

These are software checks and small synthetic benchmark tests. They do not rerun the 140-test integrated research campaign or validate physical systems.

## 9. Quality gates

| Gate | Status | Evidence / remaining boundary |
|---|---|---|
| G1 Scope integrity | PASS | Three separate promotion works; PSP/Q1 tracks protected |
| G2 Source integrity | PASS with disclosed metadata defect | Source/CI provenance checked; stale V2 JSON matcher description disclosed |
| G3 Data integrity | PASS — synthetic only | Metadata/split/render audit, input hashes and raw reanalysis; no field data |
| G4 Experiment integrity | PASS — synthetic only | Original CI campaigns plus three supplemental benchmarks; no physical trials |
| G5 Statistical integrity | HOLD | Stored intervals reproduced and exploratory sensitivity run; confirmatory multiplicity plan/independent full reproduction remain |
| G6 Scientific integrity | HOLD | 2D toy detector is too easy; primary V1 still oracle ROI; V2 precision/joint uncertainty and V3 real-world safety limitations remain |
| G7 Manuscript integrity | HOLD | Six working drafts and three protocols/summaries exist; human bilingual review and official form transfer remain |
| G8 Reference integrity | PASS with corrections | 33 references checked; claim-level interpretation/style review remains |
| G9 Authorship and rights | HOLD | Actual contribution, proportions, consent, licences, data rights and agency permissions not verified |
| G10 Official promotion compliance | HOLD | Applicant eligibility, DOA route/forms, deadline and disclosure approval not confirmed |
| G11 Independent reproduction | HOLD | Raw aggregation/bootstrap and supplemental benchmark tests are not independent clean-checkout reproduction of original V1/V2/V3 |
| G12 Final release audit | HOLD | External records, signatures, benefit evidence and scientific gates remain |

## 10. External actions required

1. **Applicant/HR:** confirm current grade, appointment date, target position/position number, job family/group, official job description, eligibility period, performance history, current DOA route/forms/deadline, and whether these exact three works were selected at person-assessment stage.
2. **Applicant/contributors:** certify actual contributions and percentages; obtain collaborator consent and current DOA joint-work forms.
3. **Supervisors:** certify actual work, relevance to assigned duties, contribution and required supervisory levels.
4. **Data/software/agency owners:** confirm source licences, ownership, data rights, permissions and government-resource separation.
5. **Unit management:** confirm conceptual proposal fit with assigned duties and unit strategy, feasibility and authorization.
6. **DOA HR/authorized officers:** review public synopsis under ว 3/2569 and DOA 6 July 2026 guidance; approve disclosure and confirm current forms.
7. **Physical/field partners:** perform authorized field/physical validation only if real-world localization, harvesting or safety claims are required.

## 11. Remaining technical work not closed

1. Independent clean-checkout reproduction of the original integrated V1/V2/V3 campaigns by a separate environment/reviewer.
2. Confirmatory statistical plan and multiplicity policy; exploratory paired sensitivity is not confirmatory.
3. Work 01: non-oracle detector on the primary 3D V1 dataset, improved unknown rejection, richer morphology/texture/background/illumination variation.
4. Work 02: improve proposal precision; calibrate to a real sensor; joint 3D uncertainty; replace illustrative model with actual robot geometry and validate torque, stability, payload and soil assumptions.
5. Work 03: more realistic hazard trajectories, noisy/occluded observations, multiple hazards, robot dynamics, braking, human/animal interaction, continuous swept-volume checks and physical E-stop validation.
6. Human bilingual technical review of all six manuscripts and final claim-to-source review.
7. Transfer summaries/proposal into the exact current DOA forms after HR confirmation.

## 12. Final disposition

**A. COMPLETED AND VERIFIED**
- Three-work scope separation and index.
- Three Thai and three English working manuscripts with requested disclosure/appendix sections.
- Three experiment protocols, three DOA work-summary drafts, one separate conceptual proposal and public-disclosure synopsis.
- Claim/evidence matrix, promotion dossier framework, 33-entry reference register, raw/statistical reanalysis packages.
- Non-oracle 2D segmentation, illustrative reference-arm and observable dynamic-hazard supplemental benchmarks with machine-readable results and reproducible scripts.
- Two promotion benchmark unit tests passed in GitHub Actions; current lightweight compile/smoke/pitfall/security workflows passed.
- Figure links corrected and key bibliography metadata corrected.

**B. COMPLETED WITH DISCLOSED LIMITATIONS**
- Original V1/V2/V3 CI evidence at pinned commit and supplemental synthetic campaigns.
- English translations as working drafts, not human-reviewed final manuscripts.
- DOA dossier, work summaries, proposal and public synopses as drafts, not signed/approved forms.
- Independent raw aggregation/bootstrap calculations, not independent reproduction of the original experiments.

**C. EXTERNAL ACTION REQUIRED**
- HR eligibility and DOA route/forms/deadline; applicant records; actual contributor/supervisor certification; rights/permissions; actual benefit/use evidence; public-disclosure approval; physical/field validation for real-world claims.

**D. NOT COMPLETED**
- Independent clean-checkout reproduction and confirmatory/multiplicity analysis.
- Primary 3D V1 non-oracle detection; product-specific V2 reachability; real-world V3 safety validation.
- Human-reviewed submission-quality bilingual manuscripts.
- Final official DOA form assembly and authorized signatures.

**Release label: NOT READY TO SUBMIT.** No FULLY COMPLETE, READY TO SUBMIT, or global PASS claim is made.


## 13. Exact input-gap closure audit

The [Input-Gap Audit](INPUT_GAP_AUDIT_20270102.md) records the actual schema of the retained artifact and the missing data that blocks further primary-experiment improvements: V1 3D images/masks/features and validation predictions; V2 candidate-level XYZ/scores/match IDs and per-target residuals; V3 observable hazard time series and full robot trajectories; actual product geometry/dynamics; and applicant/HR/contributor/supervisor records. This explains why additional primary-3D threshold tuning, independent geometric rematching, joint 3D calibration, continuous swept-volume proof, product reachability, physical safety and promotion eligibility cannot be completed responsibly from current inputs.

All currently accessible repository-level work has been implemented and tested. Remaining items are now tied to exact missing artifacts, external authorities or physical measurements; they are not being represented as completed.
