# สรุปผลงานสำหรับแบบประเมินผลงาน — COCONUT-PROMOTION-02

**ชื่อเรื่อง:** การสร้างข้อมูลอ้างอิงความจริงสามมิติแบบกำหนดแน่นอนเพื่อระบุตำแหน่งทะลายมะพร้าวและประเมินความสามารถในการเข้าถึงของหุ่นยนต์เก็บเกี่ยว  
**English title:** Deterministic 3D Ground-Truth Generation for Coconut-Bunch Localization and Robotic Harvest Reachability Assessment  
**สถานะ:** ร่างสรุปผลงานเพื่อจัดลงแบบกรมวิชาการเกษตร — ยังไม่ใช่ฉบับลงนาม/ยื่น  
**หลักฐานหลัก:** `02_DETERMINISTIC_3D_COCONUT_GROUND_TRUTH_LOCALIZATION_REACHABILITY_TH.md`, `PROTOCOL_COCONUT_PROMOTION_02.md`, `RAW_ARTIFACT_REANALYSIS_20270102.md`

## 1. เรื่องที่นำเสนอ
การกำหนดกรอบสร้าง simulator ground truth สามมิติและประเมินการระบุตำแหน่งแบบ depth-only แยกจากการประเมิน reachability เฉพาะแบบจำลองหุ่นยนต์ โดยใช้ coordinate frames, sensor assumptions, uncertainty และ one-to-one matching ที่ประกาศชัดเจน

## 2. ระยะเวลาการดำเนินการ
[ระบุวัน/เดือน/ปีเริ่มต้น] ถึง [วัน/เดือน/ปีสิ้นสุด]  
**หลักฐานวันที่:** [คำสั่ง/บันทึก/commit/รายงาน/หลักฐานการปฏิบัติงานที่หน่วยงานรับรอง]

## 3. ความรู้ ความชำนาญงาน หรือความเชี่ยวชาญและประสบการณ์ที่ใช้
หัวข้อความรู้ที่เกี่ยวข้อง ได้แก่ geometry/coordinate frames, homogeneous transforms, pinhole camera model, RGB-D depth noise/dropout, connected-component localization, one-to-one matching, uncertainty propagation, family-cluster bootstrap, inverse kinematics, workspace/collision-checking concepts และการออกแบบ fail-closed reachability state  
ผู้ยื่นต้องยืนยันว่าทักษะใดได้ใช้จริงและแนบหลักฐานบทบาท

## 4. สรุปสาระสำคัญ ขั้นตอนการดำเนินการ และเป้าหมาย
1. กำหนด world/tree/base/camera/arm/tool frames, SI units และ transform conventions
2. สร้าง procedural scene families และ simulator target ground truth
3. สร้าง depth-only connected-component proposals จาก depth image โดยไม่ใช้ simulator instance ID ใน inference
4. ใช้ simulator truth เพื่อ scoring ภายหลัง โดยจับคู่แบบ exact maximum-cardinality one-to-one assignment ใน source runner
5. ประเมิน nominal/stress noise และ dropout, precision/recall/F1, localization error และ uncertainty coverage
6. แยก marginal axis coverage จาก joint 3D coverage
7. ตรวจ robot geometry input และคง reachability เป็น UNKNOWN หากข้อมูลไม่ครบ

## 5. ผลสำเร็จเชิงปริมาณและคุณภาพ
Synthetic run seed 20261231, 180 scene families และ held-out test 29 families ต่อเงื่อนไข:
- Nominal: TP 49, FP 135, FN 7; precision 0.2663; recall 0.8750; F1 0.4083; mean centre error 0.1519 m; p95 0.2414 m
- Stress: TP 50, FP 280, FN 6; precision 0.1515; recall 0.8929; F1 0.2591; mean centre error 0.1524 m; p95 0.2405 m
- Raw marginal axis coverage x/y/z: nominal [0.816, 0.980, 0.020]; stress [0.740, 0.880, 0.000]
- Validation-calibrated marginal coverage: nominal [0.918, 0.980, 0.898]; stress [0.980, 0.940, 1.000]
- Product-specific reachability: UNKNOWN

**Matching metadata discrepancy:** source runner at integrated commit `567a4e1b8f269dfa977e555997c99b4413ae85e1` implements exact maximum-cardinality matching, but raw JSON retains stale descriptor text “greedy one-to-one”. This mismatch is disclosed and must not be hidden.

