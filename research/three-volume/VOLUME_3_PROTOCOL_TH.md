# ระเบียบวิธีวิจัย Volume 3

## ชื่อเรื่องภาษาไทย
**การวางแผนการเก็บเกี่ยวมะพร้าวด้วยหุ่นยนต์โดยคำนึงถึงความปลอดภัยและการฟื้นคืนการทำงานในสภาพแวดล้อมสวนจำลอง**

## ชื่อเรื่องภาษาอังกฤษ
*Safety-Aware Robotic Coconut Harvest Planning and Recovery in Synthetic Orchard Environments*

## คำถามวิจัยและขอบเขตของผลงาน

สถาปัตยกรรมการวางแผนและการฟื้นคืนการทำงานแบบ fail-closed สามารถปฏิเสธข้อเสนอการเก็บเกี่ยวที่ไม่ปลอดภัยหรือทำไม่ได้จริง และกลับคืนสู่สถานะปลอดภัยที่ผ่านการตรวจสอบได้ ในชุดสถานการณ์อันตรายและความขัดข้องที่ฉีดเข้าไปในสวนจำลองซึ่งทำซ้ำได้หรือไม่

นี่เป็นงานวิจัยจากการจำลองเท่านั้น ไม่ใช่การรับรองเครื่องจักร ไม่ใช่การอนุญาตให้ตัดทะลาย และไม่ใช่หลักฐานว่าการเก็บเกี่ยวทางกายภาพปลอดภัย

## สมมติฐานที่ต้องทดสอบ (ยังไม่ใช่ผลการทดลอง)

- H1: การตรวจสอบเงื่อนไขก่อนปฏิบัติงานอย่างชัดเจนและ safety margins แบบอนุรักษนิยมช่วยลดการละเมิดข้อจำกัดใน simulation เมื่อเทียบกับ planner ปกติ
- H2: การตรวจจับความขัดข้องและ state machine สำหรับ recovery ที่มี guard ช่วยปรับปรุงผล safe-stop/recovery ภายใต้ความขัดข้องของ sensor, localization และเส้นทาง
- H3: การกำหนดให้ safety input ที่ขาดหายหรือล้าสมัยนำไปสู่ STOP ช่วยลด false-safe decision เมื่อเทียบกับค่าเริ่มต้นแบบผ่อนปรน

## รายการอันตรายและความขัดข้อง

คน/สัตว์ในเขตห้ามเข้า; สายไฟฟ้าเหนือศีรษะ; ฐานไม่มั่นคงหรืออยู่บนพื้นลาด; ขีดจำกัดลม/สภาพแวดล้อม; สิ่งกีดขวางจากต้นไม้/กิ่งไม้/ภูมิประเทศ; pose ของเป้าหมายที่ไม่แน่นอน; กล้อง/depth/calibration ที่ไม่ถูกต้องหรือล้าสมัย; localization กระโดด; การสื่อสารขาดหาย; เส้นทางถูกปิดกั้น; ความขัดข้องของ joint/actuator ในแบบจำลอง; กลไกเก็บเกี่ยวไม่พร้อม; ทะลายไม่มีสิ่งรองรับหรือมีแนวโน้มตกอย่างควบคุมไม่ได้; และการเปิดใช้งาน emergency stop

## State machine ด้านความปลอดภัย

`IDLE → ASSESS → PLAN → VERIFY → SUPERVISED_REVIEW → SIMULATED_EXECUTION → COMPLETE`

เมื่อ safety input ไม่ถูกต้อง ขาดหาย ล้าสมัย ขัดแย้งกัน ไม่เป็น finite หรืออยู่นอกช่วง ต้องเปลี่ยนสถานะเป็น `STOP_HOLD` การจัดการ fault ดำเนินตามลำดับ `FAULT_DETECTED → STOP_HOLD → STABILIZE → SAFE_RETREAT_IF_VERIFIED → REPLAN → SUPERVISED_RESET` อนุญาตให้ retreat เฉพาะเมื่อมีการตรวจสอบเส้นทางถอยว่าปลอดภัยอย่างเป็นอิสระแล้วเท่านั้น มิฉะนั้นให้หยุดค้างไว้ ไม่มี state ใดสร้างคำสั่ง actuator สำหรับฮาร์ดแวร์

## วิธีดำเนินการวิจัย

1. สร้างสถานการณ์สวนและสถานะหุ่นยนต์แบบ deterministic พร้อมตำแหน่งอันตรายและ state labels ที่แน่นอน
2. แยกกำหนดเป้าหมายของภารกิจและข้อจำกัดการปฏิบัติงานออกจากข้อจำกัดด้านความปลอดภัย
3. เปรียบเทียบการวางแผนเส้นทางสั้นที่สุดแบบปกติกับการวางแผนที่คำนึงถึงข้อจำกัดและ safety supervisor แบบ fail-closed
4. ฉีด fault ณ จุดที่ควบคุมได้ และบันทึกการตรวจจับ การหยุด การทำให้เสถียร และการเปลี่ยนสถานะระหว่าง recovery
5. ประเมิน collision, clearance, การละเมิดเขตห้ามเข้า, configuration ที่ไม่เสถียร, fault ที่ตรวจไม่พบ, false-safe outputs, safe stops ที่สำเร็จ และการ recovery ที่เสร็จสมบูรณ์
6. ทดสอบ adversarial และ boundary cases ได้แก่ sensor dropout, timestamp ล้าสมัย, sensor ขัดแย้งกัน, NaN/Inf, frame mismatch, สิ่งกีดขวางเกิดขึ้นฉับพลัน, เส้นทาง retreat ถูกปิดกั้น และ fault ซ้ำ
7. ทำซ้ำด้วย fixed seeds และ scenario families ที่ไม่เคยใช้ พร้อมเก็บ raw state/action/decision logs ทุกครั้ง

