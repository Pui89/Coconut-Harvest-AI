# PUI89-PSP-C02 — Promotion Track — Manuscript ฉบับภาษาไทย

**ชื่อเรื่อง:** การสร้างข้อมูลอ้างอิงความจริงสามมิติแบบกำหนดแน่นอนและการระบุตำแหน่งทะลายมะพร้าวจากข้อมูลความลึกที่คำนึงถึงความไม่แน่นอนในฉากสวนจำลอง    
**Permanent Research ID:** `PUI89-PSP-C02`  
**ประเภทเอกสาร:** ต้นฉบับผลงานวิจัยสำหรับพิจารณาใช้ประกอบการประเมิน/ปรับตำแหน่ง (Promotion Track)  
**ฐานต้นฉบับ:** Thai Full-text Draft D จาก `VOLUME_2_MANUSCRIPT_TH.md`  
**สถานะ:** CONDITIONAL — เนื้อหาวิจัยและผลจำลองยึดตามต้นฉบับเดิม ยังไม่ใช่ฉบับยื่นอย่างเป็นทางการจนกว่าจะตรวจเกณฑ์ของหน่วยงานและผู้เขียนยืนยัน

## ข้อมูลผู้เขียนและการใช้เอกสาร

- ผู้เขียนหลักที่เสนอ: **Nuanmanee Phromnil** — รอการยืนยันจากเจ้าตัวและผู้รับผิดชอบผลงานก่อนใช้ยื่น
- ผู้ร่วมวิจัย: ระบุเฉพาะผู้มี contribution จริงและผ่านการยืนยันตามเกณฑ์ของหน่วยงาน
- เอกสารฉบับ Promotion Track นี้ **ไม่ใส่ Olarik Surinta** ตามข้อกำหนดแยก track
- สังกัด ตำแหน่ง ORCID ทุนวิจัย จริยธรรม และคำรับรอง: ยังไม่กรอกจนกว่าจะได้รับข้อมูลจริง
- ห้ามนำรายชื่อผู้เขียนหรือ declarations จาก International Journal Track มาใช้โดยอัตโนมัติ

## ขอบเขตการใช้ประกอบการประเมิน

ต้นฉบับนี้เป็นการศึกษาจากข้อมูลสังเคราะห์และ simulator เท่านั้น ต้องใช้เกณฑ์การประเมินผลงานของหน่วยงาน/ตำแหน่งเป้าหมายฉบับที่มีผลใช้บังคับ ณ วันยื่น ตรวจความเป็นเจ้าของผลงาน บทบาทผู้เสนอ และหลักฐานการเผยแพร่/การใช้ประโยชน์ตามจริงก่อนยื่น ไม่ถือว่าการมีต้นฉบับฉบับเต็มหรือผลผ่านซอฟต์แวร์เทสต์เท่ากับผ่านเกณฑ์ผลงานทางวิชาการ

---

# Volume 2 — ร่างบทความวิจัยฉบับเต็ม (ภาษาไทย)

**ชื่อเรื่อง:** การสร้างข้อมูลอ้างอิงความจริงสามมิติแบบกำหนดแน่นอนและการระบุตำแหน่งทะลายมะพร้าวจากข้อมูลความลึกที่คำนึงถึงความไม่แน่นอนในฉากสวนจำลอง  
**สถานะเอกสาร:** ร่างบทความ Draft D — ปรับให้ตรงกับผล depth-only stress pilot และ CI artifact ล่าสุด precision และ uncertainty calibration ยังไม่เพียงพอ และ reachability ของหุ่นยนต์ผลิตภัณฑ์ยังเป็น UNKNOWN **ยังไม่อนุมัติให้ส่งวารสาร**

## บทคัดย่อ

### ที่มาและความสำคัญ
การเก็บเกี่ยวด้วยหุ่นยนต์ต้องทำมากกว่าตรวจพบผลไม้ในภาพ การตรวจจับในภาพ การระบุตำแหน่งสามมิติ และความสามารถในการเข้าถึงทางกลเป็นปัญหาคนละส่วน เป้าหมายที่มองเห็นได้อาจอยู่นอก workspace ที่หุ่นยนต์เข้าถึงได้โดยไม่ชนสิ่งกีดขวาง

### วัตถุประสงค์
เสนอ benchmark สังเคราะห์ที่สร้างเรขาคณิตเป้าหมายที่แน่นอนจาก scene graph ของ simulator และประเมินความคลาดเคลื่อนการระบุตำแหน่งสามมิติแยกจากความสามารถในการเข้าถึงของหุ่นยนต์

### วิธีการ
กำหนด coordinate frames ของ world, tree, base, camera และ tool รวมถึงหน่วย SI รูปแบบ transform การสอบเทียบ RGB-D และสถานะ depth ที่ใช้ไม่ได้ ใช้ scene seeds แบบ deterministic สร้างพิกัดและเรขาคณิตจริงของเป้าหมายจากสถานะฉากโดยตรง จากนั้นเปรียบเทียบค่าประมาณตำแหน่งกับพิกัด simulator และประเมินหุ่นยนต์รุ่นที่ระบุชัดด้วย joint limits, inverse kinematics, collision geometry, workspace constraints และ clearance margins ป้ายกำกับ reachability จำกัดเป็น reachable, unreachable หรือ unknown

