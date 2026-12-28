# Manuscript 1 — Bilingual Draft Framework
## ชื่อภาษาไทย
**การจำแนกลักษณะปรากฏภายนอกของผลมะพร้าวด้วยภาพสังเคราะห์และการสร้างข้อมูลอ้างอิงความจริงจากแบบจำลองอย่างเป็นระบบ**

## English title
**Synthetic-Image-Based Classification of External Coconut Appearance with Deterministic Simulator-Grounded Labels**

**Article type:** Original research article (target; subject to journal scope)  
**Status:** Structured manuscript draft; results, novelty assessment and submission readiness are pending.

## บทคัดย่อภาษาไทย
งานวิจัยนี้มุ่งศึกษาความเป็นไปได้ของการสร้างชุดข้อมูลภาพมะพร้าวสังเคราะห์เพื่อประเมินการจำแนกลักษณะปรากฏภายนอกอย่างทำซ้ำได้ โดยกำหนดฉากและพารามิเตอร์วัสดุ/รูปลักษณ์ในแบบจำลอง และสร้างป้ายกำกับจากสถานะภายในแบบจำลองโดยอัตโนมัติ ชั้นข้อมูลที่ศึกษาเป็นลักษณะปรากฏเชิงปฏิบัติการ ได้แก่ เขียวอ่อน เขียวแก่ เหลือง และน้ำตาล/เริ่มเสื่อมสภาพ พร้อมสถานะไม่สามารถประเมินได้ การทดลองจะเปรียบเทียบ baseline ที่กำหนดไว้ล่วงหน้าภายใต้ชุดข้อมูลที่แยกตามกลุ่มฉากและต้นไม้ และวัดผลด้วย macro-F1, balanced accuracy, confusion matrix, coverage-selective risk และความทนทานต่อการเปลี่ยนแสง มุมมอง และการบดบัง ผลเชิงตัวเลขจะรายงานเมื่อการสร้างภาพ การฝึก และการประเมินเสร็จสิ้นพร้อมไฟล์หลักฐานเท่านั้น งานนี้ไม่ถือว่าป้ายกำกับจากแบบจำลองเป็นค่าความจริงทางชีววิทยา และไม่สรุปความพร้อมเก็บเกี่ยวจากสีเพียงอย่างเดียว

## Abstract
This study investigates a reproducible synthetic-image benchmark for classifying external coconut appearance. Scene parameters and material/appearance attributes are defined in a simulator, and labels are generated deterministically from simulator state. Operational appearance categories are light green, mature green, yellow, and brown/aging, with an explicit not-evaluable state. Predeclared baselines will be evaluated using scene- and tree-family-isolated splits. Metrics include macro-F1, balanced accuracy, confusion matrices, coverage-selective risk, and robustness under illumination, viewpoint, and occlusion changes. Numerical findings will be reported only after rendering, training, and evaluation runs have produced auditable artifacts. Simulator labels are not biological ground truth and colour alone does not establish harvest readiness.

**Keywords:** coconut; appearance classification; synthetic images; deterministic labels; domain randomization; abstention

## 1. บทนำ / Introduction
การประเมินลักษณะภายนอกของผลมะพร้าวเกี่ยวข้องกับการสำรวจและการจัดการผลผลิต แต่สีที่เห็นอาจเปลี่ยนตามพันธุ์ แสง เงา ผิวผล อายุหลังเก็บเกี่ยว และสภาพแวดล้อม งานก่อนหน้าศึกษาการจำแนกมะพร้าวด้วยภาพและสัญญาณเสียงแล้ว ดังนั้น novelty ของงานนี้ต้องไม่กล่าวเพียงว่าใช้ AI จำแนกมะพร้าว แต่ต้องพิสูจน์คุณค่าของ (ก) นิยาม appearance-only ที่ไม่ปะปนกับ biological maturity (ข) simulator-grounded label provenance และ (ค) การประเมินความไม่แน่นอน/การงดตัดสินใจภายใต้ scene-family holdout

