# สรุปผลงานสำหรับแบบประเมินผลงาน — COCONUT-PROMOTION-01

**ชื่อเรื่อง:** การจำแนกลักษณะปรากฏภายนอกมะพร้าวด้วยภาพสังเคราะห์และป้ายกำกับอ้างอิงจากแบบจำลองอย่างกำหนดแน่นอน  
**English title:** Synthetic-Image-Based Classification of Coconut External Appearance with Deterministic Simulator-Grounded Labels  
**สถานะ:** ร่างสรุปผลงานเพื่อจัดลงแบบกรมวิชาการเกษตร — ยังไม่ใช่ฉบับลงนาม/ยื่น  
**หลักฐานหลัก:** `01_SYNTHETIC_IMAGE_COCONUT_APPEARANCE_CLASSIFICATION_TH.md`, `PROTOCOL_COCONUT_PROMOTION_01.md`, `RAW_ARTIFACT_REANALYSIS_20270102.md`

> ช่อง [ ] ต้องกรอก/ยืนยันจากหลักฐานจริงของผู้ยื่นและหน่วยงาน ห้ามคาดเดาวันเริ่ม-สิ้นสุด สัดส่วนผู้ทำ หรือประโยชน์ที่เกิดขึ้นจริง

## 1. เรื่องที่นำเสนอ
การพัฒนาแนวทางสร้างชุดข้อมูลภาพมะพร้าวสังเคราะห์ที่มีป้ายกำกับจากสถานะใน simulator อย่างกำหนดแน่นอน และการประเมินการจำแนกลักษณะปรากฏภายนอกแบบแยก scene family พร้อมการปฏิเสธข้อมูล unknown/OOD

## 2. ระยะเวลาการดำเนินการ
[ระบุวัน/เดือน/ปีเริ่มต้น] ถึง [วัน/เดือน/ปีสิ้นสุด]  
**หลักฐานวันที่:** [คำสั่ง/บันทึก/commit/รายงาน/หลักฐานการปฏิบัติงานที่หน่วยงานรับรอง]  
ห้ามใช้วันที่ commit เพียงอย่างเดียวแทนวันที่ผู้ยื่นเริ่มทำผลงานโดยไม่ตรวจสอบ

## 3. ความรู้ ความชำนาญงาน หรือความเชี่ยวชาญและประสบการณ์ที่ใช้
หัวข้อความรู้ที่เกี่ยวข้องกับงาน ได้แก่ การสร้างข้อมูลสังเคราะห์และ deterministic ground truth, การออกแบบ schema/metadata, การแบ่งข้อมูลระดับ scene family เพื่อป้องกัน leakage, การประมวลผลภาพและ feature extraction, การจำแนกแบบ CPU-compatible, open-set/abstention, การวิเคราะห์ความไม่แน่นอนและ confidence interval, การทดสอบซอฟต์แวร์และ data integrity  
**ผู้ยื่นต้องเลือกเฉพาะทักษะที่ตนได้ใช้จริง และแนบหลักฐานบทบาท**

## 4. สรุปสาระสำคัญ ขั้นตอนการดำเนินการ และเป้าหมาย
1. กำหนด appearance-code contract 4 กลุ่ม ได้แก่ young_green, mature_green, yellow และ brown_aging พร้อม unknown แยกต่างหาก
2. พัฒนา/ตรวจสอบ procedural scene generator และ renderer โดยบันทึก seed, scene ID, scene-family ID, label-rule version และ metadata
3. กำหนด family-disjoint train/validation/test splits
4. สร้างภาพ RGB, instance masks และ manifest ที่ตรวจสอบ hash ได้
5. ประเมิน feature baselines และ 7-nearest-neighbours พร้อม threshold สำหรับ unknown ซึ่งเลือกจาก validation เท่านั้น
6. วิเคราะห์ผลตาม illumination/occlusion และเก็บ raw predictions
7. จำกัดข้อกล่าวอ้างว่าเป็น simulator appearance codes ไม่ใช่ระดับความสุกทางชีววิทยา

## 5. ผลสำเร็จเชิงปริมาณและคุณภาพ
ผล synthetic run seed 20261231:
- 300 scene families / 1,500 scenes
- train 1,095 / validation 190 / held-out test 215 scenes
- held-out 43 families; known 172 records / unknown 43 records
- RGB moments: macro-F1 with abstention penalty 0.5755; family-cluster 95% CI 0.4937–0.6580
- known coverage 0.8198; accepted-known accuracy 0.6383
- unknown rejection 0.6279; unknown false acceptance 0.3721 (16/43)
- high-illumination macro-F1 0.492
- ใช้ simulator instance mask เป็น oracle ROI; ยังไม่ใช่ end-to-end detector