### ผลการศึกษา

**ผลการทดลอง depth-only stress รอบใหม่ (seed 20261231; ยังเป็น exploratory).** ใช้ 180 scene families และ 29 held-out test families ต่อเงื่อนไข หลังแก้ matching จาก greedy เป็น exact maximum-cardinality one-to-one matching ผล nominal ได้ precision 0.266 (ช่วง family-cluster 95% 0.235–0.299), recall 0.875 (0.800–0.944), F1 0.408 (0.370–0.448) และ mean matched-centre error 0.152 ม. (0.143–0.161) ส่วน stress ได้ precision 0.152 (0.128–0.173), recall 0.893 (0.810–0.965), F1 0.259 (0.223–0.291) และ mean error 0.152 ม. (0.139–0.167) ยังมี false proposals 135 nominal และ 280 stress raw depth-axis marginal coverage ยังเป็น 0.020 และ 0.000 ตามลำดับ และ product-specific reachability ยังคง UNKNOWN

### สรุป
ผลงานที่ตั้งใจพัฒนาคือ benchmark ที่ตรวจสอบย้อนกลับได้ โดยแยก perception/localization ออกจาก mechanical feasibility และวัด false-safe reachability decisions อย่างชัดเจน ต้องมี simulator สามมิติและแบบจำลองหุ่นยนต์ที่ระบุได้ก่อนจึงจะรองรับการส่งวารสาร

**คำสำคัญ:** หุ่นยนต์เกษตร; การเก็บเกี่ยวมะพร้าว; การระบุตำแหน่งสามมิติ; ground truth; RGB-D; inverse kinematics; reachability; collision checking; synthetic benchmark

## 1. บทนำ

หุ่นยนต์เก็บเกี่ยวทางการเกษตรทำงานในสภาพแวดล้อมที่ซับซ้อน เป้าหมายอาจถูกใบ กิ่ง และผลอื่นบดบัง ระบบที่เชื่อถือได้ต้องประมาณตำแหน่งเป้าหมายใน coordinate frame ที่สอดคล้องกัน และตรวจสอบว่าฐานเคลื่อนที่กับแขนกลรุ่นที่กำหนดสามารถเข้าถึงเป้าหมายโดยไม่ชนสิ่งกีดขวางได้หรือไม่ จึงไม่ควรรวมงานเหล่านี้ไว้ในคะแนน object detection เพียงค่าเดียว

งานก่อนหน้าได้ศึกษาการประมาณ grasp pose โดยคำนึงถึงเรขาคณิตและ workspace ของสวนผลไม้ Liu และคณะ (2024) ใช้ RGB-D point-cloud obstacle geometry, แบบจำลองแขนกล Denavit–Hartenberg, Levenberg–Marquardt inverse kinematics และ Bi-RRT ในสวนจำลอง ส่วน Han และคณะ (2025) ผสาน reachability/inverse-reachability maps กับ camera/hand–eye calibration, ROS 2 และ simulated orchard ขณะที่ Zhang และคณะ (2024) รายงานระบบหุ่นยนต์เก็บแอปเปิลพร้อมการทดสอบภาคสนาม ดังนั้นการอ้าง novelty จาก RGB-D localization, DH kinematics, collision checking หรือ reachability maps โดยทั่วไปจึงไม่เพียงพอ งานนี้จำกัด contribution ที่จะทดสอบไว้ที่ deterministic scene-graph ground-truth contract, ความหมายของ coordinate transforms และ invalid-depth ที่ชัดเจน, การประเมินกับ scene families ที่กันออกจากชุดพัฒนา และการวิเคราะห์ false-safe ที่เชื่อม localization เข้ากับ feasibility เฉพาะหุ่นยนต์อย่างตรวจสอบได้ การทดสอบกล้องหรือแขนกล fixture ขนาดเล็กเพียงอย่างเดียวไม่สามารถยืนยัน contribution ดังกล่าวได้

มีงานที่เกี่ยวข้องกับมะพร้าวโดยตรงเผยแพร่แล้ว Fu และคณะ (2026) รายงานการแบ่งส่วนภาพหลายเป้าหมายในเรือนยอดมะพร้าว ครอบคลุมทะลาย ก้านทะลาย และใบ พร้อมวิธีระบุตำแหน่งจุดตัด/จุดเก็บเกี่ยวจากเรขาคณิต งานดังกล่าวใช้ภาพเรือนยอดที่ติดป้ายกำกับโดยมนุษย์และรายงานผลการแบ่งส่วนกับการระบุตำแหน่งจุดเก็บเกี่ยว โครงการนี้จะไม่นำข้อมูลหรือ annotation ดังกล่าวมาใช้ เนื่องจากนโยบายปัจจุบันกำหนด synthetic-only และไม่ใช้ human annotations อย่างไรก็ตาม งานนี้ทำให้การอ้าง novelty แบบกว้าง ๆ ว่าเป็นผู้ริเริ่ม coconut target recognition หรือ picking-point localization ไม่สามารถป้องกันได้อีกต่อไป ความแตกต่างที่อาจพิสูจน์ได้ต้องอยู่ที่ deterministic 3D scene truth, ความหมายของ camera/coordinate ที่ชัดเจน, non-oracle depth localization และ robot-specific reachability ที่มี independent false-safe accounting

