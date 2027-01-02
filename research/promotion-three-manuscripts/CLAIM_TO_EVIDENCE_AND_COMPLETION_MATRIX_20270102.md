# Promotion Track — Claim-to-Evidence and Completion Matrix

**วันที่ตรวจ:** 2 มกราคม 2027  
**Repository:** `Pui89/Coconut-Harvest-AI`  
**ขอบเขต:** COCONUT-PROMOTION-01 ถึง -03 เท่านั้น  
**สถานะรวม:** FULL-LENGTH WORKING DRAFTS EXIST / TECHNICAL EVIDENCE PARTIAL / PROMOTION-REVIEW NOT READY

เอกสารนี้เป็นทะเบียนควบคุมข้อกล่าวอ้างและหลักฐานสำหรับต้นฉบับฉบับเต็มทั้งสามเรื่อง ใช้แยกสิ่งที่มีหลักฐานแล้วออกจากสิ่งที่ยังเป็นสมมติฐานหรือยังไม่มีการทดลอง ห้ามยกระดับสถานะจาก DRAFT เป็น PASS โดยอาศัยเพียงการมีต้นฉบับหรือการผ่าน unit tests

## 1. แหล่งหลักฐานที่ตรวจพบ

| Evidence item | Record | ขอบเขตที่ยืนยันได้ | สิ่งที่ยังยืนยันไม่ได้ |
|---|---|---|---|
| Integrated rerun | CI run 52820934589; tested source commit `0c7dd505fb6a7ac3f5e90d6782855ea86c175853`; artifact 18270791114; ZIP SHA-256 `a6563617092098646e0dbe01a428caed2c168e630690640c17061267d3a22b22` | รายงานระบุ standard-library tests 24/24, regression tests 116/116, รวม 140/140; PR workflow checks 12/12; metadata audit 5,000 records/1,000 families; rendering audit 800/800; synthetic campaigns ทำงานตามรายงาน | ไม่ใช่ independent reproduction, field validation, physical robot test หรือ certification |
| Integrated report | `research/three-volume/INTEGRATED_RERUN_REPORT_2026-12-31.md` | ตัวเลขผลทดลองสังเคราะห์และข้อจำกัดของแต่ละ workstream | ต้องเปิด raw artifact, per-case logs, config และ script เพื่อทำ independent reproduction |
| Protocol | `research/three-volume/EXPERIMENT_PREREGISTRATION_AND_EVALUATION_MATRIX.md`; Amendment 1.1 | ระบุ experimental unit, family split, metrics, statistical handling และ stop rules | ต้องยืนยันว่า run artifact ตรงกับ protocol/configuration ที่ระบุทุกจุด |
| Promotion drafts | `research/promotion-three-manuscripts/01_*.md` ถึง `03_*.md` | มีบทคัดย่อ บทนำ วิธีวิจัย ผล อภิปราย ข้อจำกัด สรุป คำประกาศ และรายการอ้างอิงในระดับ working draft | ยังไม่ใช่ฉบับพร้อมยื่น; ยังต้องตรวจ references, source-to-claim, authorship, rights และหลักเกณฑ์ตำแหน่ง |

## 2. Manuscript 01 — Appearance classification

**Primary research question:** การจำแนกลักษณะปรากฏ 4 กลุ่มเชิงปฏิบัติการและการปฏิเสธ unknown/OOD ทำงานได้เพียงใดภายใต้ family-disjoint synthetic evaluation

