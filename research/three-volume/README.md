# งานวิจัยวิศวกรรมมะพร้าวด้วยข้อมูลสังเคราะห์ — โครงการวิจัยสามเล่ม

**สถานะ:** โครงการวิจัย/วิศวกรรมด้าน simulator และ robotics ที่ดำเนินการในขอบเขตของตนเอง

เอกสารสาม volume ในโฟลเดอร์นี้กำหนดงานวิจัยด้านข้อมูลสังเคราะห์ การสร้างค่าความจริงจากแบบจำลอง การระบุตำแหน่งสามมิติ/การประเมินการเข้าถึง และการวางแผนหุ่นยนต์โดยคำนึงถึงความปลอดภัย

## ขอบเขตการวิจัย / Research scope

1. **Volume 1**
   - ไทย: การจำแนกระยะลักษณะปรากฏภายนอกของผลมะพร้าวด้วยข้อมูลภาพสังเคราะห์และการสร้างข้อมูลอ้างอิงความจริงจากแบบจำลองอย่างเป็นระบบ
   - English: *Synthetic-Data-Driven Coconut Appearance-Stage Classification with Deterministic Ground-Truth Generation*
   - [Protocol ภาษาไทย](VOLUME_1_PROTOCOL_TH.md) · [English protocol](VOLUME_1_PROTOCOL.md)
2. **Volume 2**
   - ไทย: การสร้างข้อมูลอ้างอิงความจริงสามมิติแบบกำหนดแน่นอนเพื่อระบุตำแหน่งทะลายมะพร้าวและประเมินความสามารถในการเข้าถึงของหุ่นยนต์เก็บเกี่ยว
   - English: *Deterministic 3D Ground-Truth Generation for Coconut-Bunch Localization and Robotic Harvest Reachability Assessment*
   - [Protocol ภาษาไทย](VOLUME_2_PROTOCOL_TH.md) · [English protocol](VOLUME_2_PROTOCOL.md)
3. **Volume 3**
   - ไทย: การวางแผนการเก็บเกี่ยวมะพร้าวด้วยหุ่นยนต์โดยคำนึงถึงความปลอดภัยและการฟื้นคืนการทำงานในสภาพแวดล้อมสวนจำลอง
   - English: *Safety-Aware Robotic Coconut Harvest Planning and Recovery in Synthetic Orchard Environments*
   - [Protocol ภาษาไทย](VOLUME_3_PROTOCOL_TH.md) · [English protocol](VOLUME_3_PROTOCOL.md)

## ข้อจำกัดและความถูกต้อง

- ข้อมูลจาก simulator เป็นค่าความจริงภายในแบบจำลอง ไม่ใช่ค่าความจริงทางชีววิทยาหรือผลการเกษตรภาคสนาม
- ห้ามสร้างตัวเลขผลทดลองหรือกล่าวอ้างความแม่นยำก่อนมี log ที่ตรวจสอบได้
- ใช้เครื่องมือฟรีและ local-first; ห้ามใช้บริการแบบชำระเงินหรือ Kaggle
- ห้ามใช้ human annotation/manual correction/pseudo-label เป็น ground truth ภายใต้กฎปัจจุบัน
- ตรวจสอบแหล่งที่มา ใบอนุญาต การควบคุม/แหล่งกำเนิด และ SHA-256 ของข้อมูลและ dependency
- ไม่อ้างว่าระบบผ่านการรับรองหรือพร้อมใช้งานจริง

## Manuscripts / ต้นฉบับบทความวิจัย

- [แผนความพร้อมตีพิมพ์และการดำเนินงานคู่ขนาน](PUBLICATION_READINESS_AND_PARALLEL_WORKPLAN.md)
- **Volume 1:** [English manuscript](manuscripts/VOLUME_1_MANUSCRIPT_EN.md) · [ต้นฉบับภาษาไทย](manuscripts/VOLUME_1_MANUSCRIPT_TH.md)
- **Volume 2:** [English manuscript](manuscripts/VOLUME_2_MANUSCRIPT_EN.md) · [ต้นฉบับภาษาไทย](manuscripts/VOLUME_2_MANUSCRIPT_TH.md)
- **Volume 3:** [English manuscript](manuscripts/VOLUME_3_MANUSCRIPT_EN.md) · [ต้นฉบับภาษาไทย](manuscripts/VOLUME_3_MANUSCRIPT_TH.md)

สถานะต้นฉบับทั้งหกฉบับเป็น Working Draft A ไม่ใช่ฉบับพร้อมส่งวารสาร เนื่องจากผลทดลองและหลักฐานความใหม่ทางวิชาการยังไม่ครบ

## เอกสารควบคุม

- [ทะเบียนตรวจสอบความครบถ้วนทางเทคนิค](MASTER_COMPLETENESS_AUDIT.md)
- [นโยบายตรวจสอบวารสารและค่าใช้จ่าย](JOURNAL_SCREENING_ZERO_COST_POLICY.md)
- [แผนการทดลอง](EXPERIMENT_EXECUTION_PLAN.md)

## สถานะการตีพิมพ์

บทความทั้งสามเรื่องเป็นเป้าหมายการพัฒนา ไม่ใช่สถานะตีพิมพ์ ต้องตรวจ Q1/Q2/Q3 ตามฐานข้อมูล สาขาวิชา และปีที่จัดอันดับ รวมทั้งค่าใช้จ่ายทุกประเภทก่อนส่ง ไม่มีการรับประกันการตอบรับหรือการตีพิมพ์ฟรี