## 6. การนำไปใช้ประโยชน์ / ผลกระทบ
**ประโยชน์ที่เกิดขึ้นและยืนยันได้:** ได้ benchmark prototype สำหรับ stress-test depth-only localization, uncertainty, false proposals และการแยก perception ออกจาก robot reachability  
**ยังไม่มีหลักฐาน:** การระบุตำแหน่งจากกล้อง RGB-D จริง ความสามารถเอื้อมถึงของหุ่นยนต์ผลิตภัณฑ์จริง อัตราเก็บเกี่ยว หรือผลประโยชน์ในสวนมะพร้าว  
[แนบหนังสือ/รายงาน/ผู้ใช้ประโยชน์จริงเมื่อมี]

## 7. ความยุ่งยากและซับซ้อน
การรักษาความสอดคล้องของ coordinate frames และ units, การสร้าง ground truth ที่ deterministic, การแยก inference ออกจาก scoring, การจับคู่หลาย candidate กับหลาย target โดยไม่เกิด duplicate assignment, การประเมิน uncertainty รายแกน และการกำหนด reachable/unreachable/unknown อย่างไม่ทำให้ unknown กลายเป็น reachable

## 8. ปัญหาและอุปสรรค
- false proposals สูง โดยเฉพาะ stress condition
- raw depth-axis uncertainty under-covered อย่างรุนแรง
- validation correction ให้ marginal coverage ไม่ใช่ joint 3D calibration
- JSON matching descriptor ไม่ตรงกับ source algorithm
- robot geometry reference ยังขาด boom/joints/tool/actuators, stabilizer geometry, mass, CoG, payload และ soil-bearing model
- ไม่มี physical RGB-D sensor หรือ robot validation

## 9. ข้อเสนอแนะ
เพิ่ม semantic association/segmentation และ sensor error models ที่อิงข้อมูลจริง, ปรับปรุง false proposal filtering โดยใช้ validation set, ตรวจ joint 3D uncertainty calibration, ทำ clean-checkout reproduction และสร้าง robot model ที่มีมิติ/มวล/เครื่องมือ/ข้อจำกัดข้อต่อครบก่อนเริ่ม reachability evaluation

## 10. การเผยแพร่
[ระบุเฉพาะการเผยแพร่จริงพร้อมหลักฐาน]  
ยังไม่มีหลักฐานการตีพิมพ์/เผยแพร่ของ promotion track นี้ที่ยืนยันแล้ว

## 11. ผู้มีส่วนร่วมและสัดส่วน
| ชื่อ | บทบาทที่ทำจริง | สัดส่วนที่ตกลงร่วมกัน | หลักฐาน | การรับรอง |
|---|---|---:|---|---|
| [ผู้ยื่น] | [กรอกตามหลักฐานจริง] | [ ]% | [commit/log/document] | [ลายมือชื่อ] |
| [ผู้ร่วมงาน ถ้ามี] | [กรอกตามหลักฐานจริง] | [ ]% | [หลักฐาน] | [ลายมือชื่อ] |

## เอกสารหลักฐานแนบ
- Manuscript ไทย/อังกฤษ และ protocol
- Raw V2 nominal/stress JSON, scenario logs, uncertainty logs
- Source runner, matching implementation, source SHA manifest
- CI run 52820934589 / artifact 18270791114 / reanalysis report
- Robot geometry assumptions and explicit UNKNOWN reachability record
- Author-contribution, rights and permission forms

**สถานะ:** TECHNICAL WORK SUMMARY DRAFT / รอข้อมูลผู้ยื่น ผู้ร่วมงาน การอนุญาต และหลักฐานภายนอก


## ผลเสริมจาก reference-arm benchmark (ไม่ใช่ผลิตภัณฑ์จริง)
จัดทำ illustrative fixed-base 3-DOF reference arm (link 1.40+1.00 m, tool 0.25 m, yaw ±90°, shoulder −20°–110°, elbow 5°–145°, base yaw height 1.20 m, assumed base 90 kg/CoG [0,0,0.55] m, outriggers 0.65 m, tool 3 kg, payload 2 kg). มวลและ CoG ไม่ได้ถูกใช้คำนวณ torque/tipping/soil bearing. จาก target grid จำลอง 100 จุด: 59 reachable ภายใต้แบบจำลอง, 41 unknown (40 IK/joint limits, 1 sampled path collision), 0 proven unreachable; workspace 392 configurations, 390 collision-free, 367 voxels. ไม่ใช่ product reachability และไม่ได้ผูกกับ target coordinates จาก V2 artifact.