### 1.1 คำถามวิจัย

simulator สวนมะพร้าวเชิง procedural สามารถสร้าง ground truth สามมิติของเป้าหมายและ workspace ของหุ่นยนต์ที่แน่นอนและทำซ้ำได้ เพื่อให้ประเมิน localization error และ mechanical reachability ที่ตรวจ collision แล้วแยกจากกันได้หรือไม่

### 1.2 วัตถุประสงค์

1. กำหนด coordinate frames หน่วย การสอบเทียบ และ transform metadata ที่ไม่กำกวม
2. สร้างเรขาคณิตเป้าหมายที่แน่นอนจากสถานะ simulator
3. จำลอง RGB-D sensing ด้วย calibration และ noise/dropout ที่ระบุชัด
4. ประเมิน 3D localization เทียบกับพิกัด simulator
5. ประเมิน reachability เฉพาะหุ่นยนต์ด้วย kinematics, joint limits, collision geometry และ clearance
6. วัด unknown และ false-safe decisions ภายใต้ occlusion, range, calibration perturbation และข้อมูลเซนเซอร์ที่ใช้ไม่ได้

### 1.3 สมมติฐาน

- H1: scene-graph truth ที่กำหนดแน่นอนให้พิกัดอ้างอิงที่ทำซ้ำได้สำหรับทดสอบ localization
- H2: ระยะ การบดบัง depth noise และ calibration perturbation ส่งผลต่อ localization error และ valid-depth coverage อย่างวัดได้
- H3: แบบจำลองหุ่นยนต์ที่ตรวจ collision สามารถแยกเป้าหมายที่ตรวจพบด้วยภาพแต่เข้าถึงทางกลไม่ได้
- H4: สถานะ unknown ช่วยลด false-safe classification เมื่อเทียบกับการบังคับตัดสินใจแบบสองค่า โดยต้องวัดผลต่อ coverage ด้วย

### 1.4 งานวิจัยที่เกี่ยวข้องและการกำหนดขอบเขต novelty

การระบุตำแหน่งผลไม้จาก RGB-D ที่มีสมรรถนะสูงมีงานวิจัยรองรับแล้ว Bhattacharya et al. (2025) รวม vision-language detection, instance segmentation และ DBSCAN โดยรายงาน mean absolute localization error 7.7 มม. จากแอปเปิล 219 ผลและทดสอบบนระบบเก็บเกี่ยวภาคสนาม Hossain et al. (2026) ผสาน YOLOv8, Mask R-CNN และ depth-aware back-projection โดยรายงาน F1 93.3% และ 86.42 FPS ส่วน Hu et al. (2026) รายงาน 3D localization 6.3 มม. ด้วย calibrated multi-view RGB-D ภายใต้ occlusion งานเหล่านี้ใช้ sensor/dataset และนิยามงานต่างกัน จึงไม่ใช่การเปรียบเทียบแบบ head-to-head แต่แสดงระดับสมรรถนะของงาน localization ที่พัฒนาแล้ว ซึ่งสูงกว่าผล depth-only baseline ปัจจุบันมาก (F1 0.427 nominal, 0.270 stress; mean error 148–159 มม.) ดังนั้นบทความนี้วางตำแหน่งเป็นการ stress-audit แบบแยก family ของ depth-only proposal failure และ pinhole uncertainty miscalibration ไม่ใช่วิธี localization ที่แม่นยำระดับ state-of-the-art สมมติฐาน contribution คือการแยก deterministic 3D simulator truth, non-oracle depth proposals, validation-only uncertainty correction และ fail-closed robot-geometry gate อย่างชัดเจน reachability ของผลิตภัณฑ์ยังคง UNKNOWN

## 2. วัสดุและวิธีการ

### 2.1 ขอบเขต benchmark

benchmark นี้เป็น simulation-only ไม่ได้ยืนยัน localization accuracy ในภาคสนาม ระยะเอื้อมทางกายภาพ ความสำเร็จในการเก็บเกี่ยว หรือการรับรองความปลอดภัย ground truth ทางเรขาคณิตถูกต้องเฉพาะภายใน simulator และ coordinate conventions ที่ประกาศไว้

### 2.2 ข้อตกลง coordinate frame

implementation ต้องประกาศ world frame และ handedness, หน่วย SI และทิศแรงโน้มถ่วง, frame ของต้นไม้/ลำต้น ฐานเคลื่อนที่ กล้อง ฐานแขนกล และ tool, ทิศทางและรูปแบบการประกอบ homogeneous transform, camera intrinsic matrix, distortion model, extrinsic transform, depth scale, valid range และ calibration version ตลอดจนลำดับ joint, joint types/limits, link geometry, footprint ฐาน, stabilizer และ tool reference point

แต่ละระเบียนต้องเก็บ transform chain และ version identifiers ทั้งหมด พิกัดที่ไม่ finite, depth ไม่ถูกต้อง, calibration ล้าสมัย หรือ frame mismatch ต้องให้ผลเป็น NOT_EVALUABLE ห้ามแทนด้วยพิกัดศูนย์ที่สร้างขึ้นเอง

