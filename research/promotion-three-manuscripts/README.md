# ชุดผลงานวิจัย 3 เรื่องเพื่อประกอบการขอประเมินเลื่อนระดับเป็นนักวิชาการเกษตรชำนาญการพิเศษ

**สถานะ:** ชุดงานพัฒนาแยกต่างหาก — Draft 0.1 / อยู่ระหว่างปรับเนื้อหาและตรวจสอบหลักฐาน  
**วันที่ตั้งชุดงาน:** 2 มกราคม 2027  
**ขอบเขต:** ผลงานวิจัยมะพร้าว 3 เรื่องตามชื่อที่กำหนดไว้สำหรับการพัฒนาผลงานประกอบการประเมินตำแหน่ง  
**ข้อสำคัญ:** เอกสารนี้ไม่ใช่คำรับรองว่าผลงานผ่านหลักเกณฑ์ ก.พ. หรือกรมวิชาการเกษตร และไม่ใช่การยืนยันว่าผู้ใช้เป็นผู้ดำเนินการทุกขั้นตอน ต้องตรวจสอบบทบาทจริง หลักฐานการทำงาน สิทธิในข้อมูล/ซอฟต์แวร์ และการรับรองจากหน่วยงานก่อนใช้ยื่น

## 1. ขอบเขตที่ล็อกไว้

| ลำดับ | ชื่อผลงานภาษาอังกฤษ | รหัสชุดผลงาน | สถานะเริ่มต้น |
|---|---|---|---|
| 1 | Synthetic-Image-Based Classification of Coconut External Appearance with Deterministic Simulator-Grounded Labels | COCONUT-PROMOTION-01 | มีร่างภาษาไทยฐานเดิมและผลทดลองสังเคราะห์; ต้องปรับชื่อ/กรอบและตรวจข้อจำกัด |
| 2 | Deterministic 3D Ground-Truth Generation for Coconut-Bunch Localization and Robotic Harvest Reachability Assessment | COCONUT-PROMOTION-02 | มีร่างภาษาไทยฐานเดิมและผลทดลอง depth-only; ต้องแก้ข้อจำกัด localization และ reachability |
| 3 | Safety-Aware Robotic Coconut Harvest Planning and Fault Recovery in Synthetic Orchard Environments | COCONUT-PROMOTION-03 | มีร่างภาษาไทยฐานเดิมและผลทดลอง safety/recovery; ต้องลดข้อกล่าวอ้างและปิดช่องว่างวิธีวิจัย |

## 2. การแยกชุดงาน — ห้ามปะปน

1. ชุดนี้เป็น **promotion track 3 เรื่อง** คงไว้ครบทั้งสามเรื่อง
2. PSP-C01 และ PSP-C02 ถูกถอนเฉพาะจากแผนบทความวารสารนานาชาติ ไม่ให้นำ ID หรือสถานะการตีพิมพ์เดิมกลับมาใช้กับชุดนี้
3. PSP-C03 ยังคงเป็นผลงานในแผนวารสารแยกต่างหาก ส่วนเอกสารชุดนี้เป็นสำเนาพัฒนาสำหรับ promotion track ไม่ใช่การแทนที่ต้นฉบับวารสาร
4. PUI89 12-topic Q1 ใน repository Pui89/PUI89-Research ต้องคงครบ 12 หัวข้อ และอยู่นอกขอบเขตการแก้ไขครั้งนี้
5. ห้ามลบ ย้าย หรือแก้ต้นฉบับ/หลักฐานเดิมของ repository หลักเพื่อให้ตรงกับชุด promotion นี้

## 3. แนวทางพัฒนาแบบขนาน

