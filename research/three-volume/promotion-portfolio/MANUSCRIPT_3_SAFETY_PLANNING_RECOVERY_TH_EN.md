# บทความวิจัยเรื่องที่ 3: ระบบสนับสนุนการตัดสินใจเก็บเกี่ยวมะพร้าว

**สถานะ:** ต้นฉบับร่างตามขอบเขตผลงานเดิม; ยังไม่มีต้นแบบที่ผ่านการประเมินผู้ใช้หรือผลการใช้ประโยชน์  
**คลังต้นฉบับ:** `Pui89/coconut-harvest-decision-support-research` (Private)

## ชื่อเรื่อง

**ภาษาไทย:** การพัฒนาระบบสนับสนุนการตัดสินใจเก็บเกี่ยวมะพร้าวโดยใช้ปัญญาประดิษฐ์และข้อมูลระดับความแก่ของผล

**English:** *Development of an AI-Based Decision Support System for Coconut Harvesting Using Fruit Maturity Information*

## บทคัดย่อภาษาไทย

งานวิจัยนี้มุ่งออกแบบและประเมินระบบสนับสนุนการตัดสินใจเก็บเกี่ยวมะพร้าวที่ใช้ข้อมูลระดับความแก่จากแบบจำลองปัญญาประดิษฐ์ร่วมกับข้อมูลบริบทของการสังเกต ระบบมีหน้าที่จัดระเบียบข้อมูล แสดงระดับความเชื่อมั่น แจ้งเตือนข้อมูลขาดหาย ล้าสมัย หรือขัดแย้ง และจัดลำดับผลหรือทะลายที่ควรได้รับการตรวจสอบโดยผู้ใช้ ระบบต้องแยกผลทำนายของแบบจำลองออกจากผลที่มนุษย์ยืนยัน และต้องไม่อนุมัติการเก็บเกี่ยวหรือควบคุมเครื่องจักรโดยอัตโนมัติ

วิธีวิจัยประกอบด้วยการกำหนดผู้ใช้และขอบเขตการตัดสินใจ การออกแบบสัญญาข้อมูลนำเข้า/ส่งออกที่มีรุ่น การพัฒนากฎการจัดลำดับที่โปร่งใส การตรวจสอบ provenance และ uncertainty การทดสอบกรณีปกติและกรณีผิดปกติ และการประเมินการใช้งานเมื่อได้รับอนุมัติ ตัวชี้วัดที่กำหนด ได้แก่ ความถูกต้องของการตรวจสอบข้อมูล ความสอดคล้องกับกฎที่กำหนด ความครบถ้วนในการตรวจสอบย้อนกลับ เวลา/ข้อผิดพลาดของผู้ใช้ และตัวชี้วัด usability ตามแบบการศึกษาที่ได้รับอนุมัติ งานนี้ยังไม่มีผลการใช้งานจริงหรือหลักฐานว่าช่วยเพิ่มผลผลิต ลดแรงงาน หรือเพิ่มประโยชน์ทางเศรษฐกิจ จึงไม่กล่าวอ้างผลดังกล่าวก่อนมีการวัดโดยตรง

**คำสำคัญ:** มะพร้าว; ระบบสนับสนุนการตัดสินใจ; ปัญญาประดิษฐ์; ความไม่แน่นอน; การเก็บเกี่ยว

## Abstract

This study designs and evaluates an AI-based decision-support system for coconut harvest inspection and prioritization. The system combines maturity-related model outputs with observation context. It organizes records, displays confidence information, flags missing, stale, or conflicting inputs, and prioritizes fruits or bunches for human inspection. Model predictions remain distinct from human-confirmed outcomes. The system must not autonomously authorize harvesting or control harvesting machinery.

The method includes defining intended users and decision boundaries, specifying a versioned input/output contract, implementing transparent prioritization rules, validating provenance and uncertainty, testing normal and adverse input conditions, and conducting usability evaluation only after relevant approvals. Planned measures include input-validation correctness, agreement with declared rules, traceability completeness, user task time/error, and approved usability measures. No real-world adoption, yield improvement, labour reduction, or economic benefit is claimed because no direct measurement evidence is currently available.

**Keywords:** coconut; decision support system; artificial intelligence; uncertainty; harvesting

## 1. บทนำ

การตัดสินใจเก็บเกี่ยวต้องพิจารณาข้อมูลมากกว่าผลจำแนกภาพเพียงค่าเดียว ทั้งระดับความแก่ที่ประเมินได้ ความน่าเชื่อถือของข้อมูล เวลาและบริบทการสังเกต ตลอดจนข้อจำกัดของผู้ปฏิบัติงาน ระบบสนับสนุนการตัดสินใจจึงควรทำหน้าที่จัดข้อมูลและอธิบายเหตุผลของข้อเสนอแนะ โดยไม่แทนที่ผู้มีหน้าที่ตัดสินใจ

งานด้าน machine vision และหุ่นยนต์เก็บเกี่ยวชี้ให้เห็นความท้าทายของการรับรู้และระบุตำแหน่งผลผลิตในสภาพแวดล้อมซับซ้อน (Hou et al., 2023) ขณะที่ระบบเก็บเกี่ยวผลไม้เชิงหุ่นยนต์แสดงให้เห็นการประสาน perception, planning และ operation (Zhang et al., 2024) อย่างไรก็ดี งานนี้มีขอบเขตเป็นระบบสนับสนุนการตัดสินใจ ไม่ใช่ระบบควบคุมหุ่นยนต์หรือระบบอนุมัติการเก็บเกี่ยวอัตโนมัติ

## 2. วัตถุประสงค์และคำถามวิจัย