### 2.3 ฉากและ ground truth แบบ deterministic

สร้างฉากเชิง procedural ที่ปรับความหลากหลายของต้นปาล์ม ลำต้น พุ่ม ตำแหน่งทะลาย เรขาคณิตกลุ่มผล การบดบังจากใบไม้ ภูมิประเทศ ระยะเป้าหมาย และตำแหน่งกล้อง ส่งออก target centre, surface geometry, bounding volume, visible mask และ scene-graph object ID ที่แน่นอน พร้อม scene-family IDs และ fixed seeds เพื่อใช้แบ่งชุดข้อมูลโดยป้องกัน leakage

### 2.4 แบบจำลองเซนเซอร์เสมือน

แบบจำลอง RGB-D ที่สอบเทียบแล้วต้องระบุ projection, intrinsics/extrinsics, depth units, quantization, noise distribution, dropout, invalid-pixel codes และ range limits แยกการทดลอง ideal-depth และ perturbed-depth ออกจากกัน renderer 2 มิติที่ใช้ depth คงที่ต่อผลในปัจจุบันไม่เพียงพอสำหรับขั้นตอนนี้ และห้ามอธิบายว่าเป็น RGB-D ground truth

### 2.5 วิธีระบุตำแหน่ง

อย่างน้อยต้องประเมิน (1) ideal-depth geometric reference baseline (2) depth-based centroid หรือ surface estimator ที่ระบุ masking ชัดเจน และ (3) point-cloud หรือ geometric fitting หากทำได้บน CPU ทุกวิธีต้องส่งออกพิกัดใน frame เดียวกัน หากประมาณไม่ได้ต้อง abstain พร้อม reason code และเก็บ raw estimates กับ error vectors รายเป้าหมาย

### 2.6 Reachability เฉพาะหุ่นยนต์

ต้องคำนวณ reachability จากแบบจำลองหุ่นยนต์หนึ่งรุ่นที่ระบุครบ หลักฐานประกอบต้องมี link dimensions, joint axes/limits, tool geometry, base pose, collision meshes และสมมติฐาน stabilizer/การรองรับน้ำหนัก solver ต้องตรวจ inverse-kinematic feasibility พร้อม collision และ clearance constraints ห้ามใช้ความสูงต้นไม้เป็นตัวแทน reachability

ป้ายกำกับประกอบด้วย:
- **reachable:** พบ configuration ที่เป็นไปได้และผ่าน collision/margin checks ทั้งหมด
- **unreachable:** solver แสดงความเป็นไปไม่ได้ภายใน model/search envelope ที่ระบุครบ
- **unknown:** แบบจำลอง solver calibration หรือหลักฐานไม่เพียงพอ

ห้ามนับ unknown เป็น reachable ต้องรายงาน false-safe rate คือสัดส่วนกรณีที่ unreachable หรือ unknown แต่ระบบกลับประกาศว่า reachable โดยแยกองค์ประกอบทั้งสอง

### 2.7 ตัวชี้วัดและการวิเคราะห์

Localization metrics ได้แก่ 3D Euclidean error, signed axis-wise error, median, 95th percentile, valid-depth coverage, abstention rate และ error แยกตาม range/occlusion/calibration condition

Reachability metrics ได้แก่ confusion matrix ของ reachable/unreachable/unknown, precision/recall สำหรับเป้าหมายที่ reachable, false-safe rate, false-unreachable rate, unknown rate, minimum clearance, workspace margin, solver runtime และ failure reasons

ช่วงความเชื่อมั่นต้อง resample ที่ระดับ scene family ส่วน calibration perturbations และ noise settings ต้องประกาศก่อนประเมิน test

### 2.8 Baselines และ ablations

เปรียบเทียบ ideal depth กับ noisy/dropout depth; RGB-only กับ RGB-D; calibration ปกติกับค่าที่ถูกรบกวน; point estimate กับ uncertainty-aware conservative decision; workspace-only กับ workspace ที่รวม collision/clearance checks; และ reachability แบบไม่มี unknown กับแบบมี unknown

### 2.9 การประมาณความไม่แน่นอนและการประเมิน workspace

เครื่องมือ pose-uncertainty ใช้ Jacobian ของ pinhole projection/unprojection เพื่อแพร่กระจายความแปรปรวนที่กำหนดให้ของ pixel, depth และ intrinsic parameters ไปยัง covariance ของตำแหน่งสามมิติ โดยอาจหมุน covariance จาก camera frame ไปยัง world frame ได้ ผลดังกล่าวเป็น first-order approximation และตั้งอยู่บนสมมติฐานความแปรปรวนขาเข้าที่กำหนด รวมถึงความเป็นอิสระของ error ตาม implementation ไม่ได้ครอบคลุม segmentation uncertainty, calibration correlations หรือ outliers ที่ไม่เป็น Gaussian โดยอัตโนมัติ จึงห้ามเรียกว่า empirically calibrated uncertainty