| Claim / metric | Evidence currently recorded | Status | Required closure |
|---|---|---|---|
| 300 scene families / 1,500 scenes; train/validation/test 1,095/190/215; 43 held-out test families | Integrated rerun report, seed 20261231 | REPORTED — SYNTHETIC | Reproduce from clean checkout; retain raw manifests and per-family outputs |
| RGB-moments macro-F1 0.575 (family-cluster 95% CI 0.494–0.658) | Integrated rerun report | REPORTED — SYNTHETIC | Recompute from raw predictions and independently verify bootstrap procedure |
| Known coverage 0.820; accepted-known accuracy 0.638 | Integrated rerun report | REPORTED — SYNTHETIC | Verify denominators and all abstained/invalid records |
| Unknown rejection 0.628; false acceptance 0.372 (16/43 unknown records) | Integrated rerun report | REPORTED — SYNTHETIC; MATERIAL LIMITATION | Improve unknown rejection on a newly preregistered untouched test set; no threshold tuning on current test |
| High-illumination macro-F1 0.492 | Integrated rerun report | REPORTED — SYNTHETIC; ROBUSTNESS GAP | Investigate illumination and appearance-factor interactions on a new protocol |
| Oracle instance-mask ROI | Draft and rerun report | KNOWN LIMITATION | Implement and evaluate non-oracle detection/segmentation; until then call it ROI-conditioned classification, not end-to-end vision |
| Four labels are simulator appearance codes | Draft and protocol | ACCEPTED SCOPE LIMIT | Never call them botanical maturity classes, harvest-ready labels or field-validated maturity |
| Real orchard generalization | No qualifying evidence found | NOT ESTABLISHED | Requires rights-cleared independent real-world validation; do not infer from synthetic data |

**Decision:** C01 is a complete-structure working draft with preliminary synthetic results, but scientific submission/promotion readiness remains **HOLD**. The central blockers are oracle ROI, unknown false acceptance, illumination robustness and independent reproduction.

## 3. Manuscript 02 — 3D ground truth, localization and reachability

**Primary research question:** How reliably can deterministic 3D truth and depth-only estimates be compared, and what is the relationship between localization uncertainty and robot-specific reachability?

| Claim / metric | Evidence currently recorded | Status | Required closure |
|---|---|---|---|
| 180 scene families; 29 held-out test families per condition | Integrated rerun report | REPORTED — SYNTHETIC | Reproduce from raw manifests and retain per-family outputs |
| Nominal precision 0.266, recall 0.875, F1 0.408; 135 false proposals | Integrated rerun report | REPORTED — SYNTHETIC; LOW PRECISION | Diagnose false proposals; implement stronger proposal filtering on a new preregistered test |
| Stress precision 0.152, recall 0.893, F1 0.259; 280 false proposals | Integrated rerun report | REPORTED — SYNTHETIC; SEVERE ROBUSTNESS GAP | Improve under noise/dropout; do not tune on current held-out test |
| Raw depth-axis marginal coverage 0.020 nominal / 0.000 stress | Integrated rerun report | REPORTED — SYNTHETIC; CALIBRATION FAILURE | Correct sensor/depth model and calibrate uncertainty on validation; evaluate joint 3D coverage on untouched test |
| Validation-only marginal axis calibration achieved reported held-out marginal coverage | Integrated rerun report | REPORTED — SYNTHETIC; NOT JOINT CALIBRATION | Report joint 3D coverage and calibration error; avoid interpreting axis-wise intervals as joint confidence |
| Exact one-to-one assignment and mixed-frame rejection | Protocol Amendment 1.1 and regression report | SOFTWARE CORRECTION REPORTED | Confirm implementation at tested commit and independently reproduce |
| Product-specific robot reachability | No complete robot/tool/stabilizer/mass/CoG/payload/soil model | UNKNOWN / NOT ESTABLISHED | Freeze a named robot geometry, joint limits, tool, payload, base/stabilizer and soil assumptions; execute IK, swept-volume collision and clearance evaluation |
| Real RGB-D camera / field localization | No physical sensor evidence | NOT ESTABLISHED | Requires independent sensor characterization and physical validation; not implied by virtual depth data |

**Decision:** C02 is a complete-structure working draft with preliminary depth-only synthetic results. Product-specific reachability remains **UNKNOWN**; localization precision and false-proposal rates remain major scientific blockers. Promotion/submission readiness **HOLD**.

## 4. Manuscript 03 — Safety-aware planning and fault recovery