1. ออกแบบสัญญาข้อมูลที่รับผลการประเมินระดับความแก่และข้อมูลบริบทได้อย่างตรวจสอบย้อนกลับ
2. พัฒนากฎจัดลำดับการตรวจสอบที่โปร่งใสและจัดการความไม่แน่นอน
3. ประเมินความถูกต้องของการตรวจสอบข้อมูลและความสอดคล้องของระบบกับกฎ
4. ประเมินความสะดวกและข้อผิดพลาดของผู้ใช้ภายใต้การอนุมัติที่เกี่ยวข้อง

คำถามวิจัย: (ก) ผลแบบจำลองสามารถแปลงเป็น workflow ตรวจสอบที่เข้าใจและตรวจสอบย้อนกลับได้หรือไม่ (ข) การแจ้ง confidence/uncertainty/abstention ช่วยให้ระบบจัดการข้อมูลกำกวมได้ถูกต้องตามกฎหรือไม่ (ค) ผู้ใช้ทำภารกิจได้อย่างมีประสิทธิภาพและสม่ำเสมอเพียงใด

## 3. วิธีการวิจัย

### 3.1 ผู้ใช้และขอบเขตการตัดสินใจ
ระบุกลุ่มผู้ใช้ ภารกิจ ข้อมูลที่จำเป็น และจุดที่ต้องให้ผู้มีหน้าที่ตรวจสอบ ระบบเป็นเครื่องมือจัดลำดับการตรวจ ไม่อนุมัติการเก็บเกี่ยวและไม่ส่งคำสั่งควบคุมเครื่องจักร

### 3.2 สัญญาข้อมูล
กำหนด versioned observation record ประกอบด้วย observation ID, fruit/bunch ID, predicted class, confidence/calibration status, model ID/version, timestamp, capture metadata, provenance, quality flags และ abstention state ข้อมูลที่ขาดหาย ล้าสมัย ขัดแย้ง หรือไม่ผ่าน schema ต้องเข้าสู่สถานะ review/abstain ไม่แปลงเป็นคำแนะนำมั่นใจ

### 3.3 กฎการจัดลำดับ
พัฒนากฎที่เปิดเผยและปรับตั้งค่าได้ ระบุ input ที่ใช้ น้ำหนัก/เงื่อนไข รุ่นกฎ และเหตุผลของผลลัพธ์ แยก model prediction, system recommendation และ human-confirmed decision ออกจากกันอย่างชัดเจน

### 3.4 การทดสอบ
สร้าง test cases สำหรับข้อมูลปกติ ขอบเขต ขาดหาย ล้าสมัย confidence ต่ำ provenance ไม่ครบ และข้อมูลขัดแย้ง เก็บ expected outputs และ audit trail โดยใช้ synthetic/example records ที่ระบุแหล่งที่มา

### 3.5 การประเมินผู้ใช้
การทดสอบ usability หรือ workflow กับบุคคลจริงต้องผ่านการอนุมัติด้านจริยธรรม/หน่วยงานและการยินยอมที่เกี่ยวข้องก่อน ห้ามสร้างผล usability หรือความคิดเห็นผู้ใช้ขึ้นเอง

## 4. การประเมินผล

ตัวชี้วัดระบบ ได้แก่ schema validation pass rate, correct reject/abstain rate, rule agreement, traceability completeness, stale/conflict detection, audit-log completeness และ latency ตัวชี้วัดผู้ใช้ (เมื่อได้รับอนุมัติ) อาจรวม task completion rate, time-on-task, user error, comprehension และ usability questionnaire ที่กำหนดล่วงหน้า

การกล่าวอ้างว่าระบบช่วยเพิ่มผลผลิต ลดต้นทุน ลดแรงงาน หรือเพิ่มความแม่นยำในการเลือกเวลาเก็บเกี่ยว ต้องมีการศึกษาเปรียบเทียบในบริบทจริงและการวัดผลโดยตรง ซึ่งยังไม่มีหลักฐานในปัจจุบัน

## 5. ผลการวิจัยและอภิปรายผล

ส่วนนี้จะรายงานเมื่อมี prototype, test logs และการประเมินผู้ใช้ที่ได้รับอนุมัติเท่านั้น ต้องแยกผลทดสอบซอฟต์แวร์จากผลการใช้งานจริง และระบุข้อจำกัดของข้อมูลนำเข้าจากแบบจำลองจำแนก/ตรวจจับอย่างชัดเจน

## 6. สรุป

ระบบสนับสนุนการตัดสินใจมีบทบาทเชื่อมข้อมูลจากการประเมินผลมะพร้าวเข้ากับ workflow ตรวจสอบของผู้ใช้ โดยเน้นความโปร่งใส การตรวจสอบย้อนกลับ และการจัดการข้อมูลไม่แน่นอน ระบบต้องคงมนุษย์เป็นผู้ยืนยันการตัดสินใจเก็บเกี่ยว และไม่ควรกล่าวอ้างประโยชน์เชิงผลผลิตหรือเศรษฐกิจจนกว่าจะมีผลประเมินที่เหมาะสม

## เอกสารอ้างอิง

1. Hou, G., Chen, H., Jiang, M., & Niu, R. (2023). An overview of the application of machine vision in recognition and localization of fruit and vegetable harvesting robots. *Agriculture, 13*(9), 1814. https://doi.org/10.3390/agriculture13091814
2. Zhang, K., Lammers, K., Chu, P., Li, Z., & Lu, R. (2024). An automated apple harvesting robot—from system design to field evaluation. *Journal of Field Robotics, 41*(7), 2384–2400. https://doi.org/10.1002/rob.22268

**สถานะต้นฉบับ:** ร่างกรอบระบบและวิธีประเมิน; prototype integration, usability study, field use, benefit measurement และ journal-ready results ยังไม่เสร็จ