## 2. วัตถุประสงค์และสมมติฐาน / Objectives and hypotheses
- O1: สร้างชุดภาพสังเคราะห์ที่มี instance mask และ metadata เชื่อมโยงกับ scene truth
- O2: เปรียบเทียบ baseline ภายใต้การแบ่งข้อมูลที่ป้องกัน scene/tree leakage
- O3: ประเมินความทนทานและการ abstain เมื่อภาพไม่เพียงพอ
- H1–H3 เป็นสมมติฐานเพื่อทดสอบ ไม่ใช่ผลที่ยืนยันแล้ว

## 3. วิธีการ / Methods
1. นิยาม appearance taxonomy และ versioned mapping rule
2. สร้าง scene families ที่หลากหลายด้านรูปทรง ผิว สี แสง ระยะ มุม และ occlusion
3. Render RGB, instance masks และ metadata; บันทึก seed, renderer version, parameters, hashes
4. สร้าง labels จาก simulator attributes เท่านั้น; ห้าม human annotation, manual correction หรือ pseudo-label-as-truth
5. แยก train/validation/test ตาม scene-family/tree-family ก่อน model selection
6. ใช้ baseline แบบสี/texture features และ classical ML; เพิ่ม compact model เมื่อ CPU budget รองรับ
7. บันทึก raw predictions, confidence, runtime, memory และ error cases

## 4. การประเมินผล / Evaluation
รายงาน class-wise precision/recall/F1, macro-F1, balanced accuracy, confusion matrix, calibration metrics เมื่อเหมาะสม, coverage vs selective risk, abstention rate, performance แยกตาม lighting/viewpoint/occlusion/range, CPU latency และ peak memory พร้อม confidence intervals หรือ repeated-seed variability ห้ามสร้างค่าตัวเลขล่วงหน้า

## 5. ผลการวิจัย / Results
**ยังไม่มีผลเชิงทดลองที่ตรวจสอบได้ ณ เวลาจัดทำเอกสารนี้** ตารางผลต้องเติมจากไฟล์ run จริง:
| Experiment | Split hash | N | Macro-F1 | Balanced accuracy | Coverage | Runtime | Evidence |
|---|---|---:|---:|---:|---:|---:|---|
| Baseline A | PENDING | — | — | — | — | — | NOT RUN |
| Baseline B | PENDING | — | — | — | — | — | NOT RUN |
| Domain-randomized | PENDING | — | — | — | — | — | NOT RUN |

## 6. อภิปรายผล / Discussion
อภิปรายเฉพาะเมื่อมีผลจริง ครอบคลุมความต่างระหว่าง synthetic appearance และ biological maturity, class imbalance, domain gap, split leakage, failure modes และขอบเขตการใช้ผลในสวนจริง

## 7. สรุป / Conclusion
งานนี้เสนอวิธีประเมินการจำแนกลักษณะปรากฏภายนอกโดยใช้ deterministic simulator labels และการทดสอบที่แยกกลุ่มฉาก จุดอ้างสิทธิ์ทางวิทยาศาสตร์จำกัดอยู่ที่ benchmark distribution ที่ประกาศไว้ การอ้างความแม่นยำในสวนจริงหรือการบอกความพร้อมเก็บเกี่ยวต้องมีหลักฐานอิสระเพิ่มเติม

## References — verified starting set
1. Caladcad, J. A., et al. (2020). Determining Philippine coconut maturity level using machine learning algorithms based on acoustic signal. *Computers and Electronics in Agriculture*, 105327. https://doi.org/10.1016/j.compag.2020.105327
2. Detection of maturity stages of coconuts in complex background using Faster R-CNN model. (2021). *Biosystems Engineering*, 202, 119–132. https://doi.org/10.1016/j.biosystemseng.2020.12.002
3. Mandava, R. K., Mittal, H., & Hemalatha, N. (2024). Identifying the maturity level of coconuts using deep learning algorithms. *Materials Today: Proceedings*, 103, 410–414. https://doi.org/10.1016/j.matpr.2023.09.071