- **WS-01 — Appearance classification:** ตรวจ label semantics, scene-family split, OOD/unknown rejection, illumination robustness, renderer fidelity และการตีความว่าเป็น appearance class เท่านั้น ไม่ใช่ biological maturity.
- **WS-02 — 3D ground truth/localization/reachability:** ตรวจ coordinate-frame contract, camera/depth model, matching, false proposals, uncertainty calibration และห้ามสรุป reachability หากไม่มี robot-specific geometry/IK/collision evidence.
- **WS-03 — Safety planning/fault recovery:** ตรวจ hazard taxonomy, planner, fault injection, safe-stop, retreat verification, dynamic occupancy assumptions และขอบเขต sampled collision checking.
- **WS-CROSS — Shared governance:** provenance/licence/origin, SHA-256, deterministic seeds, leakage audit, source-to-claim traceability, references, Thai technical language, author roles and promotion-rule mapping.

งานเอกสารสามารถทำขนานกันได้ แต่การสรุปผลวิจัยต้องรอหลักฐานของแต่ละ workstream และไม่อนุญาตให้ใช้ผลของเรื่องหนึ่งแทนอีกเรื่องหนึ่ง

## 4. หลักฐานตั้งต้นที่มีอยู่

**หลักฐานซอฟต์แวร์/การจำลองล่าสุดที่บันทึกไว้:** Coconut Research CI run 52820934589 (31 ธันวาคม 2026), tested source commit 0c7dd505fb6a7ac3f5e90d6782855ea86c175853; 140/140 tests passed และ 12/12 PR workflows succeeded. Artifact 18270791114 SHA-256 a6563617092098646e0dbe01a428caed2c168e630690640c17061267d3a22b22.

ตัวเลขต่อไปนี้เป็นผล synthetic/simulation จากรายงานเดิม ไม่ใช่ผลภาคสนาม และต้องอ้างอิง raw artifact/runner ก่อนนำไปใช้ในฉบับสุดท้าย:

- เรื่อง 1: 300 scene families / 1,500 scenes; RGB-moments macro-F1 0.575 (95% family-cluster interval 0.494–0.658); known coverage 0.820; unknown false acceptance 0.372. ยังใช้ oracle instance-mask ROI และ renderer/appearance labels แบบจำลอง.
- เรื่อง 2: nominal precision 0.266, recall 0.875, F1 0.408; stress precision 0.152, recall 0.893, F1 0.259; false proposals 135/280; raw depth-axis coverage 0.020/0.000. Product-specific reachability = UNKNOWN.
- เรื่อง 3: static A* collisions 74/200; time-expanded planner 0/200 ภายใต้ oracle future occupancy; dynamic retreat 252/500 verified; compound-fault STOP_HOLD 500/500. ใช้ generic geometry และ sampled verification ไม่ใช่ continuous proof หรือ physical safety validation.

**ข้อห้าม:** ห้ามเรียกตัวเลขเหล่านี้ว่า field accuracy, biological maturity accuracy, real-world robot reachability, safety certification หรือผลจากการทดลองกับเครื่องจริง

## 5. แผนปิดงานร่วม

1. ตรวจ repository baseline, code, protocols, datasets, CI artifacts และ commit ที่ตรงกับตัวเลขทุกชุด
2. สร้าง claim-to-evidence matrix แยกแต่ละเรื่อง และแก้ทุกประโยคที่เกินหลักฐาน
3. ตรวจแหล่งอ้างอิง DOI/metadata และทบทวน novelty แบบเจาะจง
4. จัดทำบทคัดย่อ บทนำ วิธีวิจัย ผล อภิปราย ข้อจำกัด สรุป และภาคผนวกให้ครบ โดยใช้เฉพาะผลที่ตรวจสอบย้อนกลับได้
5. ตรวจความซ้ำซ้อนระหว่างสามเรื่องและแยก primary research question, dataset split, method, outcome และ contribution ให้ชัด
6. จัดทำตารางเชื่อมโยงผลงานกับภารกิจนักวิชาการเกษตร โดยไม่กล่าวอ้างว่าเป็นผลงานราชการหรือใช้ทรัพยากรกรมฯ หากไม่มีหลักฐาน/การอนุญาต
7. ตรวจหลักเกณฑ์การประเมินตำแหน่งฉบับที่ใช้จริงกับฝ่ายการเจ้าหน้าที่/ผู้รับผิดชอบ ห้ามสมมติว่าจำนวนบทความหรือ quartile เป็นเกณฑ์ตายตัว
8. ให้ผู้จัดทำ/ผู้ร่วมงานยืนยัน contribution, authorship, data rights, funding, conflicts, ethics และ AI-use declarations

