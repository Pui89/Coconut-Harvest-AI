# บัญชีแหล่งที่มาผลงานวิจัยเดิม 3 เรื่อง

**วันที่ตรวจสอบ:** 28 ธันวาคม 2026  
**วิธีตรวจสอบ:** ค้นหา GitHub repositories ที่เชื่อมต่อและอ่าน README.md ของแต่ละ repository โดยตรง  
**ข้อจำกัด:** การยืนยันชื่อเรื่องจาก README ไม่เท่ากับการตรวจสอบเนื้อหาทุกไฟล์ ประวัติการทำงาน ผู้แต่ง สิทธิ์ หรือผลการทดลองทั้งหมด

| ลำดับ | Repository ต้นฉบับ | การเข้าถึง | ชื่อภาษาไทย | ชื่อภาษาอังกฤษ | Commit ที่แก้ README ภาษาไทย |
|---|---|---|---|---|---|
| 1 | [coconut-maturity-classification-research](https://github.com/Pui89/coconut-maturity-classification-research) | Private | การพัฒนาแบบจำลองปัญญาประดิษฐ์เพื่อจำแนกระดับความแก่ของผลมะพร้าวจากภาพถ่าย | Development of an Artificial Intelligence Model for Coconut Fruit Maturity Classification Using Image Analysis | `6ac0d67f2c983a4f2d7c247be8c1cf56317acf12` |
| 2 | [coconut-fruit-detection-counting-research](https://github.com/Pui89/coconut-fruit-detection-counting-research) | Private | การพัฒนาแบบจำลองปัญญาประดิษฐ์เพื่อการตรวจจับและนับจำนวนผลมะพร้าวจากภาพถ่าย | Development of an Artificial Intelligence Model for Coconut Fruit Detection and Counting Using Image Analysis | `092c09e718fcbe3ce539684c35a78f6f2bbac545` |
| 3 | [coconut-harvest-decision-support-research](https://github.com/Pui89/coconut-harvest-decision-support-research) | Private | การพัฒนาระบบสนับสนุนการตัดสินใจเก็บเกี่ยวมะพร้าวโดยใช้ปัญญาประดิษฐ์และข้อมูลระดับความแก่ของผล | Development of an AI-Based Decision Support System for Coconut Harvesting Using Fruit Maturity Information | `4a63791a0925fae836ddda8759ecc1918f9c8fb9` |

## ระเบียบวิธีภาษาไทยที่จัดทำเพิ่ม

- งานที่ 1: [ระเบียบวิธีวิจัยภาษาไทย](https://github.com/Pui89/coconut-maturity-classification-research/blob/main/docs/research-protocol-th.md) — commit `4eefbfc52c19f66a848f0c143436eeed972d87c6`
- งานที่ 2: [ระเบียบวิธีวิจัยภาษาไทย](https://github.com/Pui89/coconut-fruit-detection-counting-research/blob/main/docs/research-protocol-th.md) — commit `4197b7f0bf70cad0e3cf7a392a1e8a26828512c3`
- งานที่ 3: [ระเบียบวิธีวิจัยภาษาไทย](https://github.com/Pui89/coconut-harvest-decision-support-research/blob/main/docs/research-protocol.md) — commit `9b70e3f1546ad40c2e8b74046502dc3f8e890db1`

## สิ่งที่ทำแล้ว

- ยืนยัน repository ทั้งสามจากรายการ repository ที่เชื่อมต่อ
- อ่าน README เดิมและดึงชื่อเรื่อง/ขอบเขตการวิจัย
- แปลและปรับ README ทั้งสามเป็นภาษาไทย โดยรักษาชื่อภาษาอังกฤษ
- ปรับหนังสือรวมและต้นฉบับบทความทั้งสามในแฟ้มผลงานให้ตรงกับชื่อและขอบเขตเดิม
- ทำเครื่องหมายข้อจำกัดที่เกี่ยวกับ human annotation, synthetic ground truth และการยืนยันผลภาคสนาม

## หลักฐาน implementation ที่เพิ่มในงานที่ 3

- โมดูลกฎสนับสนุนการตัดสินใจ: `src/decision_support.py`, Git blob SHA `249d96d55d0019a030c5e8278b69ed3f510dc946`
- ชุดทดสอบ: `tests/test_decision_support.py`, Git blob SHA `9b926fb16102c350a4ad69547f73e5405a4b7a3c`
- Schema: `schemas/decision_observation.schema.json`, Git blob SHA `f2a743ca2715fea807de24977f13e77f0833bfa6`
- รายงานการทดสอบ: `reports/decision_support_test_run_2026-12-28.md`, Git blob SHA `2b499771249718ae3c277e820b2fb544fe97a9f1`
- ผลทดสอบ 17/17 ผ่าน; ยังไม่ใช่ผลประเมิน usability หรือภาคสนาม

## สิ่งที่ยังต้องตรวจ

1. อ่านไฟล์ทั้งหมดในแต่ละ repository และทำ inventory ของ source, docs, code, configs, tests, reports และ experiment artifacts
2. ตรวจประวัติ commit และผู้จัดทำเพื่อยืนยัน contribution/authorship
3. ตรวจ license, rights, data permissions, ethics และการใช้ทรัพยากร
4. ตรวจว่ามี dataset, code, model, tests หรือผลทดลองจริงหรือไม่ ห้ามอนุมานจาก README
5. เชื่อมโยงผลงานกับหน้าที่ราชการและหลักฐานผลประโยชน์ทางเกษตร
6. ตรวจความซ้ำซ้อนและความเป็นอิสระของบทความสามเรื่อง
7. ตรวจข้อกำหนดการประเมินตำแหน่งและวารสาร Q1–Q3 ตามฐานข้อมูล/ปี/สาขาและค่าธรรมเนียม

## ข้อจำกัดด้านการเข้าถึง

ทั้งสาม repositories เป็น Private ผู้ใช้ที่ไม่มีสิทธิ์ GitHub จะไม่สามารถเปิดลิงก์ได้ แม้ URL จะถูกต้อง การตรวจสอบครั้งนี้ทำผ่านการเชื่อมต่อ GitHub ที่มีสิทธิ์เข้าถึง ไม่ได้เปลี่ยน visibility ของ repositories และไม่ได้เผยแพร่เนื้อหา private ออกสู่สาธารณะ
