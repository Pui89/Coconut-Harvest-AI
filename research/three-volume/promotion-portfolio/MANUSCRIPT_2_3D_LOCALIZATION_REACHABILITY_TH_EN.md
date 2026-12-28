# Manuscript 2 — Bilingual Draft Framework
## ชื่อภาษาไทย
**การสร้างข้อมูลอ้างอิงสามมิติสำหรับการระบุตำแหน่งทะลายมะพร้าวและการประเมินความสามารถในการเข้าถึงของหุ่นยนต์เก็บเกี่ยว**

## English title
**Deterministic 3D Ground-Truth Generation for Coconut-Bunch Localization and Robotic Harvest Reachability Assessment**

**Article type:** Original research article (target)  
**Status:** Protocol-aligned manuscript framework; robot model, executed experiments and results are pending.

## บทคัดย่อภาษาไทย
งานวิจัยนี้เสนอกรอบการสร้างค่าความจริงสามมิติจากเรขาคณิตในสภาพแวดล้อมจำลอง เพื่อประเมินการระบุตำแหน่งทะลายมะพร้าวและแยกการมองเห็นเป้าหมายออกจากความสามารถในการเข้าถึงเชิงกล ระบบกำหนดกรอบพิกัด world, tree, camera, robot base และ tool พร้อมพารามิเตอร์กล้องและข้อมูลความลึกที่ตรวจสอบย้อนกลับได้ ค่าตำแหน่งอ้างอิงได้จาก scene graph โดยตรง ขณะที่การประเมิน reachability ต้องอาศัยแบบจำลองหุ่นยนต์ที่ระบุข้อต่อ ขีดจำกัดการเคลื่อนที่ inverse kinematics และ geometry สำหรับตรวจการชน การทดลองจะวัดความคลาดเคลื่อนสามมิติ ความครอบคลุมข้อมูลความลึก ความแม่นยำการจำแนก reachable/unreachable และ false-safe rate ผลลัพธ์จะไม่ถูกกล่าวอ้างจนกว่าจะมีแบบจำลองและผลทดสอบที่ทำซ้ำได้

## Abstract
This study proposes a simulator-grounded method for generating deterministic 3D reference coordinates to evaluate coconut-bunch localization while separating target visibility from mechanical reachability. World, tree, camera, robot-base, and tool coordinate frames are explicitly defined together with camera calibration and depth metadata. Reference positions are derived from the simulator scene graph. Reachability assessment requires a specified robot model, joint limits, inverse-kinematics solver, and collision geometry. Planned evaluation includes 3D localization error, valid-depth coverage, reachable/unreachable classification, and false-safe rate. No performance claim will be made until the robot model and reproducible experiments are available.

**Keywords:** coconut bunch; 3D localization; depth sensing; coordinate frames; reachability; collision checking; synthetic ground truth

## 1. บทนำ / Introduction
การเห็นทะลายมะพร้าวในภาพไม่ได้หมายความว่าระบบทราบตำแหน่งสามมิติอย่างแม่นยำ และการทราบตำแหน่งก็ไม่ได้หมายความว่ากลไกสามารถเข้าถึงได้โดยไม่ชน งานนี้กำหนด pipeline ที่แยกสามปัญหา ได้แก่ visibility, localization และ reachability เพื่อหลีกเลี่ยงการสรุปเกินหลักฐาน

## 2. วัตถุประสงค์ / Objectives
- สร้าง 3D reference truth จาก geometry ของ simulator
- กำหนด coordinate-frame and calibration contract ที่ตรวจสอบได้
- ประเมิน localization error ภายใต้ noise, dropout, occlusion และ calibration perturbation
- แยก reachable, unreachable และ unknown ด้วย kinematics/collision checks

## 3. วิธีการ / Methods
1. กำหนด SI units, handedness, world origin และ transform convention
2. สร้าง geometry ของต้น ใบ ทะลาย และผล พร้อม scene graph identifiers
3. กำหนด camera intrinsics/extrinsics, depth scale, invalid-depth mask และ noise model
4. สร้าง reference 3D coordinates และ uncertainty จาก simulator state
5. สร้าง robot model ที่มี link geometry, joint limits, tool frame และ collision meshes
6. ใช้ inverse kinematics/workspace sampling ร่วมกับ collision/clearance checks
7. เก็บ inputs, solver config, scene seed, predictions และ hashes

**Critical dependency:** หากยังไม่มี robot geometry และ joint limits ที่ระบุได้ การประเมิน reachability ต้องคงสถานะ NOT_EVALUABLE; ห้ามใช้ระยะเอื้อมที่คาดเดา

## 4. การประเมินผล / Evaluation
- 3D Euclidean position error (m), axis-wise error, median และ 95th percentile
- error by distance, occlusion, depth noise และ calibration perturbation
- valid-depth coverage และ abstention rate
- reachability confusion matrix, precision/recall, false-safe rate
- minimum clearance, workspace margin, solver convergence และ CPU runtime
- split by unseen tree/scene families; publish failure cases and uncertainty intervals

## 5. ผลการวิจัย / Results
ยังไม่มีการรัน robot kinematics/collision benchmark ที่ตรวจสอบได้:
| Test condition | N | Median 3D error | P95 error | Reachability F1 | False-safe | Evidence |
|---|---:|---:|---:|---:|---:|---|
| Ideal depth | — | — | — | — | — | NOT RUN |
| Noisy depth | — | — | — | — | — | NOT RUN |
| Occlusion/calibration stress | — | — | — | — | — | NOT RUN |

## 6. อภิปรายผล / Discussion
อภิปราย error propagation จาก calibration, frame mismatch, missing depth, occlusion, model uncertainty และความแตกต่างระหว่าง workspace เชิงคณิตศาสตร์กับการเข้าถึงทางกายภาพในสวนจริง

## 7. สรุป / Conclusion
งานนี้กำหนดวิธีประเมินตำแหน่งสามมิติและความสามารถในการเข้าถึงโดยไม่ปะปนกัน ผลสังเคราะห์สามารถยืนยันความถูกต้องภายในแบบจำลองที่ระบุเท่านั้น ไม่สามารถยืนยันระยะเอื้อมหรือประสิทธิภาพของหุ่นยนต์จริง

## References — verified starting set
1. Hou, G., Chen, H., Jiang, M., & Niu, R. (2023). An overview of the application of machine vision in recognition and localization of fruit and vegetable harvesting robots. *Agriculture*, 13(9), 1814. https://doi.org/10.3390/agriculture13091814
2. Zhang, K., & Lammers, K. (2023). An automated apple harvesting robot—From system design to field evaluation. *Journal of Field Robotics*, 41(7), 2384–2400. https://doi.org/10.1002/rob.22268
3. Wang, X., Kang, H., Zhou, H., Au, W., & Chen, C. (2022). Geometry-aware fruit grasping estimation for robotic harvesting in apple orchards. *Computers and Electronics in Agriculture*. Verify complete volume/pages/DOI metadata from publisher before submission.