เครื่องมือ sampled workspace ทำ voxelization จากการสุ่ม/ไล่ค่าข้อต่อของ DH model และกรองตัวอย่างที่ชน sphere obstacles เป็นการประมาณแบบ finite sample ไม่ใช่ขอบเขต workspace ที่สมบูรณ์ และอาจพลาดบริเวณ feasible ที่แคบ ส่วน trajectory verifier ตรวจ configuration ระหว่างจุดตัวอย่างโดยประมาณ link เป็น capsule และ obstacle เป็น sphere พร้อม inflation margin ที่ประกาศไว้ ผล sampled-clear ไม่ใช่หลักฐานว่าทุกจุดบน continuous trajectory ปลอดการชน ต้องรายงาน sampling resolution และสมมติฐาน geometry ทุกครั้ง

## 3. ผลการศึกษา

การทดลอง depth-only รอบใหม่ใช้ seed 20261231 และ 180 synthetic scene families โดยมี held-out test 29 families ต่อเงื่อนไข สร้าง candidate จาก depth connected components เท่านั้น ส่วน simulator geometry ใช้เพื่อให้คะแนนแบบ one-to-one ภายใน tolerance ของ centre 0.35 ม. แก้ matching จาก candidate-order greedy เป็น exact maximum-cardinality assignment แล้วเลือกผลรวมระยะต่ำสุด เพื่อไม่ให้ candidate ก่อนหน้าจับคู่แบบเฉพาะหน้าแล้วทำให้ target อื่นจับคู่ไม่ได้ ช่วงความเชื่อมั่นใช้ family-cluster bootstrap 500 รอบ

**ตารางที่ 1 ผลการระบุตำแหน่งแบบ depth-only ภายใต้เงื่อนไข nominal และ stress**

| เงื่อนไข | Precision (95% CI) | Recall (95% CI) | F1 (95% CI) | Mean centre error (95% CI) | p95 centre error | False proposals |
|---|---:|---:|---:|---:|---:|---:|
| Nominal, σ=5 มม., dropout 5% | 0.266 (0.235–0.299) | 0.875 (0.800–0.944) | 0.408 (0.370–0.448) | 0.152 ม. (0.143–0.161) | 0.241 ม. | 135 |
| Stress, σ=20 มม., dropout 25% | 0.152 (0.128–0.173) | 0.893 (0.810–0.965) | 0.259 (0.223–0.291) | 0.152 ม. (0.139–0.167) | 0.241 ม. | 280 |

แม้ recall สูง แต่ยังมี false proposals จำนวนมาก ทำให้ precision และ F1 ไม่เพียงพอสำหรับระบบเก็บเกี่ยว raw first-order pinhole covariance มี marginal 95% axis coverage [0.816, 0.980, 0.020] สำหรับ nominal และ [0.740, 0.880, 0.000] สำหรับ stress บนแกน x/y/z แสดงว่า uncertainty บนแกน depth ยัง under-covered อย่างมากก่อน calibration

ปรับ bias และ scale โดยใช้ validation families เท่านั้น nominal validation มี matched targets 63 ตัวอย่างต่อแกน ให้ bias [0.007, 0.003, −0.140] ม. และ scale [4.37, 1.00, 3.74] ทำให้ held-out validation-calibrated marginal coverage เป็น [0.918, 0.980, 0.898] ส่วน stress validation มี matched targets 61 ตัวอย่างต่อแกน ให้ bias [0.007, −0.001, −0.129] ม. และ scale [4.76, 1.73, 2.24] ทำให้ calibrated coverage เป็น [0.980, 0.940, 1.000] ค่านี้เป็นช่วงรายแกน ไม่ใช่ joint 3D coverage และ bias/scale ที่สูงแสดงว่า raw covariance model ยังไม่เหมาะสม

preliminary base-envelope geometry reference ยังขาด boom sections/joints/tool/actuators, load-bearing stabilizer geometry, mass, centre of gravity, payload และ soil-bearing model จึงยังปิดการคำนวณ reachability และคงสถานะ product reachability เป็น **UNKNOWN**

![Figure 2. Precision, recall และ F1 ของ localization ภายใต้ depth noise ปกติและ stress](../figures/v2_localization_precision_recall.svg)

![Figure 3. Marginal uncertainty coverage ก่อนและหลัง validation-only correction](../figures/v2_uncertainty_coverage.svg)

*ภาพที่ 2–3. Marginal coverage ไม่ใช่ joint 3D coverage; calibration ใช้ validation families เท่านั้น*

### 3.1 ขอบเขตของการประเมินและ calibration

การแก้ global one-to-one assignment เปลี่ยน matching contract ดังนั้น metrics จาก greedy matcher เดิมเป็นข้อมูลประวัติและไม่นำมารวมกับผลรอบนี้ source commit ที่ทดสอบใช้ exact maximum-cardinality one-to-one assignment แล้วเลือกผลรวมระยะต่ำสุด และ regression test มีกรณีตัวอย่างที่ greedy matcher จับคู่ผิดโดยตรง **ข้อควรทราบเรื่อง metadata:** V2 JSON descriptor ที่สร้างใน run นี้ยังแสดงข้อความเก่า “greedy one-to-one” ทั้งที่ implementation ใน source commit ที่ทดสอบเป็น exact matcher อยู่แล้ว ได้แก้ข้อความ descriptor ใน branch ภายหลัง แต่ไม่ได้สร้าง benchmark artifact ใหม่จากการแก้ข้อความนี้ ผล held-out ยังแสดง false proposals สูงและ precision ต่ำ การ calibration จาก validation ช่วย marginal coverage แต่ต้องเพิ่ม scale แยกตามแกนอย่างมาก และยังไม่ยืนยัน joint 3D uncertainty calibration โดย reachability ยังคง UNKNOWN

