# MASTER EXECUTION AUDIT — Promotion Research Works 01–03
**Audit update:** 2 January 2027  
**Repository:** `Pui89/Coconut-Harvest-AI`  
**Branch:** `promotion/coconut-three-manuscripts-20270102`  
**Audited source snapshot before this audit update:** `89eb9c02932bd7b8b4f5a701267f2a714eecef29`  
**Scope lock:** exactly the three promotion works. No edits to PUI89-Research Q1 (12 topics) or the separate PSP-C03 journal track.

## 1. Executive result

**Overall release: NOT READY TO SUBMIT.** All work that can be completed from repository content and retained CI artifacts has been advanced materially: three Thai and three English working manuscripts; three experiment-protocol crosswalks; three DOA work-summary drafts; one conceptual proposal; public-disclosure synopsis drafts aligned to OCSC ว 3/2569; publisher/official-record checks for 33 bibliography entries; independent raw-output aggregation; independent reproduction of stored family-cluster confidence intervals; paired exploratory sensitivity analyses; machine-readable reports and scripts; and current-branch lightweight verification.

The remaining items are not hidden or falsely marked closed. They require applicant/HR records, actual contribution confirmations, authorized signatures/permissions, independent clean-checkout research reproduction, additional engineering and physical/field evidence, and human technical review. No applicant facts, percentages, approvals, or physical results have been invented.

## 2. Scope integrity

| Check | Result | Evidence |
|---|---|---|
| Three separate promotion works retained | PASS | Three Thai and three English manuscripts |
| Work IDs/titles/objectives preserved | PASS | Manuscript headers and README |
| PSP-C01/C02 remain withdrawn from journal plan | PASS — scope control | Separate journal-plan files unchanged in this execution |
| PSP-C03 remains retained in its own journal track | PASS — scope control | No PSP-C03 publication-plan changes |
| PUI89-Research Q1 12 topics | OUT OF SCOPE / NOT MODIFIED | No writes to Pui89/PUI89-Research |
| Cross-project evidence substitution | PASS — scope control | Independent promotion protocols and evidence matrix |

## 3. Deliverables completed in repository

| Deliverable | State | Location |
|---|---|---|
| Three Thai research manuscripts | Existing full-length working drafts retained and completed with required disclosures/appendix sections | `01_...TH.md` to `03_...TH.md` |
| Three English manuscripts | Full translation working drafts created, including practical implications, data/code availability, funding, COI, authorship, AI disclosure and appendices; human review pending | `01_...EN.md` to `03_...EN.md` |
| Three experiment protocols | Crosswalks to existing preregistration/amendment and executed campaigns; not falsely called post-hoc preregistration | `PROTOCOL_COCONUT_PROMOTION_01/02/03.md` |
| Three DOA work summaries | Eleven-element structured drafts with actual applicant fields left blank | `DOA_WORK_SUMMARY_01/02/03_TH.md` |
| Separate conceptual proposal | Draft created, not represented as approved agency work | `CONCEPTUAL_PROPOSAL_DOA_WORK_IMPROVEMENT_TH.md` |
| Public-disclosure synopses | Three work outlines and one conceptual-proposal outline prepared under ว 3/2569 | `DOA_PUBLIC_DISCLOSURE_SYNOPSIS_TH.md` |
| Official promotion dossier | Eligibility, job mapping, criteria, external records, forms and release checklist | `OFFICIAL_PROMOTION_DOSSIER_TH.md` |
| Claim/evidence matrix | Updated with CI artifact, raw-output and official-promotion evidence | `CLAIM_TO_EVIDENCE_AND_COMPLETION_MATRIX_20270102.md` |
| Raw-artifact reanalysis | Report, JSON and standard-library script | `RAW_ARTIFACT_REANALYSIS_20270102.md/.json`, `tools/reanalyze_coconut_ci_artifact.py` |
| Statistical reanalysis | Independent reproduction of stored bootstrap intervals and exploratory paired sensitivity | `STATISTICAL_REANALYSIS_20270102.md/.json`, `tools/reanalyze_cluster_uncertainty.py` |
| Reference register | 33 references checked; Ward & Moghadam volume/article metadata corrected | `REFERENCE_VERIFICATION_REGISTER_20270102.md` |
| Figure links | Corrected in all six manuscripts to actual `research/three-volume/figures` assets | Six manuscript files |
| Master index | Links all deliverables | `README.md` |

