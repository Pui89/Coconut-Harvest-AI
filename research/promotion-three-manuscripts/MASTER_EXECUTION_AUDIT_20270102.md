# MASTER EXECUTION AUDIT — Promotion Research Works 01–03
**Audit update:** 2 January 2027  
**Repository:** `Pui89/Coconut-Harvest-AI`  
**Branch:** `promotion/coconut-three-manuscripts-20270102`  
**Original audit baseline:** `67da5501e977bde283328b18f590a49a81aad995`  
**Scope lock:** exactly the three promotion works. No edits to PUI89-Research Q1 (12 topics) or the separate PSP-C03 journal track.

## 1. Executive result

**Overall release: NOT READY TO SUBMIT.** This execution has closed several substantial internal work items: three English translation drafts, three experiment-protocol crosswalks, three DOA work-summary drafts, a 33-entry reference verification register, an independent aggregation audit of the retained raw CI artifact, a reproducible reanalysis script, and repaired figure links. It has not and cannot invent the applicant's personnel history, actual contribution percentages, supervisor approvals, rights, agency permissions, or real-world benefit evidence.

The target “zero open items” is achieved only for work that can be completed from the current repository and available evidence. External and physical requirements remain explicitly open.

## 2. Scope integrity

| Check | Result | Evidence |
|---|---|---|
| Three separate promotion works retained | PASS | Three Thai and three English files |
| Work IDs/titles/objectives preserved | PASS | Manuscript headers and README |
| PSP-C01/C02 remain withdrawn from journal plan | PASS — scope control | No changes to the separate publication plan in this execution |
| PSP-C03 remains retained in its own journal track | PASS — scope control | No changes to PSP-C03 publication target |
| PUI89-Research Q1 12 topics | OUT OF SCOPE / NOT MODIFIED | No writes to Pui89/PUI89-Research |
| No cross-project evidence substitution | PASS — documented | Separate promotion protocols and evidence matrix |

## 3. Deliverables created or corrected

| Deliverable | State | Location |
|---|---|---|
| Thai Work 01–03 manuscripts | Existing full-length working drafts retained | `01_...TH.md` through `03_...TH.md` |
| English Work 01–03 | Full translation working drafts created; human technical/language review pending | `01_...EN.md` through `03_...EN.md` |
| Three experiment protocol crosswalks | Created from the existing preregistration and executed amendment; explicitly not post-hoc preregistration | `PROTOCOL_COCONUT_PROMOTION_01/02/03.md` |
| Raw artifact reanalysis report | Created | `RAW_ARTIFACT_REANALYSIS_20270102.md` |
| Machine-readable reanalysis | Created | `RAW_ARTIFACT_REANALYSIS_20270102.json` |
| Reanalysis code | Standard-library Python script created and locally executed | `tools/reanalyze_coconut_ci_artifact.py` |
| Reference register | 33 references checked against publisher/official records; Ward citation completion applied | `REFERENCE_VERIFICATION_REGISTER_20270102.md` |
| DOA work summaries | Three structured 11-section working summaries created; personal fields remain placeholders | `DOA_WORK_SUMMARY_01/02/03_TH.md` |
| Official promotion dossier | Framework plus links to three work summaries and conceptual proposal | `OFFICIAL_PROMOTION_DOSSIER_TH.md` |
| Separate conceptual proposal | Draft created; must be aligned to actual assigned duties and unit strategy | `CONCEPTUAL_PROPOSAL_DOA_WORK_IMPROVEMENT_TH.md` |
| Claim/evidence matrix | Updated with raw artifact and official criteria evidence | `CLAIM_TO_EVIDENCE_AND_COMPLETION_MATRIX_20270102.md` |
| Figure links | Corrected from nonexistent `research/figures` path to actual `research/three-volume/figures` path in all six manuscripts | Six manuscript files |
| README index | Updated to link all above deliverables | `README.md` |

## 4. Raw evidence and independent aggregation

### 4.1 CI provenance
- Coconut Research CI run: https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52820934589
- Run head SHA: `0c7dd505fb6a7ac3f5e90d6782855ea86c175853`
- Integrated artifact commit recorded inside ZIP: `567a4e1b8f269dfa977e555997c99b4413ae85e1`, a merge commit whose second parent is the run head SHA.
- Artifact: `18270791114`
- ZIP SHA-256: `a6563617092098646e0dbe01a428caed2c168e630690640c17061267d3a22b22`
- Protocol amendment reports 140/140 tests (24 standard-library + 116 three-volume) and 12/12 PR workflows successful.