## 4. อภิปรายผล

การทดลอง seed 20261231 มี 29 held-out families ต่อเงื่อนไขและใช้ global one-to-one matcher ที่แก้แล้ว แต่ precision ยังต่ำ (0.266 nominal; 0.152 stress) และมี false proposals 135/280 รายการ raw depth-axis coverage เท่ากับ 0.020 nominal และ 0.000 stress การปรับ validation-only ใช้ matched targets 63 และ 61 ต่อแกน แต่ depth bias และ scale ยังสูง อีกทั้ง preliminary base envelope ยังไม่เพียงพอสำหรับคำนวณ reachability

กล้องและ manipulator fixtures แสดงว่า repository มีเส้นทางคำนวณที่รันได้สำหรับ pinhole projection, depth-derived localization ภายใต้ oracle mask และ inverse kinematics ของแขนสองข้อแบบ generic คำตอบที่ตรงหรือเกือบตรงเป็นผลที่คาดได้ เพราะ fixture ใช้เรขาคณิตที่ทราบอยู่แล้ว และกรณี localization ใช้เป้าหมายสมมาตร ไม่มี noise พร้อม mask ที่อาศัย simulator point ID สิ่งเหล่านี้เป็น software checks ไม่ใช่การวัดสมรรถนะกับทะลายมะพร้าวที่ไม่ทราบตำแหน่ง

การเพิ่ม covariance propagation ทำให้สมมติฐานความไม่แน่นอนชัดเจนขึ้นและรองรับ sensitivity studies ได้ แต่ first-order covariance น่าเชื่อถือได้เท่ากับ input variances และสมมติฐาน independence เท่านั้น ไม่ได้รวม segmentation errors, camera calibration ที่มี correlation, depth discontinuities หรือ non-Gaussian outliers โดยอัตโนมัติ covariance ที่คำนวณจาก variance ที่ตั้งสมมติฐานไว้ห้ามเรียกว่า empirically calibrated uncertainty

เครื่องมือ sampled workspace และ generic DH collision เป็นโครงสร้างพื้นฐานสำหรับการทดลองเรขาคณิตที่ทำซ้ำได้ แต่ยังไม่ใช่หุ่นยนต์เก็บเกี่ยวมะพร้าวรุ่นที่เลือกจริง และยังไม่รวม links/tool/base/stabilizers ครบถ้วน การโก่งตัว โครงสร้างรับน้ำหนัก payload หรือข้อจำกัดพลวัต joint grid ที่มีจำนวนตัวอย่างจำกัดอาจพลาด feasible regions ที่แคบ เช่นเดียวกับการตรวจ collision ผ่านเฉพาะ sample ไม่ได้พิสูจน์ว่าเส้นทางต่อเนื่องระหว่าง sample ปลอดการชน trajectory checker ที่เพิ่มเข้ามาจึงเป็นเพียงเครื่องมือ screening แบบ sampled และต้องรายงานสมมติฐาน geometry กับ sampling resolution

คำถามวิจัยหลักยังไม่มีคำตอบว่า scene-graph และ coordinate-frame contract แบบ deterministic เมื่อรวมกับ uncertainty-aware localization และ robot reachability ที่ตรวจสอบได้โดยอิสระ เพิ่มคุณค่าเหนือวิธี orchard RGB-D และ reachability ที่มีอยู่หรือไม่ fixtures ปัจจุบันตอบคำถามนี้ไม่ได้ การศึกษาฉบับเต็มต้องมี 3D orchard scene graph, non-oracle target localization, sensor perturbations แบบควบคุม, robot model ที่ระบุครบ, family-held-out tests และ false-safe analysis ที่ไม่นับกรณี unknown เป็น reachable


## 5. ข้อจำกัด

camera model ปัจจุบันเป็น mathematical pinhole fixture ไม่ใช่ sensor model ที่ผ่านการตรวจสอบ การสาธิต depth localization ใช้ oracle mask และ geometry สมมาตรที่ไม่มี noise ยังไม่มี 3D orchard scene graph, non-oracle segmentation/localization, calibrated sensor-noise study, product-specific robot geometry, collision model ของ tool/base/stabilizers ที่ครบ และ independent robot validation แขน DH สองข้อเป็น generic fixture sampled workspace เป็นเพียงค่าประมาณ และ trajectory checker ใช้การสุ่มตรวจ configuration ระหว่างทางด้วย capsule/sphere geometry อย่างง่าย จึงไม่พิสูจน์ continuous reachability หรือ continuous swept-volume clearance ยังไม่จำลอง structural compliance, wind, vibration, crop motion, base stability, payload หรือ dynamic feasibility งานปัจจุบันจึงไม่รองรับข้อกล่าวอ้างระยะเอื้อมทางกายภาพหรือระยะสูงสุดเฉพาะใด ๆ


## 6. สรุป