**Primary research question:** Can a fail-closed planning/recovery protocol reject unsafe or unverifiable actions and return to a verified safe state in a reproducible synthetic hazard/fault campaign?

| Claim / metric | Evidence currently recorded | Status | Required closure |
|---|---|---|---|
| Static A* dynamic collisions 74/200 (0.370) | Integrated rerun report; 200 scenarios/50 families | REPORTED — SYNTHETIC | Reproduce paired scenarios and verify equal-information baseline assumptions |
| Time-expanded A* 0/200 while given exact future occupancy | Integrated rerun report | REPORTED — ORACLE INFORMATION | Compare with a planner using equivalent observable/predicted information; current result is not deployable prediction evidence |
| Separate 2D grid campaign: 120 scenarios; 48/48 faults detected; zero recorded unsafe outcomes | Integrated rerun report | REPORTED — ABSTRACT GRID SIMULATION | Reproduce raw logs; disclose 0.25 m cell and one-cell footprint; not physical clearance |
| Fault/recovery campaign: 140 scenarios; 122/122 injected faults detected; 14/18 recovery attempts successful | Integrated rerun report | REPORTED — SIMULATION | Preserve four unsuccessful recovery outcomes; improve only under a new protocol |
| Dynamic retreat: 500 generic DH-arm scenarios; 252 verified retreats; 248 STOP_HOLD; sampled reference had 0 false-safe | Integrated rerun report | REPORTED — SAMPLED REFERENCE | Replace/augment sampled check with continuous or conservatively bounded swept-volume verification; validate independent implementation |
| Compound faults: 500 scenarios / 1,400 events; STOP_HOLD 500/500; no actuator commands | Integrated rerun report | REPORTED — SUPERVISOR LOGIC SIMULATION | Test integrated planner/perception/communications/actuator models and preserve all raw decision traces |
| Physical machinery safety / certification | No physical robot, braking, human/animal dynamics or safety-chain evidence | NOT ESTABLISHED | Requires hardware risk assessment, physical tests and independent competent review; no certification claim permitted |

**Decision:** C03 is a complete-structure working draft with several synthetic safety/fault campaigns. Oracle future occupancy, generic two-link geometry, sampled collision verification and lack of physical validation remain material limitations. Promotion/submission readiness **HOLD**.

## 5. Cross-manuscript integrity and governance

| Item | Current position | Completion requirement |
|---|---|---|
| Separation of scientific questions | C01 appearance classification; C02 3D localization/reachability; C03 safety planning/recovery | Maintain a claim-to-volume map; shared generator is infrastructure, not three independent contributions |
| Reproducibility | One reported CI run and artifact | Clean checkout at pinned commit; exact commands; environment; raw outputs; independent rerun and hashes |
| Source/data provenance and licensing | Not fully closed | Asset, dependency, dataset and model register; rights/licence and origin/control evidence; remove or HOLD unclear assets |
| References | Draft bibliographies exist | Verify every DOI, title, author list, year, volume/pages/article number against publisher metadata; remove unverifiable citations |
| Statistics | Cluster intervals reported for selected metrics | Reproduce from raw per-family records; check denominators, missing/abstained/failure counts and multiplicity |
| Authorship and contribution | Not confirmed by this audit | Obtain author-by-author contribution, consent, affiliation, funding, conflict and AI-use declarations |
| DOA separation | Drafts explicitly disclaim automatic DOA ownership/authorization | Verify whether any government data, staff time, equipment, facilities or non-public information were used; obtain written authorization where required |
| Promotion criteria | Not confirmed against current agency rules | Obtain current official criteria and written confirmation from personnel/promotion authority; map each required item to evidence |
| Language and formatting | Thai working drafts exist | Full technical edit, terminology consistency, tables/figures, reference style, abstract limits and submission format |
| Publication status | C01/C02 removed from international-journal publication plan; C03 remains there | Promotion copies remain separate; do not restore C01/C02 to journal plan |
| PUI89 Q1 portfolio | Separate repository and scope | Do not modify; preserve all 12 topics |