## ตัวชี้วัดขั้นต่ำ

อัตรา collision, อัตราการละเมิดเขตห้ามเข้า, minimum obstacle clearance, จำนวนการละเมิดข้อจำกัด, false-safe rate, fault detection rate, safe-stop rate, recovery success rate, recovery time, task completion rate, unnecessary stop rate, path length และ computation time การตัดสินใจแบบ false-safe ถือเป็นความล้มเหลวร้ายแรงและต้องรายงานอย่างชัดเจน ห้ามซ่อนไว้ในคะแนนรวม

## Baseline และการทดลองแยกองค์ประกอบ

- planner ปกติ เทียบกับ planner ที่มี safety supervisor
- ค่าเริ่มต้นเมื่อข้อมูลหายแบบผ่อนปรน เทียบกับ fail-closed STOP (ใช้เป็น negative baseline แบบควบคุมเท่านั้น)
- ปิด recovery เทียบกับ state machine แบบ staged recovery
- สิ่งกีดขวางคงที่ เทียบกับสิ่งกีดขวางเคลื่อนที่
- fault เดี่ยว เทียบกับ compound fault
- clearance margins คงที่ เทียบกับ margins ที่เพิ่มตาม uncertainty

## หลักฐานเพื่อการทำซ้ำ

hazard taxonomy, scenario generator, safety constraints, planner implementation, คำจำกัดความ state machine, fault-injection scripts, deterministic scenario seeds, raw decision logs, collision/clearance traces, failure cases, test reports และ SHA-256 manifest

## ขอบเขตการกล่าวอ้างในการตีพิมพ์

กล่าวอ้างได้เฉพาะอันตรายที่นิยามไว้ใน simulator และผลการทดสอบ simulation ที่ดำเนินการจริงเท่านั้น ห้ามกล่าวอ้างการรับรอง functional safety การลดความเสี่ยงในโลกจริง ความเชื่อถือได้ภาคสนาม ความสำเร็จในการเก็บเกี่ยว หรือความปลอดภัยทางกายภาพ หากไม่มีการตรวจสอบทางวิศวกรรมแยกต่างหากและหลักฐานการทดสอบทางกายภาพภายใต้การกำกับดูแล


## การตรวจสอบการชนตลอด trajectory ของข้อต่อ

สำหรับ DH model และลำดับ joint waypoints ที่กำหนด ให้ interpolate configuration ระหว่างจุดด้วยขนาดก้าวสูงสุดต่อข้อต่อที่ระบุ แทน link ด้วย capsule และสิ่งกีดขวางด้วย sphere พร้อมเพิ่มรัศมีสิ่งกีดขวางตาม uncertainty margin ที่กำหนดก่อนตรวจทุก configuration ที่สุ่มตัวอย่าง ต้องเก็บตำแหน่ง collision แรก, segment fraction, จำนวน configuration ที่ตรวจ และสมมติฐานของโมเดล ผล `SAMPLED_CLEAR` หมายถึงไม่พบ collision เฉพาะ configuration ที่สุ่มตรวจเท่านั้น ไม่ใช่การพิสูจน์ swept volume แบบต่อเนื่อง ไม่ใช่ผล dynamic feasibility และไม่ใช่การยืนยันความปลอดภัยทางกายภาพ ดู `tools/swept_volume_verifier.py` และ `tests/test_swept_volume_verifier.py`


## การตรวจสอบ hazard 3D ตามเวลาและ robot-link

เพิ่ม `tools/dynamic_robot_retreat.py` สำหรับตรวจ trajectory ใน joint space ของ DH model เทียบกับ hazard ทรงกลมที่เคลื่อนที่ตามเวลา โดยถือว่า hazard active ตลอดช่วงหาก active ที่ปลายช่วงด้านใดด้านหนึ่ง แบ่งช่วง joint trajectory ตาม maximum joint increment และเพิ่มรัศมี hazardด้วยขอบเขตบนของการเคลื่อนที่ของ link, การเคลื่อนที่ของ hazard และ uncertainty margin ที่กำหนด หาก schedule ขาดหาย กรอบพิกัดผิด ข้อมูลไม่ครบ joint limit ผิด หรือเกิน sample budget จะ fail-closed เป็น `STOP_HOLD` ผล `RETREAT_VERIFIED_SAMPLED` จำกัดเฉพาะ generic capsule/sphere simulation นี้ ไม่ใช่ continuous proof, dynamics result หรือหลักฐานความปลอดภัยทางกายภาพ

สคริปต์ pilot ที่ทำซ้ำได้คือ `tools/run_dynamic_retreat_campaign.py` ใช้ generic fixture แขนสอง revolute joints, moving sphere hazards และ dense temporal reference sampler แยกต่างหาก คำสั่งรัน:

```bash
python research/three-volume/tools/run_dynamic_retreat_campaign.py --count 500 --seed 901 --output build/v3-dynamic-retreat-500.json
python -m unittest discover -s research/three-volume/tests -p "test_dynamic_robot_retreat.py" -v
```
