# ระเบียบวิธีวิจัย Volume 2

## ชื่อเรื่องภาษาไทย
**การสร้างข้อมูลอ้างอิงความจริงสามมิติแบบกำหนดแน่นอนเพื่อระบุตำแหน่งทะลายมะพร้าวและประเมินความสามารถในการเข้าถึงของหุ่นยนต์เก็บเกี่ยว**

## ชื่อเรื่องภาษาอังกฤษ
*Deterministic 3D Ground-Truth Generation for Coconut-Bunch Localization and Robotic Harvest Reachability Assessment*

## คำถามวิจัยและขอบเขตของผลงาน

simulator สวนมะพร้าวเชิง procedural สามารถสร้างพิกัดเป้าหมายสามมิติและข้อมูลอ้างอิงพื้นที่ทำงานของหุ่นยนต์ที่ถูกต้องและทำซ้ำได้ เพื่อให้ประเมินความคลาดเคลื่อนด้าน perception/localization แยกจากความสามารถในการเข้าถึงทางกลได้หรือไม่

การมองเห็นทะลาย การประมาณตำแหน่งบนภาพ การประมาณตำแหน่งสามมิติ และการพิสูจน์ว่าหุ่นยนต์รุ่นหนึ่งสามารถเข้าถึงเป้าหมายได้อย่างปลอดภัย เป็นคนละภารกิจและต้องประเมินแยกกัน

## สมมติฐานที่ต้องทดสอบ (ยังไม่ใช่ผลการทดลอง)

- H1: เรขาคณิตของ simulator และแบบจำลองกล้อง/ความลึกที่สอบเทียบแล้วให้พิกัดอ้างอิงสามมิติแบบกำหนดแน่นอนสำหรับ benchmark การระบุตำแหน่ง
- H2: สัญญาณรบกวนของ depth ระยะทาง การบดบัง และความคลาดเคลื่อนการสอบเทียบ ส่งผลที่วัดได้ต่อ localization error และการ abstain
- H3: การวิเคราะห์ workspace และ collision อย่างชัดเจนสามารถปฏิเสธเป้าหมายที่มองเห็นได้แต่หุ่นยนต์เข้าถึงทางกลไม่ได้

## เรขาคณิตและแบบจำลองข้อมูล

ประกาศหน่วย SI, handedness ของพิกัด, จุดกำเนิดโลก, frame ของต้นไม้/ฐาน/กล้อง/เครื่องมือ, รูปแบบ transform, camera intrinsics/extrinsics, depth scale, configuration ของหุ่นยนต์, joint limits, collision meshes, footprint ของฐาน, เรขาคณิต stabilizer และ safety margins จัดเก็บตำแหน่งศูนย์กลาง/เรขาคณิตพื้นผิวของเป้าหมายที่แน่นอน bounding volume, visible mask, depth map, point cloud, sensor validity masks, camera pose, robot state, ผล workspace, สิ่งกีดขวางที่ใกล้ที่สุด และ clearance

ทุกผลลัพธ์ต้องมี frame ID, transform chain, เวอร์ชัน calibration, รูปแบบ uncertainty, seed, scene ID, เวอร์ชัน model/config และ SHA-256 ค่า unknown ต้องไม่ถูกแทนด้วยศูนย์ depth ที่ไม่ถูกต้อง ค่านอกช่วง พิกัดที่ไม่ finite หรือ calibration ที่ล้าสมัย ต้องให้ผลเป็น `NOT_EVALUABLE`

## วิธีดำเนินการวิจัย

1. สร้างต้นปาล์ม เรขาคณิตลำต้น/พุ่ม ตำแหน่งทะลาย ใบไม้ซ้อนทับ รูปแบบสวน และสภาพพื้นดินที่หลากหลาย
2. สร้างเซนเซอร์ RGB/depth เสมือนที่สอบเทียบแล้ว โดยควบคุม noise, dropout, สิ่งรบกวนคล้าย multipath และ occlusion ได้
3. สร้าง ground truth สามมิติที่แน่นอนจาก scene graph ของ simulator และส่งออก RGB, depth, masks, point cloud และ metadata
4. ประมาณตำแหน่งสามมิติด้วย baseline จาก depth อย่างน้อยหนึ่งวิธี และ baseline จาก geometry/point cloud หากทำได้บน CPU
5. สร้างแบบจำลอง kinematics ของหุ่นยนต์เฉพาะรุ่นและ collision geometry แบบอนุรักษนิยม ห้ามอนุมานความสามารถในการเข้าถึงจากความสูงของต้นไม้เพียงอย่างเดียว
6. คำนวณ reachability ด้วย inverse-kinematics/workspace feasibility ร่วมกับ collision และ clearance checks แล้วจำแนกเป็น `reachable`, `unreachable` หรือ `unknown`
7. ประเมินผลกับกลุ่มต้นไม้/ฉาก ระยะ มุมกล้อง และระดับ occlusion ที่ไม่เคยใช้ในการพัฒนา