## 6. Parallel completion gates

The following work can proceed in parallel:

- **Track A — C01:** source/artifact reproduction, raw-prediction audit, illumination/OOD analysis, non-oracle detector design and new protocol.
- **Track B — C02:** source/artifact reproduction, false-proposal audit, depth model review, coordinate-frame tests, robot model contract and joint uncertainty plan.
- **Track C — C03:** source/artifact reproduction, oracle-information audit, fault/recovery trace audit, continuous collision-verification design and matched-information baselines.
- **Track D — shared:** DOI/reference audit, provenance/licence/origin register, authorship declarations, DOA separation and official promotion-criteria mapping.

Do not merge results across tracks. A workstream may be drafted in parallel, but a claim is accepted only when its own evidence gate is closed.

## 7. Release decision

**Current decision: DO NOT LABEL THE THREE PAPERS COMPLETE, PROMOTION-READY OR SUBMISSION-READY.**

The three full-length Thai working drafts exist and have substantive sections. The reported software/simulator campaign is meaningful preliminary evidence, but the critical scientific, reproducibility, rights, authorship and official promotion-rule gates are not all closed. A paper cannot be made complete by adding prose where an experiment or authorization is missing.

Release as **PROMOTION-REVIEW-READY** only after every mandatory row above is either supported by evidence or explicitly confirmed as not required by the responsible authority, with all limitations disclosed. Never invent field data, authorship, agency authorization, journal acceptance or official qualification.


## 8. Official promotion-assessment framework — verified source review

**Important distinction:** The promotion submission is not automatically equivalent to submitting three journal articles. The governing assessment evaluates the applicant's work outcomes, contribution, benefit, expertise and quality under the applicable agency rules. Journal publication or quartile status must not be assumed to be a mandatory condition unless the Department's current announcement or committee says so.

The Office of the Civil Service Commission's general criteria in Circular ว 5/2567 (22 March 2024), as reproduced in the official OPM/MHESI assessment document, state:

- Work submitted: **no more than 3 items**, or as determined by the assessment committee; submitted items are presented in the same assessment round and at least one must relate to the target position.
- A separate **one conceptual proposal** for developing or improving work is specified.
- Work should normally have been produced while holding the level one grade below the target level and be no more than five years old, unless the committee determines otherwise.
- For joint work, the applicant must identify their actual part and proportion, with certification by collaborators and supervisors.
- For special professional level, the assessment elements are benefit of the work (40 points), knowledge/skill/experience (30), and work quality (30). The cited general criteria require at least 60% in each element and at least 60% overall, with more than half of the committee voting pass.
- The expected quality standard for special professional level is described as **very good**, with complete, systematic, clear content and correct, reliable references. The committee may also request presentation, interview or demonstration.