## 4. Scientific evidence and independent statistical checks

### 4.1 CI provenance
- Coconut Research CI run: https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52820934589
- PR run head SHA: `0c7dd505fb6a7ac3f5e90d6782855ea86c175853`
- Integrated source commit recorded inside artifact: `567a4e1b8f269dfa977e555997c99b4413ae85e1` (merge commit; second parent is the run head SHA).
- Artifact ID: `18270791114`
- ZIP SHA-256: `a6563617092098646e0dbe01a428caed2c168e630690640c17061267d3a22b22`
- Existing protocol amendment reports 140/140 tests (24 standard-library + 116 three-volume) and 12/12 PR checks successful.

### 4.2 Recomputed point metrics
- V1 RGB moments: 172 known + 43 unknown held-out records; coverage 0.8198; accepted-known accuracy 0.6383; unknown rejection 0.6279; unknown false acceptance 0.3721 (16/43); macro-F1 0.5755.
- V2 nominal: TP/FP/FN 49/135/7; precision 0.2663; recall 0.8750; F1 0.4083; mean centre error 0.1519 m; p95 0.2414 m.
- V2 stress: TP/FP/FN 50/280/6; precision 0.1515; recall 0.8929; F1 0.2591; mean centre error 0.1524 m; p95 0.2405 m.
- V3 dynamic grid: static A* collision 74/200 (0.370); time-expanded variants 0/200 with known future occupancy.
- V3 dynamic retreat: 252 sampled retreats verified; 248 STOP_HOLD; 173 dense-reference collision scenarios; 75 conservative stops; zero false-safe against the sampled reference.
- V3 compound fault: 500/500 STOP_HOLD; 1,400 fault events; no actuator-command scenarios.

### 4.3 Reproduced family-cluster confidence intervals
A separate standard-library implementation reproduced all stored intervals to 1e-12:
- V1: three macro-F1 feature-ablation intervals (500 family-bootstrap replicates each).
- V2: nominal and stress precision, recall, F1, and mean centre-error intervals (500 family-bootstrap replicates each).
- V3: static A*, time-expanded with wait, and time-expanded without wait collision-rate intervals (2,000 scenario-family replicates).
- Exploratory paired family resampling found that V1 feature-ablation difference intervals include zero; do not claim a clear best feature set. V2 nominal-minus-stress precision and F1 intervals are positive, while recall interval includes zero. These paired analyses are exploratory and not multiplicity-adjusted.
- Exact paired McNemar comparison for static A* versus time-expanded A* with wait: 74 discordant static-only collisions, zero reverse discordance, two-sided exact p = 1.0588e-22. This is conditioned on future occupancy supplied to the time-expanded planner.
- Zero false-safe events in 500 synthetic retreat scenarios gives a one-sided exact 95% upper bound of 0.005974 within that simulator campaign only.

**Boundary:** these checks reproduce aggregation and uncertainty calculations from retained records. They do not regenerate scenes, rerun the classifier/planner, independently reproduce geometric assignments, or validate field/physical performance.

### 4.4 V2 matching discrepancy
Source runner at integrated commit `567a4e1b8f269dfa977e555997c99b4413ae85e1` implements exact maximum-cardinality one-to-one assignment followed by minimum total distance. The raw V2 JSON retains a stale hard-coded descriptor saying “greedy one-to-one”. This metadata defect is disclosed in Work 02, its protocol and the reanalysis report. The raw artifact was not rewritten.

## 5. Reference integrity

All 33 bibliography entries were matched to publisher pages, official ISO records, PubMed/ASABE, or authoritative institutional records. The Ward & Moghadam (2020) citation was completed as *Computer Vision and Image Understanding, 197–198*, article 103009. Hu et al.'s DOI year segment differs from its 2026 publication year; the manuscript uses 2026. ISO 12100:2010 should be rechecked immediately before formal submission because a revision is in development.