## ตัวชี้วัดขั้นต่ำ

ความคลาดเคลื่อนตำแหน่งสามมิติแบบ Euclidean (m), ความคลาดเคลื่อนแยกแกน, median/95th percentile error, error แยกตามระยะ/occlusion, valid-depth coverage, abstention rate, confusion matrix ของ reachable/unreachable/unknown, reachability precision/recall, false-safe rate, minimum clearance, workspace margin และ runtime ต้องรายงานความคลาดเคลื่อนของ coordinate frame และ calibration แยกจากกัน

## Baseline และการทดลองแยกองค์ประกอบ

- depth ใน simulator แบบอุดมคติ เทียบกับ depth ที่มี noise
- geometry จากภาพ RGB อย่างเดียว เทียบกับ RGB-D
- intrinsics/extrinsics ที่สอบเทียบแล้ว เทียบกับค่าที่ถูกรบกวน
- point estimate เทียบกับการตัดสินใจแบบอนุรักษนิยมที่คำนึงถึง uncertainty
- reachability ที่ไม่ตรวจ collision เทียบกับแบบตรวจ collision
- workspace อย่างเดียว เทียบกับ workspace ร่วมกับ stability/clearance margins

## หลักฐานเพื่อการทำซ้ำ

scene generator, sensor model, calibration files, แผนภาพ coordinate frame, exact simulator truth, point clouds, หลักฐานที่มาของ robot URDF/CAD, kinematic/collision model, split manifest, solver settings, raw predictions, errors รายเป้าหมาย, reachability logs, tests และ SHA-256 manifest

## ขอบเขตการกล่าวอ้างในการตีพิมพ์

งานนี้เป็น benchmark เรขาคณิตสังเคราะห์ เว้นแต่จะมีการศึกษาด้วยข้อมูลอ้างอิงทางกายภาพที่จัดทำและบันทึกแยกต่างหาก งานนี้ไม่สามารถพิสูจน์ความแม่นยำการระบุตำแหน่งในโลกจริง หรือการเอื้อมถึงทางกายภาพที่ 30 เมตรได้ ขอบเขตความสูงของต้นไม้ที่ใช้ในการออกแบบไม่ใช่ workspace ที่ผ่านการยืนยันของหุ่นยนต์ที่สร้างจริง และไม่ครอบคลุมการเคลื่อนที่จริงหรือคำสั่ง actuator


## การส่งผ่านความไม่แน่นอนของตำแหน่งสามมิติ

สำหรับตำแหน่งพิกเซลที่ได้จาก depth ให้ส่งผ่าน variance ที่กำหนดของพิกัดพิกเซล ระยะ depth และ camera intrinsics ผ่าน Jacobian ของ pinhole projection เพื่อคำนวณ position covariance ขนาด 3×3 หากกำหนด camera-to-world rotation ให้หมุน covariance เข้าสู่ world frame พร้อมรายงานสมมติฐาน variance และ standard deviation ของแต่ละแกน วิธีปัจจุบันสมมติให้ input errors เป็นอิสระและใช้ linear approximation เฉพาะบริเวณ จึงยังไม่ครอบคลุม calibration errors ที่สัมพันธ์กัน, distortion, segmentation uncertainty หรือ distribution ที่ไม่ใช่ Gaussian เครื่องมือนี้ใช้วิเคราะห์ sensitivity/uncertainty ไม่ใช่หลักฐานว่า sensor จริงผ่าน calibration ดู `tools/pose_uncertainty.py` และ `tests/test_pose_uncertainty.py`