**Official source references:**
1. Department of Agriculture, Human Resources Division — [current downloads page](https://www.doa.go.th/human/?page_id=28646). The page lists the current promotion forms for academic positions at professional/special professional levels, the full research report template, special-professional scoring forms for groups 4–7, conceptual proposal assessment form, and joint-work contribution form. The Department's exact form and applicable announcement must be used for the applicant's job family/group.
2. Office of the Permanent Secretary, MHESI — [announcement and assessment documents dated 12 September 2025](https://ops.mhesi.go.th/th/personnel-services/personnel-evaluation/item/13285-12-2568-2), including the special-professional work-submission form and linked assessment guidance.
3. OCSC Circular ว 5/2567 — [assessment criteria for professional and special professional levels](https://ops.mhesi.go.th/images/%E0%B8%AB%E0%B8%A5%E0%B8%B1%E0%B8%81%E0%B9%80%E0%B8%81%E0%B8%93%E0%B8%91%E0%B9%8C%E0%B9%81%E0%B8%A5%E0%B8%B0%E0%B8%A7%E0%B8%B4%E0%B8%98%E0%B8%B5%E0%B8%81%E0%B8%B2%E0%B8%A3%E0%B8%9B%E0%B8%A3%E0%B8%B0%E0%B9%80%E0%B8%A1%E0%B8%B4%E0%B8%99%E0%B8%9C%E0%B8%A5%E0%B8%87%E0%B8%B2%E0%B8%99%E0%B9%80%E0%B8%9E%E0%B8%B7%E0%B9%88%E0%B8%AD%E0%B9%81%E0%B8%95%E0%B9%88%E0%B8%87%E0%B8%95%E0%B8%B1%E0%B9%89%E0%B8%87%E0%B8%9B%E0%B8%A3%E0%B8%B0%E0%B9%80%E0%B8%A0%E0%B8%97%E0%B8%A7%E0%B8%B4%E0%B8%8A%E0%B8%B2%E0%B8%81%E0%B8%B2%E0%B8%A3_%E0%B8%A3%E0%B8%B0%E0%B8%94%E0%B8%B1%E0%B8%9A%E0%B8%8A%E0%B8%81.pdf) — the general criteria source reviewed for the limits and scoring above.
4. [Explanation for preparing academic work](https://ops.mhesi.go.th/images/%E0%B8%84%E0%B8%B3%E0%B8%AD%E0%B8%98%E0%B8%B4%E0%B8%9A%E0%B8%B2%E0%B8%A2%E0%B8%81%E0%B8%B2%E0%B8%A3%E0%B9%80%E0%B8%82%E0%B8%B5%E0%B8%A2%E0%B8%99%E0%B8%9C%E0%B8%A5%E0%B8%87%E0%B8%B2%E0%B8%99%E0%B8%97%E0%B8%B2%E0%B8%87%E0%B8%A7%E0%B8%B4%E0%B8%8A%E0%B8%B2%E0%B8%81%E0%B8%B2%E0%B8%A3.pdf) and [format guidance](https://ops.mhesi.go.th/images/%E0%B8%84%E0%B8%B3%E0%B9%81%E0%B8%99%E0%B8%B0%E0%B8%99%E0%B8%B3%E0%B8%A3%E0%B8%B9%E0%B8%9B%E0%B9%81%E0%B8%9A%E0%B8%9A%E0%B8%81%E0%B8%B2%E0%B8%A3%E0%B8%88%E0%B8%B1%E0%B8%94%E0%B8%97%E0%B8%B3%E0%B8%9C%E0%B8%A5%E0%B8%87%E0%B8%B2%E0%B8%99.pdf).

### Mandatory promotion-track actions derived from these criteria

| Requirement | Action for this three-work package | Status |
|---|---|---|
| Relevance to appointed position | Map each work to the official job description and actual assigned duties; at least one must clearly relate | HOLD — personnel/job-description mapping not supplied |
| Applicant's own work and contribution | Create dated activity/evidence chronology, identify what the applicant personally designed, implemented, analyzed and wrote | HOLD — applicant-authenticated evidence required |
| Period eligibility | Verify creation dates against the applicable one-level-below / five-year rule and any agency exception | HOLD — employment and work-history records required |
| Joint-work declarations | Identify all contributors and actual contribution proportions; obtain their consent and required supervisor certification | HOLD — cannot infer authorship or percentages |
| Work benefit and use | Document actual users, adoption, operational outcome, time/cost savings or other measured benefit; distinguish projected from realized benefit | HOLD — no verified operational adoption evidence in this audit |
| Work quality | Use full-research-report template; verify methods, results, references, limitations, traceability and appendices | IN PROGRESS |
| Separate conceptual proposal | Prepare one proposal for work improvement aligned with DOA strategy/assigned duties; do not count it as a fourth research work | NOT YET PREPARED |
| Correct DOA form/group | Obtain the current DOA form for the exact job family and group (special professional scoring group 4–7 is listed on the DOA page) | HOLD — exact applicable group must be confirmed by personnel authority |

**Release control:** The three manuscripts are a maximum-three-work candidate package, not evidence that three journal publications are required. Before formatting the final promotion volume, the DOA Human Resources Division must confirm in writing the applicable announcement, job family/group, accepted work type, date eligibility, contribution forms and whether each of the three works is eligible. Do not treat the general OCSC circular as a substitute for the Department's current internal announcement.




## 10. Raw artifact reanalysis — 2 January 2027

Downloaded artifact 18270791114 from run 52820934589 and verified ZIP SHA-256 `a6563617092098646e0dbe01a428caed2c168e630690640c17061267d3a22b22`. Independently recomputed V1 coverage/accepted-known accuracy/unknown rejection from prediction rows; recomputed V2 precision/recall/F1 from retained TP/FP/FN; and recomputed V3 collision, retreat and compound-fault counts from scenario logs. Full report, JSON and standard-library script are indexed in README.

**V2 matching reconciliation:** the source runner at integrated source commit `567a4e1b8f269dfa977e555997c99b4413ae85e1` implements exact maximum-cardinality one-to-one assignment, followed by minimum total distance. The raw V2 JSON still contains a stale hard-coded descriptor saying “greedy one-to-one”. The Thai Work 02 manuscript discloses this mismatch. Do not cite the descriptor as the executed algorithm; retain the discrepancy in provenance. Reanalysis recomputes aggregate ratios from recorded TP/FP/FN but does not regenerate proposals or geometric assignments.

The source commit is a merge commit with `0c7dd505fb6a7ac3f5e90d6782855ea86c175853` as its second parent, matching the Coconut Research CI pull-request run head. The run artifact's integrated commit is therefore explicitly distinguished from the PR head SHA.

**Reanalysis boundary:** aggregation checks are completed; generator/renderer/planner source reruns, full geometric rematching, and physical/field validation are not claimed.

## 9. Promotion package status audit — 2 January 2027

### Confirmed repository artifacts
- Three Thai promotion working drafts exist: COCONUT-PROMOTION-01 (23,383 characters), -02 (24,881 characters), and -03 (26,440 characters). Each has abstract, introduction, methods, results, discussion, limitations, conclusion, declarations and references.
- No English translation manuscript for any of the three promotion works exists in this folder at this audit. The English deliverables in the original master scope are therefore **NOT COMPLETED**.
- Official dossier framework: `OFFICIAL_PROMOTION_DOSSIER_TH.md`.
- Separate conceptual proposal draft: `CONCEPTUAL_PROPOSAL_DOA_WORK_IMPROVEMENT_TH.md`.
- Master execution audit: `MASTER_EXECUTION_AUDIT_20270102.md`.

### Verified software evidence and its boundary
Dedicated Coconut Research CI run 52820934589 completed successfully on tested commit `0c7dd505fb6a7ac3f5e90d6782855ea86c175853`. The job executed all three-volume regression suites, metadata/split audit, V1 rendering/evaluation, V2 geometry smoke fixture, V3 fault campaigns and integrated V1/V2/V3 benchmark runners. The protocol amendment reports 140/140 tests and 12/12 PR checks passed; artifact 18270791114 has ZIP SHA-256 `a6563617092098646e0dbe01a428caed2c168e630690640c17061267d3a22b22`.

The promotion branch descends from that tested commit. Compare history shows the only research-code file modified since that tested commit is `research/three-volume/tools/run_v2_depth_stress.py`, with a descriptive string-only patch; experiment algorithm and test files were not changed. The exact promotion branch has not had the dedicated Coconut Research CI re-dispatched. The later lightweight workflows on this branch passed, but they ran compilation/observability, pitfall and security checks, not the full 140-test research suite.

### Current official promotion criteria
The current public guidance reviewed includes the OCSC Circular ว 5/2567 assessment guidance, the OPM/MHESI announcement dated 12 September 2025, and DOA Human Resources Division form listings:
- https://ops.mhesi.go.th/th/personnel-services/personnel-evaluation/item/10455-11-2567
- https://ops.mhesi.go.th/th/personnel-services/personnel-evaluation/item/13285-12-2568-2
- https://www.doa.go.th/human/?page_id=28646
- https://www.doa.go.th/human/?page_id=354

The general guidance states no more than three works (or as the committee specifies), all submitted in the same round, at least one related to the target position, one separate conceptual proposal, work date/level and degree/thesis restrictions, actual joint-work contributions with certification, and certification by the relevant supervisor levels. Assessment weighting is benefit 40, knowledge/skill/experience 30, quality 30; each element and total require at least 60%, with more than half of committee members voting pass. Special-professional quality is described as very good. Publication or quartile status is not automatically a universal requirement under this general rule; the current DOA announcement and committee instructions govern.

### Reference-integrity correction
The three manuscripts contain 8, 11 and 14 reference entries. This audit did not complete a retained, item-by-item DOI resolver/publisher-metadata audit. Do not treat a note inside a manuscript saying references were checked as sufficient evidence by itself. Every DOI/standard URL, author list, title, year, journal, volume/issue and pages/article number still requires an independently retained verification record, especially all 2026 publications.

### Release decision
G1 scope = PASS. G2 source = PASS on inherited pinned source evidence, with the stated provenance boundary. G3 data and G4 experiments = PASS for synthetic pipelines only. G5 statistics, G6 scientific novelty, G7 manuscript completeness, G8 references, G9 authorship/rights, G10 DOA compliance, G11 independent reproduction, and G12 final release = HOLD.

**Not ready to submit.** Remaining non-automatable evidence includes applicant personnel/eligibility and job-description records; exact DOA job family/group and current internal announcement; author/contributor confirmations; supervisor certifications; rights/permissions; actual benefit/use evidence; and any physical/field validation required for broader claims.


## 11. Independent cluster-statistics reanalysis — 2 January 2027

The stored family-cluster confidence intervals were independently reproduced from the raw artifact using a second Python standard-library implementation:
- V1: all three feature-ablation macro-F1 intervals match stored 500-replicate scene-family bootstrap intervals to 1e-12.
- V2: nominal and stress precision, recall, F1 and mean-centre-error intervals all match stored 500-replicate family-cluster bootstrap intervals to 1e-12.
- V3: static A*, time-expanded with wait, and time-expanded without wait collision-rate intervals all match stored 2,000-replicate scenario-family bootstrap intervals to 1e-12.
- Paired sensitivity: V1 moments-vs-histogram and moments-vs-combined intervals include zero; no clear superiority claim is warranted. V2 nominal-vs-stress precision and F1 differences are positive under paired family resampling; recall difference interval includes zero. These are exploratory, not confirmatory or multiplicity-adjusted.
- V3 exact paired McNemar comparison: 74 discordant static-only collisions, zero reverse discordance, two-sided exact p = 1.0588e-22, conditioned on known future occupancy given to the time-expanded planner.
- Zero false-safe events in 500 retreat scenarios yields exact one-sided 95% upper bound 0.005974 within the synthetic sampled campaign only.

Full report, machine-readable output, and reproducible script are indexed in README. This closes reproducibility of the stored interval calculations, not the need for a confirmatory analysis plan, multiplicity policy, independent clean-checkout experiment reproduction, or physical validation.


## 12. Official promotion disclosure update — OCSC ว 3/2569 and DOA 6 July 2026

The OCSC circular `นร 1006/ว 3` dated 20 February 2026 is active and supplements the promotion process by requiring agencies to consider disclosure of the selected applicant's work title, outline/synopsis, conceptual proposal, actual contribution proportion and collaborator names. Disclosure is the default, subject to legal limits and disclosure only as necessary under PDPA and the Official Information Act. If necessary, use redaction, pseudonyms, initials or general terms for protected third-party identifiers while preserving academic substance and transparency.

DOA HR announcements list a DOA announcement dated 6 July 2026 on titles, outlines and public announcement of works/proposals. A public-safe synopsis draft for the three works and conceptual proposal is now in `DOA_PUBLIC_DISCLOSURE_SYNOPSIS_TH.md`. It is not an official announcement and requires DOA HR/legal/authorized review before publication.

The DOA HR rule page records the 23 July 2024 internal special-professional procedure; DOA's 2025 HR progress report describes a 60-day work-submission window for a particular dual-framework route. This is not assumed to apply universally. HR must identify the applicant's route and deadline in writing.


## 13. Supplementary non-oracle detector/segmenter audit for Work 01

A separate RGB-only pixel segmentation baseline was implemented and executed on the 800-image 2D toy-render audit (not the 3D integrated V1 dataset). It used a diagonal Gaussian RGB pixel model and 8-connected components; masks were used for supervised training/evaluation only, never as inference input. Family-disjoint split: train 635 images/127 families, validation 85/17, test 80/16. Validation selected likelihood threshold 8 and minimum component area 4 pixels. Test object detection: 80 TP, 0 FP, 0 FN (precision/recall/F1 all 1.0); pixel IoU 0.825.

**Interpretation:** perfect object-level performance reveals a highly separable and overly simple 2D renderer. This is a supplementary non-oracle baseline for that 2D render audit only; it is not a detector for the primary 3D V1 dataset, must not be pooled with V1 3D results, and does not resolve the primary 3D oracle-ROI limitation. Report and script are indexed in README. No field generalization is claimed.


## 14. Supplementary reference-arm reachability benchmark for Work 02

An illustrative fixed-base 3-DOF reference manipulator was specified because actual product geometry is unavailable. The model documents link lengths, joint limits, base height/mass/CoG, stabilizer, tool/payload assumptions, obstacles, level-ground assumption, and explicit omissions. The run evaluates 392 workspace configurations (390 collision-free, 367 0.1 m voxels) and 100 synthetic targets: 59 reachable within the declared model, 41 UNKNOWN (40 IK/joint-limit search failures, 1 sampled-path collision), zero proven unreachable.

This is a separate method-development benchmark, not a product model, not a result on the V2 localization target coordinates, and not evidence of physical reachability. Mass/CoG/stabilizer/payload are documented but not used in torque, tipping, soil-bearing or dynamics calculations. Path checking uses 21 interpolants and is not continuous swept-volume proof. Product reachability remains UNKNOWN.


## 15. Supplementary observable dynamic-hazard prediction for Work 03

A separate 20×20 grid benchmark used only two observed hazard positions at t−1 and t=0, a constant-velocity predictor, and a Chebyshev uncertainty radius selected on family-disjoint validation. It used 50 families × 4 motion patterns (200 scenarios), with 10 validation families and 40 held-out test families. Radius 2 was selected as the shortest setting with zero validation collisions.

Held-out test: static A* collision 88/160 (0.550; Wilson 95% 0.473–0.625; mean path 17); predicted time-expanded A* collision 0/160 (Wilson 95% 0–0.023; exact one-sided 95% upper bound 0.01855; mean path 22); oracle time-expanded collision 0/160 (mean path 17.55). Prediction RMSE 6.59 grid cells, maximum error 19. This is a minimal controlled synthetic grid, not an orchard simulator. Oracle receives future occupancy. Test and validation share the same motion-pattern types/turn-time range. It is supplementary and must not be pooled with original CI V3 campaign results.


## 16. Input-gap audit and closure boundary

The exact fields available and missing from the retained V1/V2/V3 artifact are documented in `INPUT_GAP_AUDIT_20270102.md`. Primary 3D V1 images/masks/features and validation predictions are absent; V2 candidate coordinates/scores and per-target residuals are absent; V3 hazard time-series/observations and full trajectories are absent; product geometry and applicant/HR records are absent. Consequently, primary 3D non-oracle detection, proposal threshold retuning, independent 3D matching/joint calibration, continuous swept-volume verification, product reachability, physical safety, and applicant eligibility/contribution cannot be responsibly closed from the current retained evidence.