งานปัจจุบันมี protocol และ software fixtures ที่แยก simulator truth, sensor-estimated position และ robot reachability ออกจากกัน ผล depth-only จาก 29 held-out families ต่อเงื่อนไขให้ F1 0.408 nominal และ 0.259 stress พร้อม precision ต่ำและ false proposals 135/280 รายการ raw depth-axis coverage ยังต่ำมาก การปรับ marginal coverage ยังไม่ทำให้ estimator เหมาะกับการตัดสินใจเก็บเกี่ยว ต้องปรับ segmentation/association ใช้ error model ที่สมจริง และมี robot model ผลิตภัณฑ์ครบถ้วน reachability ยังคง UNKNOWN

## คำประกาศ

ทุนวิจัย ผลประโยชน์ทับซ้อน จริยธรรม บทบาทผู้เขียน การเปิดเผยการใช้ AI และ data/code availability ต้องยืนยันจากข้อมูลจริงและนโยบายวารสาร ห้ามแต่งสังกัด ORCID ทุน หรือพันธมิตรตรวจสอบ

## ปรับปรุงการทบทวนงานที่เกี่ยวข้อง — 2026-12-29

บททบทวนของ Gao et al. (2026) จัดกรอบ perception สำหรับ harvesting robot เป็น detection/segmentation, metric 3D localization, task-relevant pose/geometry และ environment reconstruction พร้อม actionability gate ที่พิจารณาความสอดคล้องของพิกัด uncertainty อายุของข้อมูล coverage ของฉาก และระบบปลายทาง งานตรวจจับมะพร้าวและระบุตำแหน่งจุดเก็บเกี่ยวมีรายงานแล้ว (Fu et al., 2025; Fu et al., 2026) รวมถึงหุ่นยนต์ปีนต้นมะพร้าวเพื่อเก็บเกี่ยว (Zheng et al., 2024) ขณะที่ RGB-D obstacle reconstruction ร่วมกับแขนกล 6-DoF/Bi-RRT และ reachability/inverse-reachability maps ก็มีงานรองรับแล้ว (Liu et al., 2024; Han et al., 2025) จึงไม่อ้าง novelty ของการตรวจจับมะพร้าว การระบุตำแหน่งจุดเก็บเกี่ยว RGB-D mapping, DH kinematics หรือ reachability แบบทั่วไป contribution ที่อาจปกป้องได้ต้องมี deterministic 3D coordinate truth, non-oracle localization พร้อม sensor uncertainty และ robot-specific actionability/reachability พร้อม false-safe accounting หากยังไม่มีมิติจริงของหุ่นยนต์และเครื่องมือ ต้องระบุ reachability เป็น UNKNOWN

## เอกสารอ้างอิง

1. Wang, X., Kang, H., Zhou, H., Au, W., & Chen, C. (2022). Geometry-aware fruit grasping estimation for robotic harvesting in apple orchards. *Computers and Electronics in Agriculture, 193*, 106716. https://doi.org/10.1016/j.compag.2022.106716
2. Liu, Z., Sampurno, R. M., Abeyrathna, R. M. R. D., Nakaguchi, V. M., & Ahamed, T. (2024). Development of a Collision-Free Path Planning Method for a 6-DoF Orchard Harvesting Manipulator Using RGB-D Camera and Bi-RRT Algorithm. *Sensors, 24*(24), 8113. https://doi.org/10.3390/s24248113
3. Zhang, K., Lammers, K., Chu, P., Li, Z., & Lu, R. (2024). An automated apple harvesting robot—From system design to field evaluation. *Journal of Field Robotics, 41*(7), 2384–2400. https://doi.org/10.1002/rob.22268
4. Han, J.-W., Cho, J.-H., & Kim, Y.-T. (2025). Design of Fruit Harvesting Robot System Based on a Reachability and Inverse Reachability Map. *AgriEngineering, 7*(12), 417. https://doi.org/10.3390/agriengineering7120417

5. Fu, Y., Yin, X., Zheng, H., Fu, W., & Zhang, B. (2026). Multi-target recognition and picking point location for intelligent coconut picking. *Computers and Electronics in Agriculture, 243*, 111429. https://doi.org/10.1016/j.compag.2026.111429

6. Fu, Y., Zheng, H., Wang, Z., Huang, J., & Fu, W. (2025). Detection of multi-class coconut clusters for robotic picking under occlusion conditions. *International Journal of Agricultural and Biological Engineering, 18*(1), 267–278. https://doi.org/10.25165/j.ijabe.20251801.9031
7. Zheng, H., Fu, Y., Wang, Z., Yin, X., Xia, Y., & Fu, W. (2024). Design and experiment of coconut picking robot with climbing. *Smart Agricultural Technology, 9*, 100617. https://doi.org/10.1016/j.atech.2024.100617
8. Gao, L., Wang, P., Liu, L., Liu, H., Li, J., Wu, J., & Yang, X. (2026). From visual perception to actionable information for autonomous harvesting robots: A review. *Computers and Electronics in Agriculture, 254*, 112552. https://doi.org/10.1016/j.compag.2026.112552

