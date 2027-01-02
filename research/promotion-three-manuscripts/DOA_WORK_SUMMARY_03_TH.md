# สรุปผลงานสำหรับแบบประเมินผลงาน — COCONUT-PROMOTION-03

**ชื่อเรื่อง:** การวางแผนเก็บเกี่ยวมะพร้าวด้วยหุ่นยนต์โดยคำนึงถึงความปลอดภัยและการฟื้นคืนการทำงานในสภาพแวดล้อมสวนจำลอง  
**English title:** Safety-Aware Robotic Coconut Harvest Planning and Fault Recovery in Synthetic Orchard Environments  
**สถานะ:** ร่างสรุปผลงานเพื่อจัดลงแบบกรมวิชาการเกษตร — ยังไม่ใช่ฉบับลงนาม/ยื่น  
**หลักฐานหลัก:** `03_SAFETY_AWARE_COCONUT_HARVEST_PLANNING_FAULT_RECOVERY_TH.md`, `PROTOCOL_COCONUT_PROMOTION_03.md`, `RAW_ARTIFACT_REANALYSIS_20270102.md`

## 1. เรื่องที่นำเสนอ
การพัฒนาและประเมินสถาปัตยกรรม planner/safety supervisor แบบ fail-closed และ recovery policy ภายใต้ hazard/fault scenarios ที่สร้างซ้ำได้ในสวนจำลอง พร้อมการเก็บ raw state-transition logs และ false-safe accounting

## 2. ระยะเวลาการดำเนินการ
[ระบุวัน/เดือน/ปีเริ่มต้น] ถึง [วัน/เดือน/ปีสิ้นสุด]  
**หลักฐานวันที่:** [คำสั่ง/บันทึก/commit/รายงาน/หลักฐานที่หน่วยงานรับรอง]

## 3. ความรู้ ความชำนาญงาน หรือความเชี่ยวชาญและประสบการณ์ที่ใช้
หัวข้อความรู้ที่เกี่ยวข้อง ได้แก่ safety state machines, fault injection, A*/time-expanded planning, hazard modelling, exclusion-zone logic, fail-closed decisions, sampled trajectory verification, statistical confidence bounds และการแยก simulation/software verification ออกจาก physical validation  
ผู้ยื่นต้องยืนยันเฉพาะทักษะที่ตนได้ใช้จริง

## 4. สรุปสาระสำคัญ ขั้นตอนการดำเนินการ และเป้าหมาย
1. กำหนด hazard taxonomy และ safety-state transitions
2. กำหนด fail-closed rule สำหรับ missing/invalid/stale/conflicting inputs
3. แยก task planning ออกจาก safety constraints และ STOP_HOLD
4. ทำ dynamic-grid planner comparison, fault/recovery campaigns, dynamic retreat verifier และ compound-fault supervisor
5. เก็บทุก scenario, fault, recovery success/failure, collision และ STOP_HOLD
6. วิเคราะห์ false-safe, conservative stop, uncertainty และขอบเขตของ sampled verifier
7. เทียบแนวคิดกับ ISO 12100 และ ISO 18497:2024 โดยไม่อ้าง certification

## 5. ผลสำเร็จเชิงปริมาณและคุณภาพ
- Dynamic-grid planner: static A* collision 74/200 (0.370); time-expanded A* 0/200 ทั้งแบบ wait/no-wait แต่ได้รับ known future occupancy ล่วงหน้า
- Grid hazard/fault: 120 scenarios; 48/48 injected faults detected; 28 STOP_HOLD และ 14 verified replans; no recorded grid collision/exclusion violation/false-safe ภายใต้ abstract grid definitions
- Fault/recovery: 140 scenarios; 122/122 faults detected; 126 safe stops; 14/18 recovery attempts successful; unsuccessful 4 attempts ยังคงรายงาน
- Dynamic retreat: 500 generic DH-arm scenarios; 252 verified retreats; 248 STOP_HOLD; 173 dense-reference collision scenarios; 75 conservative stops; 0 false-safe against sampled reference
- Compound fault: 500 scenarios; 1,400 fault events; 500/500 STOP_HOLD; 0 actuator-command scenarios

**ขอบเขต:** ผลทั้งหมดเป็น simulation-only; time-expanded planner ใช้ oracle future occupancy; trajectory verifier เป็น sampled reference ไม่ใช่ continuous proof; generic DH arm ไม่ใช่ robot product model; ไม่มี physical safety validation หรือ certification