**คุณภาพ/ข้อจำกัด:** เป็นผลใน simulator เท่านั้น ไม่มีหลักฐานยืนยัน biological maturity, harvest readiness, real orchard generalization หรือการใช้งานจริง

## 6. การนำไปใช้ประโยชน์ / ผลกระทบ
**ประโยชน์ที่เกิดขึ้นและยืนยันได้จาก repository:** มี synthetic benchmark prototype, protocol, raw prediction artifact, manifest/test evidence และการวิเคราะห์ความผิดพลาดที่ทำซ้ำได้ในขอบเขตจำลอง  
**ประโยชน์ที่ยังไม่เกิด/ยังไม่มีหลักฐาน:** การใช้คัดระดับความสุกในสวนจริง การเพิ่มผลผลิต การลดต้นทุน การใช้ในระบบเก็บเกี่ยว หรือการรับรองโดยกรมฯ  
[แนบหนังสือ/รายงาน/ผู้ใช้ประโยชน์จริง เฉพาะเมื่อมี]

## 7. ความยุ่งยากและซับซ้อน
การควบคุม deterministic label และ data provenance, การป้องกัน leakage ระหว่างภาพจาก scene family เดียวกัน, การแยก known/unknown, การเลือก threshold จาก validation โดยไม่เปิด test, การรายงาน selective prediction และการควบคุมไม่ให้ simulator labels ถูกตีความเป็น biological labels

## 8. ปัญหาและอุปสรรค
- renderer ยังเป็น simplified synthetic image generation ไม่ใช่ photorealistic calibrated orchard imaging
- oracle instance-mask ROI ทำให้ไม่ใช่ end-to-end detection
- unknown false acceptance 16/43 ยังสูง
- high-illumination macro-F1 ต่ำกว่ากลุ่มอื่น
- ไม่มี real orchard data หรือ independent biological reference
- ต้องทำ independent clean-checkout reproduction และตรวจสอบ claim-to-evidence เพิ่มเติม

## 9. ข้อเสนอแนะ
พัฒนา non-oracle detection/segmentation, เพิ่มความหลากหลายด้าน geometry/texture/background/illumination, ปรับปรุง open-set rejection ด้วย validation-only, เพิ่ม independent reproduction และหากต้องการกล่าวอ้าง biological maturity ต้องมี protocol และ reference data ที่ได้รับอนุญาตจากผู้เชี่ยวชาญด้านพืชสวน/สรีรวิทยาพืช

## 10. การเผยแพร่
[ระบุเฉพาะการเผยแพร่จริง เช่น รายงาน/ประชุม/วารสาร พร้อมหลักฐาน]  
ณ วันที่จัดทำเอกสารนี้ ยังไม่มีหลักฐานการตีพิมพ์หรือการเผยแพร่ที่ได้รับการยืนยันสำหรับ promotion track นี้

## 11. ผู้มีส่วนร่วมและสัดส่วน
| ชื่อ | บทบาทที่ทำจริง | สัดส่วนที่ตกลงร่วมกัน | หลักฐาน | การรับรอง |
|---|---|---:|---|---|
| [ผู้ยื่น] | [กรอกตามหลักฐานจริง] | [ ]% | [commit/log/document] | [ลายมือชื่อ] |
| [ผู้ร่วมงาน ถ้ามี] | [กรอกตามหลักฐานจริง] | [ ]% | [หลักฐาน] | [ลายมือชื่อ] |

ห้ามกำหนดสัดส่วนหรือระบุผู้ร่วมงานโดยอนุมานจาก commit, AI assistance หรือชื่อผู้เขียนในร่าง

## เอกสารหลักฐานแนบ
- Manuscript ไทย/อังกฤษ และ protocol
- CI run 52820934589 / artifact 18270791114 / ZIP SHA-256
- Raw-artifact reanalysis report และ JSON
- Dataset manifest, prediction records, family split, metrics, figures
- Source commit, dependency/licence register, author-contribution and rights forms

**สถานะ:** TECHNICAL WORK SUMMARY DRAFT / รอผู้ยื่นและหน่วยงานยืนยันข้อมูลส่วนบุคคล บทบาท วันที่ ประโยชน์ และการอนุญาต