9. Bhattacharya, S., Arunachalam, C., Zhang, K., Li, J., Lu, R., & Li, Z. (2025). Detect, segment, cluster: Apple localization for robotic harvesting in complex orchards. *Smart Agricultural Technology, 12*, 101642. https://doi.org/10.1016/j.atech.2025.101642
10. Hossain, T., Shi, P., & Kovacs, L. (2026). Dual-detector vision and depth-aware back-projection for accurate apple detection and 3D localisation for robotic harvesting. *Robotics, 15*(2), 47. https://doi.org/10.3390/robotics15020047
11. Hu, S., Sun, M., Zhao, C., & Xiong, Y. (2026). Calibration-enhanced multi-view RGB-D vision for robust recognition and 3D localization of strawberries under occlusions. *Computers and Electronics in Agriculture, 241*, 111221. https://doi.org/10.1016/j.compag.2025.111221

**หมายเหตุการตรวจอ้างอิง:** ตรวจสอบชื่อผู้เขียน ชื่อเรื่อง ปี วารสาร เล่ม/เลขบทความ และ DOI จากหน้าผู้จัดพิมพ์/ฐานข้อมูลแล้ว ให้ปรับรูปแบบตามวารสารเป้าหมายก่อนส่ง


## ภาคผนวกการปรับปรุง Draft B — 2026-12-29

ต้นฉบับภาษาไทยฉบับนี้ปรับให้สอดคล้องกับ English Draft B และเอกสาร `EXPERIMENT_PREREGISTRATION_AND_EVALUATION_MATRIX.md` โดยเพิ่มข้อกำหนด/ข้อจำกัดของเครื่องมือที่พัฒนาแล้ว และเขียนอภิปรายผลจากหลักฐานที่มีจริง ไม่ได้เพิ่มผลการทดลองใหม่หรืออ้างว่าทำ confirmatory benchmark แล้ว การผ่าน unit tests/CI เป็นหลักฐานการตรวจสอบซอฟต์แวร์ ไม่ใช่ผลพิสูจน์สมมติฐานทางวิทยาศาสตร์

**สถานะการส่งวารสาร: NO-GO** จนกว่าจะมีผล benchmark ที่ทำซ้ำได้ การตรวจสอบ novelty, provenance/licence/origin, independent reproduction, figures/tables ที่สร้างจาก raw outputs, references ที่ตรวจสอบครบ และ declarations/journal compliance ที่ผู้เขียนยืนยันตามจริง


## บันทึกปิดงานเอกสาร — 29 ธันวาคม 2026

**สถานะงานเอกสารโดย GPT:** ปิดงานเอกสารสำหรับหลักฐานที่มีอยู่ใน repository ณ รอบนี้แล้ว ต้นฉบับเป็นฉบับร่างเต็มรูปแบบที่จำกัดข้อกล่าวอ้างตามหลักฐาน ไม่ใช่ฉบับพร้อมส่งวารสารหรือบทความที่ได้รับการตอบรับ

- หลักฐาน GitHub Actions ล่าสุด: [Coconut Research CI run 52820934589](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52820934589) — สำเร็จบน source commit `0c7dd505fb6a7ac3f5e90d6782855ea86c175853`; [evidence artifact 18270791114](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52820934589/artifacts/18270791114) การรันผ่าน standard-library tests 24 รายการ และ three-volume regression tests 116 รายการ (รวม 140/140) พร้อม fresh-seed synthetic benchmark campaigns.
- CI บน source commit ที่ทดสอบรัน standard-library tool tests 24 รายการ และ three-volume regression tests 116 รายการ รวมผ่าน 140/140 พร้อม shared-data audit, render audit 800 ฉาก, integrated V1/V2/V3 campaigns, dynamic-retreat, compound-fault และ artifact โดย workflow checks ทั้ง 12 รายการสำเร็จ
- ตัวเลขในต้นฉบับจำกัดอยู่เฉพาะการทดลองนำร่องใน simulator ตามนิยามและตัวหารที่บันทึกไว้ การผ่าน CI ยืนยันเส้นทางซอฟต์แวร์และการรันจำลองที่บันทึกได้ ไม่ได้ยืนยันความถูกต้องทางชีววิทยา สมรรถนะในสวนจริง ความปลอดภัยทางกายภาพ หรือการใช้งานภายนอก simulator
- ทะเบียนวรรณกรรมและขอบเขต novelty อยู่ใน research README และ Literature & Novelty Gap Register การค้นวรรณกรรมยังไม่ใช่ systematic review แบบครบถ้วน และยังไม่ได้ตรวจ metadata ของเอกสารอ้างอิงทุกชิ้นขั้นสุดท้ายกับผู้จัดพิมพ์/Crossref

**สถานะส่งวารสารยังเป็น NO-GO** งานต่อไปต้องอาศัยผลวิจัยใหม่หรือการยืนยันจากผู้เขียน/วารสาร ไม่ใช่เพียงการแก้ถ้อยคำ ได้แก่ การปิด experimental gates ของแต่ละเล่ม การทำซ้ำจาก clean checkout โดยอิสระ การตรวจ provenance/licence/origin แบบครบถ้วน การทบทวนวรรณกรรมอย่างเป็นระบบ การตรวจ references ขั้นสุดท้าย การตรวจ scope/ranking/fees/template ของวารสารเป้าหมาย และการยืนยัน declarations โดยผู้เขียน ห้ามแต่ง affiliation, funding, ethics approval, ORCID หรือ conflict of interest
