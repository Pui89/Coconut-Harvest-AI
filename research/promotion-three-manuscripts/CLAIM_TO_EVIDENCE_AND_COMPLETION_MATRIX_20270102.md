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