### 4.2 Recomputed results
- V1 RGB moments: 172 known + 43 unknown test records; coverage 0.8198; accepted-known accuracy 0.6383; unknown rejection 0.6279; unknown false acceptance 0.3721 (16/43); recorded macro-F1 0.5755 (family-cluster 95% interval 0.4937–0.6580).
- V2 nominal: TP/FP/FN 49/135/7; precision 0.2663; recall 0.8750; F1 0.4083; mean centre error 0.1519 m; p95 0.2414 m.
- V2 stress: TP/FP/FN 50/280/6; precision 0.1515; recall 0.8929; F1 0.2591; mean centre error 0.1524 m; p95 0.2405 m.
- V3 dynamic grid: static A* collision 74/200 (0.370); time-expanded variants 0/200 with known future occupancy supplied in advance.
- V3 dynamic retreat: 252 sampled retreats verified; 248 STOP_HOLD; 173 dense-reference collision scenarios; 75 conservative stops; 0 false-safe against the sampled reference.
- V3 compound faults: 500/500 STOP_HOLD; 1,400 fault events; no actuator-command scenario.

The aggregation script recomputed V1 coverage/accuracy/rejection from prediction rows, V2 ratios from stored TP/FP/FN, and V3 counts from raw scenario logs. It did **not** regenerate scenes, re-run the classifiers/planners, recompute geometric matching, or validate the synthetic domain.

### 4.3 V2 matching discrepancy — resolved and disclosed
The source runner at integrated source commit `567a4e1b8f269dfa977e555997c99b4413ae85e1` implements exact maximum-cardinality one-to-one assignment followed by minimum total distance. The V2 JSON still contains a stale hard-coded descriptor saying “greedy one-to-one”. This is an output metadata defect, not the source algorithm used. The raw artifact was not altered; the mismatch is disclosed in the Work 02 manuscript, protocol, and reanalysis report.

## 5. Reference integrity

The 33 bibliography entries across the three manuscripts were checked against publisher pages, official ISO records, PubMed/ASABE, and institutional records. DOI/title and principal metadata were matched. Ward & Moghadam (2020) was corrected to include *Computer Vision and Image Understanding, 197–198*, article 103009. The DOI year segment for Hu et al. does not equal its 2026 publication year; the manuscript uses publication year 2026. ISO 12100:2010 status should be checked again immediately before submission because a revision is in development.

**Gate outcome:** reference identity/major metadata = PASS with the recorded corrections. Claim-to-reference interpretation, final style conformity, and technical editorial review remain required.

## 6. Official promotion criteria and DOA forms

Official public sources reviewed:
- OCSC Circular ว 5/2567: https://ops.mhesi.go.th/th/personnel-services/personnel-evaluation/item/10455-11-2567
- OPM/MHESI announcement dated 12 September 2025: https://ops.mhesi.go.th/th/personnel-services/personnel-evaluation/item/13285-12-2568-2
- DOA HR forms/downloads: https://www.doa.go.th/human/?page_id=28646
- DOA academic promotion procedure manuals: https://www.doa.go.th/human/?page_id=354

The current DOA downloads page lists forms for academic professional/special professional promotion, full research report, group 4–7 special-professional scoring, conceptual proposal assessment, and joint-work contribution. The applicable form/version, job family/group, deadline and internal announcement must be confirmed by DOA HR. Older “เดิม” forms must not be used without HR confirmation.

General criteria reviewed include no more than three works (or as the committee specifies), all submitted in the same round, at least one related to the target position, one separate conceptual proposal, work-date/level and degree/thesis restrictions, actual joint-work contribution and certification, and relevant supervisor certification. Scoring weights are benefit 40, knowledge/skill/experience 30, and quality 30; each element and the total require at least 60%, with the committee's voting rule also applying. The special-professional work-quality standard is very good. Publication quartile is not assumed to be a universal requirement absent a current DOA rule.

**Gate: HOLD.** Applicant's exact current/target position, job group, service history, date eligibility, job description, person-assessment submission and deadline are not available in the repository.

## 7. Quality gates