## 6. ข้อจำกัดด้านหน่วยงานและผู้มีส่วนร่วม

งานวิจัยอิสระและทรัพยากร PUI89 ต้องแยกจากงานประจำและทรัพยากรกรมวิชาการเกษตร เว้นแต่มีการอนุญาตและเอกสารรองรับอย่างชัดเจน การเชื่อมโยงกับภารกิจราชการต้องทำในรูปแบบที่ตรวจสอบได้ เช่น ความเกี่ยวข้องทางวิชาการ/ประโยชน์ต่อภารกิจ ไม่ใช่การอ้างว่าเป็นโครงการหรือผลงานของกรมฯ โดยอัตโนมัติ

ไม่เพิ่มผู้ร่วมเขียนโดยไม่มี contribution จริงและความยินยอม การระบุผู้เขียน ลำดับผู้เขียน สังกัด และบทบาทยังต้องยืนยันจากเจ้าของผลงานโดยตรง

## 7. เกณฑ์สถานะ

- **DRAFT:** มีข้อความร่าง แต่ยังไม่ตรวจครบ
- **EVIDENCE-ALIGNED:** ทุก claim มีหลักฐานรองรับและมีข้อจำกัดครบ
- **TECHNICAL-VERIFIED:** code/data/runner/reproduction ผ่านตามเกณฑ์ที่ระบุ
- **PROMOTION-REVIEW-READY:** เอกสารและหลักฐานครบตามหลักเกณฑ์ตำแหน่งที่หน่วยงานยืนยันแล้ว
- **HOLD:** มีช่องว่างสำคัญหรือหลักฐานไม่เพียงพอ

สถานะเริ่มต้นของทั้งสามเรื่องคือ **DRAFT / HOLD FOR FINAL PROMOTION USE** ไม่ใช่ complete หรือ ready to submit.

## 8. รายการเอกสารในชุดนี้