**Gate outcome:** reference identity and major metadata PASS with recorded corrections. Claim-to-reference interpretation and final style review still need human technical editing.

## 6. Official promotion criteria and DOA-specific updates

Official sources reviewed:
- OCSC Circular ว 5/2567: https://ops.mhesi.go.th/th/personnel-services/personnel-evaluation/item/10455-11-2567
- OCSC Circular ว 3/2569 (20 February 2026) on title, outline/synopsis and public disclosure: https://www.ocsc.go.th/?p=117067&post_type=laws
- OCSC ว 3/2569 PDF: https://www.ocsc.go.th/wp-content/uploads/2026/02/w3-2569.pdf
- DOA HR announcement page, including DOA announcement dated 6 July 2026 on titles/outlines/public disclosure: https://www.doa.go.th/human/?page_id=12613
- DOA page for public announcement of selected person's title, outline and contribution: https://www.doa.go.th/human/?page_id=13749
- DOA internal promotion rules dated 23 July 2024 and related orders: https://www.doa.go.th/human/?p=16478
- DOA HR downloads: https://www.doa.go.th/human/?page_id=28646
- DOA procedure manuals: https://www.doa.go.th/human/?page_id=354

ว 3/2569 says titles/outlines, conceptual proposal, actual contribution proportions and collaborator names are generally disclosed, subject to PDPA and Official Information Act checks and disclosure only as necessary. The public-safe synopsis draft has been prepared, but DOA HR/authorized officers must review and approve publication. The DOA HR page also lists older forms; do not assume an older form is the applicable current form.

The DOA internal procedure includes a 60-day submission window for a particular special-professional dual-framework route, as described in DOA HR material. This is not universal; HR must confirm the applicant's exact route and deadline in writing.

General OCSC criteria include up to three works (or committee determination), same assessment round, at least one related to target position, one separate conceptual proposal, work-date/level and degree/thesis restrictions, actual contribution certification, and supervisor certification. Weighting is benefit 40, knowledge/skill/experience 30, quality 30, with the stated minimum passing requirements and special-professional quality standard. Publication quartile is not assumed to be a universal requirement unless the current DOA rule for the applicant's route says so.

**Gate: HOLD.** Applicant's exact current/target position, job family/group, personnel history, work eligibility dates, current DOA announcement, person-assessment selection and deadline remain unavailable.

## 7. Quality gates

| Gate | Status | Evidence / remaining boundary |
|---|---|---|
| G1 Scope integrity | PASS | Three separate promotion works retained; PSP/Q1 tracks protected |
| G2 Source integrity | PASS with disclosed metadata defect | Source/CI provenance checked; stale V2 JSON matching description disclosed |
| G3 Data integrity | PASS — synthetic only | Metadata/split/render audit and raw artifact hash/reanalysis; no real orchard data |
| G4 Experiment integrity | PASS — synthetic campaigns only | Existing CI campaigns and raw logs retained; no physical experiments |
| G5 Statistical integrity | HOLD | Stored CIs reproduced; exploratory sensitivity performed; confirmatory multiplicity policy and independent full rerun remain |
| G6 Scientific integrity | HOLD | Non-oracle V1 detector, stronger V2 localization/joint uncertainty, non-oracle V3 hazard prediction/continuous collision evidence remain |
| G7 Manuscript integrity | HOLD | Six full working drafts and protocols/summaries exist; human bilingual scientific review and official form transfer remain |
| G8 Reference integrity | PASS with corrections | 33 references checked; claim-level interpretation and final style review remain |
| G9 Authorship and rights | HOLD | Actual contribution, proportions, consent, licences, data rights and agency permissions not verified |
| G10 Official promotion compliance | HOLD | Exact eligibility, position group, current DOA route/forms, public disclosure approval and deadline not confirmed |
| G11 Independent reproduction | HOLD | Independent aggregation/bootstrap reanalysis is not a clean-checkout experiment rerun by an independent reviewer |
| G12 Final release audit | HOLD | External certifications, HR records, benefit evidence and scientific gates remain |