| Gate | Status | Evidence / remaining boundary |
|---|---|---|
| G1 Scope integrity | PASS | Exactly three distinct promotion works; separate PSP/Q1 tracks preserved |
| G2 Source integrity | PASS with disclosed metadata defect | Source code/CI provenance audited; stale V2 JSON matcher description disclosed |
| G3 Data integrity | PASS — synthetic only | Existing metadata/split and render audits plus raw artifact hash/reanalysis; no real orchard data |
| G4 Experiment integrity | PASS — synthetic campaigns only | Existing CI campaigns and raw outputs retained; no physical experiments |
| G5 Statistical integrity | HOLD | Aggregate ratios recomputed; full independent bootstrap/CI reproduction, multiple-comparison review and raw per-family sensitivity analysis remain |
| G6 Scientific integrity | HOLD | Non-oracle V1 detection, stronger V2 localization/joint uncertainty, and non-oracle V3 dynamic prediction/continuous collision evidence remain |
| G7 Manuscript integrity | HOLD | Thai and English working drafts and three protocols/summaries exist; human bilingual scientific review and final DOA-form transfer remain |
| G8 Reference integrity | PASS with corrections | 33 identities/major metadata checked; claim-level citation review and final style remain |
| G9 Authorship and rights | HOLD | Actual contributor roles, percentages, consent, licences, data rights and government-resource permissions not verified |
| G10 Official promotion compliance | HOLD | Applicant eligibility, job group, current DOA announcement, deadline and authorized forms not confirmed |
| G11 Independent reproduction | HOLD | Independent aggregation audit is not a clean-checkout rerun by an independent environment/reviewer |
| G12 Final release audit | HOLD | External certifications, applicant records, benefits, rights and scientific gates remain |

## 8. External actions required

1. **Applicant/HR:** confirm current grade, appointment date, target position/position number, job family/group, official job description, eligibility period, performance history, current DOA announcement, deadline, and whether these same three works are accepted for the person-assessment stage.
2. **Applicant/contributors:** complete actual contribution statements and percentages; obtain contributor consent and current DOA joint-work forms. No percentages are pre-filled.
3. **Supervisors:** certify actual work, relevance to assigned duties, contribution, and required levels using current official forms.
4. **Data/software/agency owners:** confirm source licences, ownership, data rights, permissions, and separation of government versus independent initiative resources.
5. **Unit management:** confirm the conceptual proposal's alignment with actual assigned duties, unit strategy, feasibility, and authorization.
6. **Real-world validation partners:** perform authorized physical/field trials only if real-world performance or safety claims are desired. No synthetic result substitutes for this evidence.

## 9. Remaining technical work not closed

These are not hidden in an external-action list because some require additional engineering, experiment design, or source-level work:
1. Independent clean-checkout reproduction of all three campaigns.
2. Full statistical re-analysis including family-cluster bootstrap reproduction, confidence interval validation, multiplicity control, and subgroup sensitivity.
3. Work 01 non-oracle detection/segmentation, robust unknown rejection, and richer morphology/texture/background/illumination distributions.
4. Work 02 stronger proposal precision, calibrated real sensor model, joint 3D uncertainty evaluation, and complete robot-specific geometry before reachability.
5. Work 03 remove oracle future occupancy from deployable comparisons; develop observable/predicted hazard inputs and conservative continuous-time/swept-volume bounds; include braking, dynamics, actuator latency, stability, payload, human/animal and physical E-stop testing.
6. Human technical/language review of all six manuscripts and claim-to-source audit.
7. Transfer each work report and conceptual proposal into the exact current DOA forms after HR confirms them.

## 10. Final disposition

**A. COMPLETED AND VERIFIED**
- Three-work scope separation and repository index.
- Three Thai manuscripts retained; three English translation working drafts created.
- Three protocol crosswalks created from the existing pre-run protocol/amendment.
- Three DOA work-summary drafts and one separate conceptual-proposal draft created.
- Claim/evidence matrix, reference register, dossier framework and raw-artifact reanalysis package created.
- Figure links corrected; 33 reference identities/major metadata checked.
- Raw artifact SHA-256 verified and aggregate metrics independently recomputed from retained outputs.

**B. COMPLETED WITH DISCLOSED LIMITATIONS**
- Synthetic V1/V2/V3 experiments and software regression evidence at the pinned CI run.
- English translations as working drafts, not human-reviewed final manuscripts.
- DOA dossier and work summaries as structured drafts, not signed official forms.

**C. EXTERNAL ACTION REQUIRED**
- HR eligibility and exact DOA form/position group; applicant's service records; contributor/supervisor signatures; data/software rights and agency permissions; actual utilization/benefit evidence; physical/field validation for any real-world claims.

**D. NOT COMPLETED**
- Independent clean-checkout reproduction and full statistical sensitivity audit.
- Non-oracle/robustness improvements and physical validation across the three works.
- Human-reviewed submission-quality bilingual manuscripts.
- Final official DOA form assembly and authorized certifications.

**Release label: NOT READY TO SUBMIT. No FULLY COMPLETE, READY TO SUBMIT, or global PASS claim is made.**