- [เรื่อง 1 — การจำแนกลักษณะปรากฏภายนอกจากภาพสังเคราะห์](01_SYNTHETIC_IMAGE_COCONUT_APPEARANCE_CLASSIFICATION_TH.md)
- [เรื่อง 2 — 3D ground truth, localization และ reachability](02_DETERMINISTIC_3D_COCONUT_GROUND_TRUTH_LOCALIZATION_REACHABILITY_TH.md)
- [เรื่อง 3 — safety-aware planning และ fault recovery](03_SAFETY_AWARE_COCONUT_HARVEST_PLANNING_FAULT_RECOVERY_TH.md)
- [Claim-to-evidence and completion matrix — 2 January 2027](CLAIM_TO_EVIDENCE_AND_COMPLETION_MATRIX_20270102.md)
- [Official promotion dossier framework](OFFICIAL_PROMOTION_DOSSIER_TH.md)
- [Separate DOA work-improvement conceptual proposal draft](CONCEPTUAL_PROPOSAL_DOA_WORK_IMPROVEMENT_TH.md)
- [Master execution audit — 2 January 2027](MASTER_EXECUTION_AUDIT_20270102.md)
- [Evidence input-gap audit — exact missing data and external inputs](INPUT_GAP_AUDIT_20270102.md)
- [Independent raw-artifact reanalysis report](RAW_ARTIFACT_REANALYSIS_20270102.md)
- [Independent cluster-statistics reanalysis](STATISTICAL_REANALYSIS_20270102.md)
- [Non-oracle 2D render segmentation audit](NON_ORACLE_2D_RENDER_AUDIT_20270102.md)
- [Illustrative reference-arm reachability benchmark](REFERENCE_ROBOT_BENCHMARK_REPORT_20270102.md)
- [Observable dynamic-hazard prediction benchmark](DYNAMIC_HAZARD_PREDICTION_BENCHMARK_20270102.md)
- [Raw held-out dynamic-hazard prediction results](DYNAMIC_HAZARD_PREDICTION_RESULTS_20270102.json)
- [Reproducible dynamic-hazard benchmark script](tools/run_dynamic_hazard_prediction_benchmark.py)
- [Reference-arm model assumptions](REFERENCE_ROBOT_BENCHMARK_MODEL_20270102.json)
- [Reference-arm benchmark results](REFERENCE_ROBOT_BENCHMARK_RESULT_20270102.json)
- [Reference-arm benchmark script](tools/run_reference_robot_benchmark.py)
- [Machine-readable 2D render audit](NON_ORACLE_2D_RENDER_AUDIT_20270102.json)
- [Reproducible 2D RGB segmentation script](tools/run_non_oracle_2d_segmentation_audit.py)
- [Machine-readable cluster-statistics results](STATISTICAL_REANALYSIS_20270102.json)
- [Cluster uncertainty reanalysis script](tools/reanalyze_cluster_uncertainty.py)
- [Machine-readable raw-artifact reanalysis](RAW_ARTIFACT_REANALYSIS_20270102.json)
- [Reproducible reanalysis script](tools/reanalyze_coconut_ci_artifact.py)
- [COCONUT-PROMOTION-01 — English translation draft](01_SYNTHETIC_IMAGE_COCONUT_APPEARANCE_CLASSIFICATION_EN.md)
- [COCONUT-PROMOTION-02 — English translation draft](02_DETERMINISTIC_3D_COCONUT_GROUND_TRUTH_LOCALIZATION_REACHABILITY_EN.md)
- [COCONUT-PROMOTION-03 — English translation draft](03_SAFETY_AWARE_COCONUT_HARVEST_PLANNING_FAULT_RECOVERY_EN.md)
- [Experiment protocol — Work 01](PROTOCOL_COCONUT_PROMOTION_01.md)
- [Experiment protocol — Work 02](PROTOCOL_COCONUT_PROMOTION_02.md)
- [Experiment protocol — Work 03](PROTOCOL_COCONUT_PROMOTION_03.md)
- [Reference verification register — 33 entries](REFERENCE_VERIFICATION_REGISTER_20270102.md)
- [DOA work summary — Work 01](DOA_WORK_SUMMARY_01_TH.md)
- [DOA work summary — Work 02](DOA_WORK_SUMMARY_02_TH.md)
- [DOA work summary — Work 03](DOA_WORK_SUMMARY_03_TH.md)
- [DOA W3/2569 public-disclosure synopsis draft](DOA_PUBLIC_DISCLOSURE_SYNOPSIS_TH.md)

**การเปลี่ยนแปลงในรอบนี้:** ตั้ง promotion track แยกใน branch ใหม่และสร้างสำเนาทำงานสำหรับสามเรื่อง โดยไม่แก้ไข publication plan ของ PSP-C03, ไม่คืน PSP-C01/C02 เข้าสู่ publication plan และไม่แตะ PUI89 12-topic Q1.


## Academic visual illustration completion (2027-01-02)

Three editable vector illustrations have been added for the three promotion manuscripts and embedded in both Thai and English versions. They are explicitly synthetic/simulated/conceptual and do not represent field photography or new experimental results.

- Figure S1 — coconut appearance classes, simulator-grounded annotation, prediction/ground-truth review.
- Figure S2 — conceptual 3D orchard, target coordinate frame, reference workspace and reachability classes.
- Figure S3 — static/dynamic planning, hazard envelopes, protective stop and recovery sequence.

See [Figure Manifest](FIGURE_MANIFEST_20270102.md) and [Visual QA Report](VISUAL_QA_REPORT_20270102.md). Automated checks are in `tests/test_figure_manifest.py`.

**Status: PARTIAL / HOLD.** The SVG vectors are editable and scalable. Journal-ready PNG exports at 300 DPI and final human print-layout review are still outstanding; no overall 100% completion claim is made.