## 8. Current branch automated checks

On audited snapshot `89eb9c02932bd7b8b4f5a701267f2a714eecef29`:
- PUI89 Automated Verification: SUCCESS; Python compilation and dependency-free observability smoke test completed.
- PUI89 Pitfall Detector Checks: SUCCESS.
- PUI89 Three-Layer Security Baseline: SUCCESS.

These are lightweight branch checks. They do not rerun the dedicated 140-test research CI campaign or physical experiments.

## 9. External actions required

1. **Applicant/HR:** confirm current grade, appointment date, target position/position number, job family/group, official job description, eligibility period, performance history, current DOA route, deadline, and whether these exact three works were selected for person assessment.
2. **Applicant/contributors:** complete actual work contribution statements and percentages; obtain collaborator consent and current DOA joint-work certifications.
3. **Supervisors:** certify actual work, relevance to assigned duties, contribution and required supervisory levels.
4. **Data/software/agency owners:** confirm source licences, ownership, data rights, permissions and government-resource separation.
5. **Unit management:** confirm the conceptual proposal's fit with assigned duties and unit strategy, feasibility and authorization.
6. **DOA HR/authorized officers:** review public synopsis under ว 3/2569 and DOA 6 July 2026 guidance; approve any disclosure and confirm correct current forms.
7. **Physical/field partners:** conduct authorized field/physical validation only if real-world localization, harvesting or safety claims are desired.

## 10. Remaining technical work not closed

1. Independent clean-checkout reproduction of all three campaigns by a separate environment/reviewer.
2. Confirmatory statistical plan, multiplicity policy, and any further family-level sensitivity beyond the current exploratory analysis.
3. Work 01: non-oracle detection/segmentation, improved unknown rejection, and richer morphology/texture/background/illumination variation.
4. Work 02: higher-precision proposals, real sensor model, joint 3D uncertainty, and complete robot-specific geometry before reachability.
5. Work 03: remove oracle future occupancy from deployable comparisons; use observable/predicted hazard inputs; conservative continuous-time/swept-volume checks; braking, dynamics, actuator latency, stability, payload, human/animal and physical E-stop testing.
6. Human bilingual technical review of all six manuscripts and final claim-to-source review.
7. Transfer summaries and proposal into the exact current DOA forms after HR confirms them.

## 11. Final disposition

**A. COMPLETED AND VERIFIED**
- Scope separation and repository index.
- Three Thai and three English working manuscripts; all requested disclosure/appendix sections are present as drafts.
- Three experiment protocol crosswalks and three DOA work-summary drafts.
- Separate conceptual proposal and public-disclosure synopsis draft.
- Claim/evidence matrix, promotion dossier framework, reference register and raw/statistical reanalysis packages.
- 33 reference identities/major metadata checked and corrected where needed.
- Raw artifact hash verified; point metrics and stored family-cluster intervals independently recomputed.
- Figure links corrected.
- Current branch lightweight automated checks succeeded on audited snapshot.

**B. COMPLETED WITH DISCLOSED LIMITATIONS**
- Synthetic V1/V2/V3 campaigns and software regression evidence at the pinned CI run.
- English translations as working drafts, not human-reviewed final manuscripts.
- DOA dossier, work summaries, conceptual proposal and public synopses as drafts, not signed or officially approved forms.
- Independent raw aggregation and bootstrap reproduction, not independent experiment reproduction.

**C. EXTERNAL ACTION REQUIRED**
- HR eligibility and current DOA route/forms/deadline; applicant personnel records; actual contributor/supervisor certification; rights/permissions; actual benefit/use evidence; public disclosure approval; physical/field validation for real-world claims.

**D. NOT COMPLETED**
- Independent clean-checkout experiment reproduction and confirmatory/multiplicity analysis.
- Non-oracle and physical/field validation improvements across the three works.
- Human-reviewed submission-quality bilingual manuscripts.
- Final official DOA form assembly and authorized signatures.

**Release label: NOT READY TO SUBMIT.** No FULLY COMPLETE, READY TO SUBMIT, or global PASS claim is made.
