# แฟ้มผลงานวิชาการมะพร้าว: หนังสือรวมผลงานเดิม 3 เรื่อง และบทความวิจัยนานาชาติ 3 เรื่อง

**เป้าหมาย:** ประกอบการประเมินตำแหน่งนักวิชาการเกษตรชำนาญการพิเศษ (ระดับความรู้ความสามารถ 3)  
**โครงสร้าง:** หนังสือภาษาไทย 1 เล่มรวมผลงานเดิมสามเรื่อง และบทความวิจัยแยกสามเรื่องสำหรับพิจารณาส่งวารสารนานาชาติ  
**สถานะ:** ต้นฉบับร่างและแผนวิจัย; ยังไม่มีผลทดลองครบ การส่งบทความ การตอบรับ หรือตีพิมพ์

## ผลงานเดิม 3 เรื่องที่ยืนยัน repository ได้

1. **การพัฒนาแบบจำลองปัญญาประดิษฐ์เพื่อจำแนกระดับความแก่ของผลมะพร้าวจากภาพถ่าย**  
   *Development of an Artificial Intelligence Model for Coconut Fruit Maturity Classification Using Image Analysis*  
   คลังต้นฉบับ: [coconut-maturity-classification-research (Private)](https://github.com/Pui89/coconut-maturity-classification-research)

2. **การพัฒนาแบบจำลองปัญญาประดิษฐ์เพื่อการตรวจจับและนับจำนวนผลมะพร้าวจากภาพถ่าย**  
   *Development of an Artificial Intelligence Model for Coconut Fruit Detection and Counting Using Image Analysis*  
   คลังต้นฉบับ: [coconut-fruit-detection-counting-research (Private)](https://github.com/Pui89/coconut-fruit-detection-counting-research)

3. **การพัฒนาระบบสนับสนุนการตัดสินใจเก็บเกี่ยวมะพร้าวโดยใช้ปัญญาประดิษฐ์และข้อมูลระดับความแก่ของผล**  
   *Development of an AI-Based Decision Support System for Coconut Harvesting Using Fruit Maturity Information*  
   คลังต้นฉบับ: [coconut-harvest-decision-support-research (Private)](https://github.com/Pui89/coconut-harvest-decision-support-research)

## ชื่อหนังสือรวม 1 เล่ม

**ภาษาไทย:** การประยุกต์ใช้ปัญญาประดิษฐ์เพื่อจำแนกระดับความแก่ ตรวจจับและนับผลมะพร้าว และสนับสนุนการตัดสินใจเก็บเกี่ยว

**English:** *Application of Artificial Intelligence for Coconut Maturity Classification, Fruit Detection and Counting, and Harvest Decision Support*

## บทความวิจัยนานาชาติ 3 เรื่อง

ต้นฉบับบทความแยกจากกันตามคำถามวิจัยของผลงานเดิมสามเรื่อง:
- บทความที่ 1: การจำแนกระดับความแก่ของผลมะพร้าวจากภาพถ่าย
- บทความที่ 2: การตรวจจับและนับจำนวนผลมะพร้าวจากภาพถ่าย
- บทความที่ 3: ระบบสนับสนุนการตัดสินใจเก็บเกี่ยวมะพร้าว

## บัญชีแหล่งที่มาผลงานเดิม

- [บัญชี repository ต้นฉบับทั้งสามและ commit ของ README ภาษาไทย](ORIGINAL_RESEARCH_REPOSITORIES_TH.md)

## รายงานผลทดสอบรวม

- [สรุปผลทดสอบเครื่องมือวิจัยทั้งสามเรื่อง: 40 ผ่าน, 0 ล้มเหลว](TEST_EXECUTION_SUMMARY_2026-12-28_TH.md)

## เอกสารในแฟ้มนี้

- [หนังสือรวมผลงานเดิมสามเรื่อง](BOOK_TH_EN_MASTER_DRAFT.md)
- [บทความวิจัยเรื่องที่ 1: การจำแนกระดับความแก่](MANUSCRIPT_1_APPEARANCE_CLASSIFICATION_TH_EN.md)
- [บทความวิจัยเรื่องที่ 2: การตรวจจับและนับผล](MANUSCRIPT_2_DETECTION_COUNTING_TH_EN.md)
- [บทความวิจัยเรื่องที่ 3: ระบบสนับสนุนการตัดสินใจ](MANUSCRIPT_3_HARVEST_DECISION_SUPPORT_TH_EN.md)
- [ทะเบียนควบคุมความครบถ้วนฉบับหลักภาษาไทย](MASTER_COMPLETENESS_REGISTER_TH.md)
- [ทะเบียนหลักฐานประกอบการประเมินตำแหน่ง](PROMOTION_EVIDENCE_AND_COMPLETENESS_REGISTER.md)

## การ implement ที่ยืนยันแล้วในงานที่ 1 และ 2

**งานที่ 1 — ตัวชี้วัดการจำแนกภาพ**
- [ตัวคำนวณ metrics](https://github.com/Pui89/coconut-maturity-classification-research/blob/main/src/classification_metrics.py)
- [ชุดทดสอบ 9 รายการ](https://github.com/Pui89/coconut-maturity-classification-research/blob/main/tests/test_classification_metrics.py)
- [รายงานผลทดสอบ: 9 ผ่าน, 0 ล้มเหลว](https://github.com/Pui89/coconut-maturity-classification-research/blob/main/reports/classification_metrics_test_run_2026-12-28.md)

**งานที่ 2 — ตัวชี้วัดการตรวจจับและนับผล**
- [ตัวคำนวณ IoU/detection/count metrics](https://github.com/Pui89/coconut-fruit-detection-counting-research/blob/main/src/detection_counting_metrics.py)
- [ชุดทดสอบ 9 รายการ](https://github.com/Pui89/coconut-fruit-detection-counting-research/blob/main/tests/test_detection_counting_metrics.py)
- [รายงานผลทดสอบ: 9 ผ่าน, 0 ล้มเหลว](https://github.com/Pui89/coconut-fruit-detection-counting-research/blob/main/reports/detection_counting_metrics_test_run_2026-12-28.md)

## การ implement ที่ยืนยันแล้วในงานที่ 3

- [โมดูลกฎสนับสนุนการตัดสินใจ](https://github.com/Pui89/coconut-harvest-decision-support-research/blob/main/src/decision_support.py)
- [ชุดทดสอบ 22 รายการ](https://github.com/Pui89/coconut-harvest-decision-support-research/blob/main/tests/test_decision_support.py)
- [บันทึกผลทดสอบ: 22 ผ่าน, 0 ล้มเหลว](https://github.com/Pui89/coconut-harvest-decision-support-research/blob/main/reports/decision_support_test_run_2026-12-28.md)

## ข้อกำหนดก่อนยื่น

- ยืนยันต้นฉบับเดิม ประวัติ commit ผู้จัดทำ สิทธิ์ข้อมูล และสัดส่วนการมีส่วนร่วม
- แยกงานในหน้าที่ราชการออกจากงานอิสระ PUI89 พร้อมหลักฐานอนุมัติและประโยชน์ต่อภารกิจ
- แก้ข้อขัดแย้งเรื่อง human annotation ในงานที่ 1 และ 2 ก่อนกำหนดวิธีวิจัยจริง
- เติมผลทดลองจริง ตาราง รูป สถิติ และเอกสารอ้างอิงที่ตรวจสอบแล้ว
- ตรวจหลักเกณฑ์และแบบประเมินฉบับปัจจุบันกับหน่วยงานบุคคล
- ตรวจ quartile ของวารสารตามฐานข้อมูล สาขา และปี รวมทั้งค่าใช้จ่ายทุกประเภทก่อนส่ง

**ข้อจำกัด:** README ของงานที่ 1 และ 2 ระบุแนวทางให้ผู้เชี่ยวชาญกำหนด/ตรวจป้ายกำกับหรือจำนวนอ้างอิง แต่กฎการดำเนินงานปัจจุบันห้ามใช้ human annotation/manual correction เป็น ground truth จึงต้องตัดสินใจเรื่องระเบียบวิธีก่อนเริ่มทดลองจริง ห้ามอ้างผลจาก synthetic data เป็นความจริงทางชีววิทยาหรือผลภาคสนาม

**การตีพิมพ์:** Q1–Q3 เป็นเป้าหมายการคัดเลือก ไม่ใช่สถานะที่รับรองแล้ว ไม่มีการรับประกันว่าจะได้ตีพิมพ์ครบสามเรื่องหรือไม่มีค่าใช้จ่ายจนกว่าจะตรวจนโยบายวารสารที่เลือก
