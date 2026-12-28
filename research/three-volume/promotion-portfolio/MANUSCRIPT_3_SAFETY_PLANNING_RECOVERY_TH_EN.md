# Manuscript 3 — Bilingual Draft Framework
## ชื่อภาษาไทย
**การวางแผนการเก็บเกี่ยวมะพร้าวด้วยหุ่นยนต์โดยคำนึงถึงความปลอดภัยและการฟื้นคืนการทำงานในสวนมะพร้าวจำลอง**

## English title
**Safety-Aware Robotic Coconut Harvest Planning and Fault Recovery in Synthetic Orchard Environments**

**Article type:** Original research article (target)  
**Status:** Manuscript framework; planner, fault-injection experiments and quantitative results remain pending.

## บทคัดย่อภาษาไทย
งานวิจัยนี้มุ่งประเมินกรอบการวางแผนงานเก็บเกี่ยวมะพร้าวในสภาพแวดล้อมจำลอง โดยให้ระบบปฏิเสธการดำเนินงานเมื่อข้อมูลด้านความปลอดภัยไม่ครบ ล้าสมัย ขัดแย้ง หรือไม่ผ่านข้อจำกัดที่กำหนด กรอบวิธีวิจัยประกอบด้วยการจำแนกอันตราย การตรวจสอบเส้นทางและระยะห่าง การกำกับการเปลี่ยนสถานะ และกลไกหยุด/ฟื้นคืนสภาวะที่อนุญาตให้ถอยกลับได้เฉพาะเมื่อเส้นทางถอยผ่านการตรวจสอบอย่างอิสระ การทดลองจะฉีดข้อผิดพลาดของเซนเซอร์ การระบุตำแหน่ง การสื่อสาร และสิ่งกีดขวาง แล้วประเมิน false-safe rate, collision rate, safe-stop rate, fault detection และ recovery success งานนี้เป็นการทดสอบในแบบจำลอง ไม่ใช่การรับรองความปลอดภัยของเครื่องจักรหรือการอนุญาตให้ทำงานจริง

## Abstract
This study evaluates a safety-aware task-planning framework for coconut harvesting in synthetic orchard environments. The system rejects execution proposals when safety inputs are missing, stale, contradictory, invalid, or outside declared constraints. The framework combines hazard modelling, path and clearance verification, guarded state transitions, and a stop/recovery mechanism that permits retreat only after an independent safety check. Sensor, localization, communication, and obstacle faults will be injected systematically. Evaluation metrics include false-safe rate, collision rate, safe-stop rate, fault-detection rate, and recovery success. This is simulation-only research and does not certify machinery or authorize physical operation.

**Keywords:** agricultural robotics; safety-aware planning; fault injection; fail-closed; recovery; synthetic orchard; collision avoidance

## 1. บทนำ / Introduction
หุ่นยนต์เก็บเกี่ยวในสวนต้องทำงานท่ามกลางใบ กิ่ง พื้นต่างระดับ สิ่งกีดขวาง และความไม่แน่นอนของตำแหน่งเป้าหมาย การวางแผนเส้นทางที่สั้นที่สุดอาจไม่ใช่เส้นทางที่ปลอดภัย การศึกษานี้จึงเน้นการกำกับการตัดสินใจและการจัดการความผิดปกติ โดยกำหนดให้ความปลอดภัยเป็นข้อจำกัดก่อนประสิทธิภาพ

## 2. วัตถุประสงค์ / Objectives
- สร้าง hazard/fault taxonomy สำหรับฉากสวนจำลอง
- ออกแบบ supervisor ที่ fail-closed เมื่อข้อมูลไม่ผ่านเกณฑ์
- เปรียบเทียบ planner ปกติกับ planner ที่มี safety constraints
- ประเมินการหยุดและ recovery ภายใต้ fault injection

## 3. วิธีการ / Methods
1. สร้าง scene families ที่มีต้น ใบ กิ่ง พื้นลาด และ exclusion zones
2. ระบุ operational constraints และ safety constraints แยกกัน
3. กำหนด states เช่น IDLE, ASSESS, PLAN, VERIFY, STOP_HOLD, STABILIZE, SAFE_RETREAT_IF_VERIFIED, REPLAN และ SUPERVISED_RESET
4. สร้าง fault injection: missing/stale sensor, NaN/Inf, frame mismatch, localization jump, communication loss, obstacle appearance, blocked retreat และ emergency stop
5. เปรียบเทียบ nominal planner กับ safety-supervised planner
6. บันทึกทุก state transition, decision, seed, constraint check และ raw log
7. ไม่มีคำสั่ง actuator จริง; retreat เป็น transition จำลองเท่านั้น

## 4. การประเมินผล / Evaluation
- collision rate และ constraint-violation count
- exclusion-zone violation rate และ minimum clearance
- false-safe rate (critical metric)
- fault detection rate และ detection latency
- safe-stop rate, recovery success, recovery time
- task completion, unnecessary stop rate, path length และ compute time
- ทดสอบ single/compound faults และ unseen scenario families

## 5. ผลการวิจัย / Results
ยังไม่มีผล path-planning/fault-injection runs ที่ตรวจสอบได้:
| Policy | Scenarios | False-safe | Collision | Safe-stop | Recovery success | Evidence |
|---|---:|---:|---:|---:|---:|---|
| Nominal baseline | — | — | — | — | — | NOT RUN |
| Fail-closed supervisor | — | — | — | — | — | NOT RUN |
| Compound-fault stress | — | — | — | — | — | NOT RUN |

## 6. อภิปรายผล / Discussion
อภิปราย trade-off ระหว่าง safety และ task completion, false positive stops, fault observability, blocked retreat, uncertainty margins และข้อจำกัดที่แบบจำลองไม่ครอบคลุมสภาพแวดล้อมจริง

## 7. สรุป / Conclusion
กรอบนี้เสนอวิธีประเมิน safety-aware planning และ recovery แบบ fail-closed ในสวนจำลอง โดยให้ความสำคัญกับ false-safe และการหยุดอย่างปลอดภัย ผลการจำลองไม่ใช่หลักฐานการรับรองความปลอดภัยหรือสมรรถนะภาคสนาม

## References — verified starting set
1. Hou, G., Chen, H., Jiang, M., & Niu, R. (2023). An overview of the application of machine vision in recognition and localization of fruit and vegetable harvesting robots. *Agriculture*, 13(9), 1814. https://doi.org/10.3390/agriculture13091814
2. Zhang, K., & Lammers, K. (2023). An automated apple harvesting robot—From system design to field evaluation. *Journal of Field Robotics*, 41(7), 2384–2400. https://doi.org/10.1002/rob.22268
3. Increasing Fruit Reachability in Semi-Structured Orchards with Tree Templates. (2025). *IFAC-PapersOnLine*, 59(23), 12–16. https://doi.org/10.1016/j.ifacol.2025.11.755