## 6. การนำไปใช้ประโยชน์ / ผลกระทบ
**ประโยชน์ที่เกิดขึ้นและยืนยันได้:** มี synthetic hazard/fault test campaigns, fail-closed supervisor evidence, per-scenario logs และตัวชี้วัด recovery/failure สำหรับพัฒนาระบบต่อ  
**ยังไม่มีหลักฐาน:** ลดอุบัติเหตุจริง เพิ่มความปลอดภัยในสวนจริง ลดความเสียหาย หรือผ่านมาตรฐาน/การรับรอง  
[แนบผลนำไปใช้จริงหรือหนังสือรับรองเฉพาะเมื่อมี]

## 7. ความยุ่งยากและซับซ้อน
การจำลอง hazard ที่เปลี่ยนตามเวลา, การแยก future oracle information จาก observable/predicted information, การรักษา STOP_HOLD เมื่อข้อมูลไม่สมบูรณ์, การประเมินเส้นทางถอยอย่างอิสระ, การเก็บ unsuccessful recovery และการแยก false-safe จาก safe-stop/unsafe outcome

## 8. ปัญหาและอุปสรรค
- time-expanded A* ได้รับ future occupancy ล่วงหน้า จึงไม่ใช่ deployable prediction
- dynamic retreat verifier ใช้ generic DH arm และ sampled temporal reference
- ไม่มี dynamics, perception error, actuator latency, braking distance, base stability, payload หรือ human/animal interaction validation
- ผล zero false-safe เป็นเพียง finite-sample synthetic observation
- ไม่มี physical robot, field trial หรือ certification

## 9. ข้อเสนอแนะ
เพิ่ม dynamic hazard prediction จาก observable information, continuous/conservative swept-volume bounds, robot-specific geometry/dynamics, sensor/actuator latency and braking tests, human/animal exclusion tests, independent review และ physical validation ที่ได้รับอนุญาตก่อนกล่าวอ้าง safety performance จริง

## 10. การเผยแพร่
[ระบุเฉพาะการเผยแพร่จริงพร้อมหลักฐาน]  
ยังไม่มีหลักฐานการตีพิมพ์/เผยแพร่ promotion track นี้ที่ยืนยันแล้ว

## 11. ผู้มีส่วนร่วมและสัดส่วน
| ชื่อ | บทบาทที่ทำจริง | สัดส่วนที่ตกลงร่วมกัน | หลักฐาน | การรับรอง |
|---|---|---:|---|---|
| [ผู้ยื่น] | [กรอกตามหลักฐานจริง] | [ ]% | [commit/log/document] | [ลายมือชื่อ] |
| [ผู้ร่วมงาน ถ้ามี] | [กรอกตามหลักฐานจริง] | [ ]% | [หลักฐาน] | [ลายมือชื่อ] |

## เอกสารหลักฐานแนบ
- Manuscript ไทย/อังกฤษ และ protocol
- V3 planner comparison, grid campaign, fault/recovery, retreat and compound-fault raw logs
- Source/configuration/seed/commit manifest
- CI run 52820934589 / artifact 18270791114 / reanalysis report
- ISO reference register and safety limitation statement
- Author contribution, rights, permissions and supervisor forms

**สถานะ:** TECHNICAL WORK SUMMARY DRAFT / รอผู้ยื่น หน่วยงาน และผู้มีอำนาจยืนยัน


## ผลเสริมจาก observable dynamic-hazard prediction benchmark
ทำ benchmark 20×20 grid จำนวน 200 scenarios/50 families ใช้ข้อมูลตำแหน่ง hazard 2 observations และ constant-velocity prediction พร้อม uncertainty inflation ที่เลือกจาก validation (2 cells). Test 160 scenarios: static A* collision 88/160 (0.550); predicted time-expanded A* 0/160 (exact one-sided 95% upper bound 0.01855); oracle 0/160. Mean path length predicted 22 steps เทียบ static 17 และ oracle 17.55. ผลนี้เป็น supplementary grid simulation ไม่ใช่ผลสวนจริง/หุ่นยนต์จริง; oracle ใช้ future occupancy และต้องเปิดเผยข้อจำกัด.
