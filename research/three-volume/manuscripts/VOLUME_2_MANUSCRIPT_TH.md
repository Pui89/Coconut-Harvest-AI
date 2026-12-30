# Volume 2 — ร่างบทความวิจัยฉบับเต็ม (ภาษาไทย)

**ชื่อเรื่อง:** การสร้างข้อมูลอ้างอิงความจริงสามมิติแบบกำหนดแน่นอนและการระบุตำแหน่งทะลายมะพร้าวจากข้อมูลความลึกที่คำนึงถึงความไม่แน่นอนในฉากสวนจำลอง  
**สถานะเอกสาร:** ร่างบทความ Draft C — ปรับให้ตรงกับผล depth-only stress pilot และ CI artifact ล่าสุด precision และ uncertainty calibration ยังไม่เพียงพอ และ reachability ของหุ่นยนต์ผลิตภัณฑ์ยังเป็น UNKNOWN **ยังไม่อนุมัติให้ส่งวารสาร**

## บทคัดย่อ

### ที่มาและความสำคัญ
การเก็บเกี่ยวด้วยหุ่นยนต์ต้องทำมากกว่าตรวจพบผลไม้ในภาพ การตรวจจับในภาพ การระบุตำแหน่งสามมิติ และความสามารถในการเข้าถึงทางกลเป็นปัญหาคนละส่วน เป้าหมายที่มองเห็นได้อาจอยู่นอก workspace ที่หุ่นยนต์เข้าถึงได้โดยไม่ชนสิ่งกีดขวาง

### วัตถุประสงค์
เสนอ benchmark สังเคราะห์ที่สร้างเรขาคณิตเป้าหมายที่แน่นอนจาก scene graph ของ simulator และประเมินความคลาดเคลื่อนการระบุตำแหน่งสามมิติแยกจากความสามารถในการเข้าถึงของหุ่นยนต์

### วิธีการ
กำหนด coordinate frames ของ world, tree, base, camera และ tool รวมถึงหน่วย SI รูปแบบ transform การสอบเทียบ RGB-D และสถานะ depth ที่ใช้ไม่ได้ ใช้ scene seeds แบบ deterministic สร้างพิกัดและเรขาคณิตจริงของเป้าหมายจากสถานะฉากโดยตรง จากนั้นเปรียบเทียบค่าประมาณตำแหน่งกับพิกัด simulator และประเมินหุ่นยนต์รุ่นที่ระบุชัดด้วย joint limits, inverse kinematics, collision geometry, workspace constraints และ clearance margins ป้ายกำกับ reachability จำกัดเป็น reachable, unreachable หรือ unknown

### ผลการศึกษา

**ผลนำร่อง depth-only stress test (ยังไม่ใช่การทดลองยืนยันผล).** ใช้ 180 scene families และ 29 held-out test families ต่อเงื่อนไข ภายใต้ depth noise ปกติ (σ=5 มม.; dropout 5%) ระบบได้ precision 0.280 (ช่วง family-cluster 95% 0.238–0.323), recall 0.900 (0.814–0.979), F1 0.427 (0.372–0.481) และ mean matched-centre error 0.148 ม. (0.141–0.159) ใน stress (σ=20 มม.; dropout 25%) ได้ precision 0.160 (0.139–0.181), recall 0.883 (0.800–0.963), F1 0.270 (0.239–0.302) และ mean error 0.159 ม. (0.152–0.174) raw covariance มี marginal 95% coverage บนแกน depth เท่ากับศูนย์ การปรับ bias/scale จาก validation-only เพิ่ม marginal coverage แต่ใช้ matched validation 37 และ 44 targets ต่อแกนและมี depth bias สูง มี preliminary base-envelope study เชื่อมแล้ว แต่ boom, tool, load-bearing stabilizer, mass, COG และ payload geometry ยังขาด จึงคง reachability เป็น UNKNOWN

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

### 2.7 การประมาณความไม่แน่นอนและการประเมิน workspace

เครื่องมือ pose-uncertainty ใช้ Jacobian ของ pinhole projection/unprojection เพื่อแพร่กระจายความแปรปรวนที่กำหนดให้ของ pixel, depth และ intrinsic parameters ไปยัง covariance ของตำแหน่งสามมิติ โดยอาจหมุน covariance จาก camera frame ไปยัง world frame ได้ ผลดังกล่าวเป็น first-order approximation และตั้งอยู่บนสมมติฐานความแปรปรวนขาเข้าที่กำหนด รวมถึงความเป็นอิสระของ error ตาม implementation ไม่ได้ครอบคลุม segmentation uncertainty, calibration correlations หรือ outliers ที่ไม่เป็น Gaussian โดยอัตโนมัติ จึงห้ามเรียกว่า empirically calibrated uncertainty

เครื่องมือ sampled workspace ทำ voxelization จากการสุ่ม/ไล่ค่าข้อต่อของ DH model และกรองตัวอย่างที่ชน sphere obstacles เป็นการประมาณแบบ finite sample ไม่ใช่ขอบเขต workspace ที่สมบูรณ์ และอาจพลาดบริเวณ feasible ที่แคบ ส่วน trajectory verifier ตรวจ configuration ระหว่างจุดตัวอย่างโดยประมาณ link เป็น capsule และ obstacle เป็น sphere พร้อม inflation margin ที่ประกาศไว้ ผล sampled-clear ไม่ใช่หลักฐานว่าทุกจุดบน continuous trajectory ปลอดการชน ต้องรายงาน sampling resolution และสมมติฐาน geometry ทุกครั้ง

## 3. ผลการศึกษา

การทดลอง depth-only multi-target ใช้ 180 synthetic scene families และ 29 held-out test families ต่อเงื่อนไข ระหว่าง inference สร้าง candidate จาก connected components ของ depth เท่านั้น ส่วน geometry จาก simulator ใช้เพื่อให้คะแนนแบบ one-to-one ภายใน tolerance ของ centre 0.35 ม. ทำ family-cluster bootstrap 500 รอบจาก 29 test families

| เงื่อนไข | Precision (95% CI) | Recall (95% CI) | F1 (95% CI) | Mean centre error (95% CI) | p95 centre error |
|---|---:|---:|---:|---:|---:|
| Nominal, σ=5 มม., dropout 5% | 0.280 (0.238–0.323) | 0.900 (0.814–0.979) | 0.427 (0.372–0.481) | 0.148 ม. (0.141–0.159) | 0.194 ม. |
| Stress, σ=20 มม., dropout 25% | 0.160 (0.139–0.181) | 0.883 (0.800–0.963) | 0.270 (0.239–0.302) | 0.159 ม. (0.152–0.174) | 0.236 ม. |

แม้ recall สูง แต่มี false proposals จำนวนมาก (139 nominal และ 279 stress) ทำให้ precision และ F1 ยังไม่เพียงพอสำหรับระบบเก็บเกี่ยว covariance แบบ pinhole first-order เดิมมี raw marginal 95% coverage [0.833, 0.981, 0.000] บนแกน x/y/z สำหรับ nominal และ [0.679, 0.849, 0.000] สำหรับ stress แสดง bias อย่างมากบนแกน depth

ปรับ bias และ scale โดยใช้ validation families เท่านั้น nominal validation มี matched targets 37 ตัวอย่างต่อแกน ให้ bias [0.010, −0.005, −0.133] ม. และ scale [5.53, 1.00, 7.90] ทำให้ held-out marginal coverage เป็น [1.000, 0.981, 1.000] ส่วน stress validation มี matched targets 44 ตัวอย่างต่อแกน ให้ bias [−0.003, −0.001, −0.132] ม. และ scale [4.99, 2.20, 1.21] ทำให้ held-out coverage เป็น [0.981, 0.981, 0.906] ค่านี้เป็นช่วงรายแกน ไม่ใช่ joint 3D coverage และ bias/scale ที่สูงแสดงว่า covariance model เดิมยังไม่ calibrated

เชื่อม preliminary base-envelope geometry reference จาก PUI89 coconut-crawler study แล้ว ได้แก่ stowed length 2.4–2.8 ม., width 1.35–1.60 ม., height 1.65–1.95 ม., deployed stabilizer width 2.8–3.6 ม. และ ground clearance 0.35–0.50 ม. อย่างไรก็ตาม boom sections/joints/tool/actuators, load-bearing stabilizer geometry, mass, centre of gravity, payload และ soil-bearing model ยังขาด แหล่งข้อมูลยังเป็น preliminary และไม่ frozen for manufacture จึงปิดการคำนวณ reachability และคงสถานะ UNKNOWN

![Figure 2. Precision, recall และ F1 ของ localization ภายใต้ depth noise ปกติและ stress](../figures/v2_localization_precision_recall.svg)

![Figure 3. Marginal uncertainty coverage ก่อนและหลัง validation-only correction](../figures/v2_uncertainty_coverage.svg)

*ภาพที่ 2–3. Marginal coverage ไม่ใช่ joint 3D coverage; calibration ใช้ validation families เท่านั้น*

### 3.x การตรวจสถิติภายหลังแบบ family-level

นำผลทดสอบที่เก็บไว้กลับมาวิเคราะห์ด้วย family-cluster bootstrap จำนวน 10,000 ครั้ง โดยจำกัดการประเมิน localization ไว้ที่ test set ซึ่งมี 29 held-out families ต่อเงื่อนไข ภาวะ nominal มี precision 0.280 (ช่วง 95%: 0.238–0.323), recall 0.900 (0.814–0.979), F1 0.427 (0.372–0.481) และ false proposals 139 รายการ (เฉลี่ย 4.79 ต่อ test family) ช่วง bootstrap ของ matched 3D error เท่ากับ 0.141–0.159 เมตร ภาวะ stress มี precision 0.160 (0.139–0.181), recall 0.883 (0.800–0.963), F1 0.270 (0.239–0.302) และ false proposals 279 รายการ (เฉลี่ย 9.62 ต่อ test family) โดยช่วงของ matched error เท่ากับ 0.152–0.174 เมตร raw depth-axis 95% marginal coverage ยังคงเป็น 0/54 ใน nominal และ 0/53 ใน stress ส่วน validation-calibrated marginal coverage เท่ากับ 54/54, 53/54 และ 54/54 สำหรับแกน x/y/z ใน nominal และ 52/53, 52/53 และ 48/53 ใน stress ผลเหล่านี้เป็น marginal รายแกนจากตัวอย่างขนาดเล็ก ไม่ใช่ joint 3D calibration และ reachability ยังคงเป็น UNKNOWN

## 4. อภิปรายผล

ผลนำร่อง V2 ขยายเป็น 29 held-out families ต่อเงื่อนไข แต่ precision ยังต่ำ (0.280 nominal; 0.160 stress) และ raw depth-axis coverage ยังเป็นศูนย์ การปรับ validation-only ใช้ 37–44 matched targets ต่อแกน แต่ depth bias และ scale ยังสูง อีกทั้ง preliminary base envelope ยังไม่เพียงพอสำหรับคำนวณ reachability

กล้องและ manipulator fixtures แสดงว่า repository มีเส้นทางคำนวณที่รันได้สำหรับ pinhole projection, depth-derived localization ภายใต้ oracle mask และ inverse kinematics ของแขนสองข้อแบบ generic คำตอบที่ตรงหรือเกือบตรงเป็นผลที่คาดได้ เพราะ fixture ใช้เรขาคณิตที่ทราบอยู่แล้ว และกรณี localization ใช้เป้าหมายสมมาตร ไม่มี noise พร้อม mask ที่อาศัย simulator point ID สิ่งเหล่านี้เป็น software checks ไม่ใช่การวัดสมรรถนะกับทะลายมะพร้าวที่ไม่ทราบตำแหน่ง

การเพิ่ม covariance propagation ทำให้สมมติฐานความไม่แน่นอนชัดเจนขึ้นและรองรับ sensitivity studies ได้ แต่ first-order covariance น่าเชื่อถือได้เท่ากับ input variances และสมมติฐาน independence เท่านั้น ไม่ได้รวม segmentation errors, camera calibration ที่มี correlation, depth discontinuities หรือ non-Gaussian outliers โดยอัตโนมัติ covariance ที่คำนวณจาก variance ที่ตั้งสมมติฐานไว้ห้ามเรียกว่า empirically calibrated uncertainty

เครื่องมือ sampled workspace และ generic DH collision เป็นโครงสร้างพื้นฐานสำหรับการทดลองเรขาคณิตที่ทำซ้ำได้ แต่ยังไม่ใช่หุ่นยนต์เก็บเกี่ยวมะพร้าวรุ่นที่เลือกจริง และยังไม่รวม links/tool/base/stabilizers ครบถ้วน การโก่งตัว โครงสร้างรับน้ำหนัก payload หรือข้อจำกัดพลวัต joint grid ที่มีจำนวนตัวอย่างจำกัดอาจพลาด feasible regions ที่แคบ เช่นเดียวกับการตรวจ collision ผ่านเฉพาะ sample ไม่ได้พิสูจน์ว่าเส้นทางต่อเนื่องระหว่าง sample ปลอดการชน trajectory checker ที่เพิ่มเข้ามาจึงเป็นเพียงเครื่องมือ screening แบบ sampled และต้องรายงานสมมติฐาน geometry กับ sampling resolution

คำถามวิจัยหลักยังไม่มีคำตอบว่า scene-graph และ coordinate-frame contract แบบ deterministic เมื่อรวมกับ uncertainty-aware localization และ robot reachability ที่ตรวจสอบได้โดยอิสระ เพิ่มคุณค่าเหนือวิธี orchard RGB-D และ reachability ที่มีอยู่หรือไม่ fixtures ปัจจุบันตอบคำถามนี้ไม่ได้ การศึกษาฉบับเต็มต้องมี 3D orchard scene graph, non-oracle target localization, sensor perturbations แบบควบคุม, robot model ที่ระบุครบ, family-held-out tests และ false-safe analysis ที่ไม่นับกรณี unknown เป็น reachable


## 5. ข้อจำกัด

camera model ปัจจุบันเป็น mathematical pinhole fixture ไม่ใช่ sensor model ที่ผ่านการตรวจสอบ การสาธิต depth localization ใช้ oracle mask และ geometry สมมาตรที่ไม่มี noise ยังไม่มี 3D orchard scene graph, non-oracle segmentation/localization, calibrated sensor-noise study, product-specific robot geometry, collision model ของ tool/base/stabilizers ที่ครบ และ independent robot validation แขน DH สองข้อเป็น generic fixture sampled workspace เป็นเพียงค่าประมาณ และ trajectory checker ใช้การสุ่มตรวจ configuration ระหว่างทางด้วย capsule/sphere geometry อย่างง่าย จึงไม่พิสูจน์ continuous reachability หรือ continuous swept-volume clearance ยังไม่จำลอง structural compliance, wind, vibration, crop motion, base stability, payload หรือ dynamic feasibility งานปัจจุบันจึงไม่รองรับข้อกล่าวอ้างระยะเอื้อมทางกายภาพหรือระยะสูงสุดเฉพาะใด ๆ


## 6. สรุป

งานปัจจุบันมี protocol และ software fixtures ที่แยก simulator truth, sensor-estimated position และ robot reachability ออกจากกัน ผล depth-only จาก 29 held-out families ให้ F1 0.427 nominal และ 0.270 stress พร้อม false proposals จำนวนมากและ raw depth-axis coverage เป็นศูนย์ การปรับ marginal coverage ยังไม่ทำให้ estimator เหมาะกับการตัดสินใจเก็บเกี่ยว ต้องปรับ segmentation/association ใช้ error model ที่สมจริง และมี robot model ผลิตภัณฑ์ครบถ้วน reachability ยังคง UNKNOWN


### 2.9 อุปกรณ์ สภาพแวดล้อมคอมพิวเตอร์ และซอฟต์แวร์ที่ใช้จริง

งานนี้เป็นการศึกษาด้านคอมพิวเตอร์/การจำลอง ไม่ได้อ้างว่าใช้หุ่นยนต์เก็บเกี่ยวมะพร้าวจริงในสวน ชุดเซนเซอร์ภาคสนาม หรือเครื่องมือวัดที่สอบเทียบแล้วในการทดลองที่รายงานอยู่ รุ่น CPU, RAM, GPU/VRAM และพื้นที่จัดเก็บของ GitHub-hosted runner ในแต่ละ run ยัง **NOT VERIFIED จากหลักฐานที่เชื่อมโยงไว้ในต้นฉบับฉบับนี้** และจะไม่นำสเปกเครื่องพัฒนาของเจ้าของโครงการมาแทนเครื่องที่รัน CI โดยไม่มีหลักฐาน

| รายการ | ข้อเท็จจริงตามหลักฐานที่มี | สถานะ |
|---|---|---|
| หุ่นยนต์/กลไกเก็บเกี่ยวจริง | ไม่ได้ใช้หุ่นยนต์ผลิตภัณฑ์จริงใน campaign ที่รายงาน | NOT APPLICABLE สำหรับการทดลองซอฟต์แวร์นี้ |
| กล้อง/เซนเซอร์วัดระยะจริง | ไม่มีการอ้างผลวัดจากกล้องหรือ depth sensor จริง | NOT APPLICABLE |
| CPU / RAM / GPU ของเครื่องรัน | ต้องอ่านจาก environment report ของ CI run ที่อ้างอิง ยังไม่ระบุโดยไม่มีรายงาน | NOT VERIFIED |
| ระบบปฏิบัติการ/สถาปัตยกรรม | runner จัดการโดย CI ต้องผูกเวอร์ชัน image กับ run artifact | NOT VERIFIED |
| Python / runtime | ต้องยืนยันจาก environment report และ dependency manifest ของ run | NOT VERIFIED |
| Simulator / renderer / libraries | ต้องระบุเวอร์ชันจริงและเชื่อมกับ commit/run ใน software manifest | NOT VERIFIED |
| โปรแกรม CAD / วิศวกรรมกายภาพ | ไม่ได้ใช้สร้างผล benchmark เชิงคำนวณที่รายงานในบทความนี้ | NOT APPLICABLE |

บัญชีซอฟต์แวร์สำหรับส่งวารสารต้องระบุชื่อ package, version ที่แน่นอน, license, การตรวจแหล่งที่มา/ต้นกำเนิด และ run ที่ใช้จริง การมีโปรแกรมอยู่ใน repository หรือในเครื่องพัฒนาไม่ใช่หลักฐานว่าใช้โปรแกรมนั้นในการทดลอง

### 2.10 ชุดข้อมูล แหล่งที่มา และการจัดการข้อมูล

ระเบียนที่ประเมินเป็นข้อมูลสังเคราะห์ที่สร้างจาก simulator ขอบเขตของ ground truth คือสถานะ simulator และกฎการสร้างข้อมูลที่ระบุเวอร์ชันเท่านั้น บทความนี้ไม่ได้อ้างว่ามีชุดภาพสวนจริงที่ผ่านการตรวจสิทธิ์ การวัดชีววิทยาอ้างอิง หรือ ground truth ที่มนุษย์ติดป้ายกำกับ ชุดข้อมูลฉบับส่งวารสารต้องมี manifest ระบุ generator version, scene-family IDs, seeds, split, จำนวนระเบียน, schema, hashes, ระเบียนที่ตัดออก และผลตรวจสิทธิ์/แหล่งที่มาของ assets หรือ dependencies ทุกไฟล์ จนกว่าจะมี manifest ที่ตรึงและตรวจครบ ให้ถือว่า provenance และความพร้อมในการเผยแพร่ข้อมูลเป็น **NOT VERIFIED**

### 2.11 ระเบียบวิธีทดลองและหลักฐานการทำซ้ำ

ผลนำร่องที่รายงานเป็น exploratory และใช้ได้เฉพาะการกระจายสถานการณ์สังเคราะห์ที่ระบุไว้ ชุดหลักฐานสำหรับทำซ้ำฉบับสมบูรณ์ต้องเชื่อมทุกตารางและรูปกับ (1) commit SHA (2) workflow/run ID (3) คำสั่งและ configuration (4) รายการ seed (5) hash ของ input/split manifest (6) raw prediction หรือ event log (7) analysis script และ (8) checksum ของ artifact ให้ใช้หลักฐานเฉพาะ run เป็นแหล่งอ้างอิงหลัก และตรวจตัวเลขในบทความกับไฟล์ดิบก่อนส่งวารสาร ข้อความนี้ไม่ได้หมายความว่ามีการ rerun หรือ independent reproduction ที่ยังไม่มีหลักฐาน

### 2.12 การรายงานสถิติและหน่วยวิเคราะห์

ใช้ scene family / hazard family เป็นหน่วย cluster เมื่อรายงาน family-level resampling ห้ามถือภาพ เป้าหมาย หรือ scenario variants ที่อยู่ใน family เดียวกันเป็นตัวอย่างอิสระ ช่วงความเชื่อมั่นและค่า p ใช้ได้ภายใต้ benchmark สังเคราะห์และวิธีวิเคราะห์ที่กำหนดเท่านั้น ไม่ยืนยัน external validity การวิเคราะห์ภายหลังต้องระบุว่าเป็น post-hoc หากเปลี่ยน threshold, metric, เกณฑ์ตัดข้อมูล หรือวิธีวิเคราะห์หลังเห็นผล test ต้องเปิดเผยอย่างชัดเจน

### 2.13 ทะเบียนหลักฐานรูปภาพและตาราง

| รายการ | เนื้อหา | หลักฐานที่ต้องตรวจ |
|---|---|---|
| Figure 1–6 ตามที่อ้างในต้นฉบับ | กราฟผล SVG ที่เชื่อมจาก manuscript | ตรวจว่าไฟล์ SVG มีจริงตรง path สร้างจาก raw outputs ของ run ที่อ้าง และมี checksum |
| ตารางผลทดลอง | ตัวเลขในส่วนผลการศึกษา | ตรวจทุกค่ากับ raw outputs, ตัวหาร และ analysis scripts |
| แผนภาพ workflow/architecture | แผนภาพแนวคิด หากมี | ระบุว่าเป็นแผนภาพการออกแบบ ไม่ใช่ผลทดลอง |
| ตัวอย่างภาพสังเคราะห์ | ภาพที่สร้างจาก generator หากเพิ่ม | ระบุชัดว่าเป็น synthetic และบันทึก generator/seed |

ในขณะนี้เอกสารนี้ยัง **ไม่ได้ยืนยันไฟล์รูปที่เชื่อมใน Markdown** การมี image reference ไม่ได้พิสูจน์ว่าไฟล์มีอยู่ เป็นรุ่นล่าสุด หรือสอดคล้องกับ run ที่รายงาน ห้ามใช้กราฟตัวอย่างหรือตัวเลขสมมติมาแทนรูปที่ขาด

### 2.14 เอกสารเสริมและชุดหลักฐานทำซ้ำ

เอกสารเสริมที่ต้องจัดเตรียม ได้แก่ (S1) dataset schema/data dictionary (S2) generator และ label-rule specification (S3) frozen split manifest และ hashes (S4) software/dependency พร้อม license/provenance manifest (S5) hardware/runner environment report ต่อ run (S6) commands/configurations/seeds (S7) raw predictions หรือ event logs (S8) metric/statistical analysis scripts (S9) figure-generation scripts และ checksums และ (S10) CI logs กับ artifact index รายการที่ยังไม่มีจริงต้องระบุ NOT RUN หรือ NOT VERIFIED ห้ามเขียนเสมือนแนบไว้แล้ว

## รายการตรวจอภิปรายผลและสรุปอย่างเป็นระบบ

ส่วนอภิปรายผลต้องตอบคำถามวิจัยจากหลักฐานที่รายงาน เปรียบเทียบเฉพาะงานเดิมที่ตรวจสอบแล้ว อธิบายผลลบและ failure modes และแยก exploratory ออกจาก confirmatory ห้ามเพิ่มผลใหม่ที่ไม่รายงาน ส่วนข้อจำกัดต้องระบุ fidelity ของ simulator, sampling, ความเสี่ยง leakage, oracle/privileged inputs, การขาด independent reproduction และการไม่ผ่าน physical validation ส่วนสรุปต้องกล่าวเฉพาะสิ่งที่ผลจำลองรองรับและระบุสิ่งที่ยังไม่ทราบ รายการนี้เป็นข้อกำหนดด้านบรรณาธิการ ไม่ใช่ผลการทดลองใหม่


### การตีความหลักฐานเฉพาะหัวข้อ — C02

งานนี้แยกการระบุตำแหน่งเป้าหมายออกจากความสามารถเชิงกลในการเข้าถึง ผลนำร่อง depth-only มี precision/F1 ต่ำ จำนวน false proposals สูง และ raw marginal 95% coverage บนแกน depth เป็นศูนย์ การปรับด้วย validation ช่วย marginal axis coverage แต่ไม่ได้ยืนยัน joint 3D calibration ค่า base envelope เบื้องต้นยังไม่ใช่แบบจำลองหุ่นยนต์เก็บเกี่ยวที่สมบูรณ์ เนื่องจาก boom, joints, tool, actuators, stabilizer load path, mass, centre of gravity, payload, soil interaction และ collision geometry ยังไม่ครบ จึงต้องคงสถานะ product-specific reachability เป็น **UNKNOWN** ห้ามนำ metric localization ไปแทนอัตราความสำเร็จในการเข้าถึง


## การขยายกรอบวิทยาศาสตร์และระเบียบวิธี — C02

### 1.5 สิ่งที่ศึกษาและค่าประมาณเป้าหมาย

งานนี้แยกคำถามสองข้อออกจากกัน ได้แก่ ระบบประมาณตำแหน่งเป้าหมายได้ที่ใด และเครื่องจักรแบบใดสามารถเข้าถึงเป้าหมายนั้นได้จริง ความคลาดเคลื่อนตำแหน่งเป็นตัวชี้วัดของ estimator ส่วน reachability เป็นเงื่อนไขความเป็นไปได้ที่ขึ้นกับ geometry ของหุ่นยนต์ ขีดจำกัดข้อต่อ tool envelope แบบจำลองการชน ตำแหน่งฐาน สถานะ stabilizer น้ำหนักบรรทุก และข้อจำกัดสภาพแวดล้อม ความคลาดเคลื่อนต่ำไม่ได้พิสูจน์ว่าเข้าถึงได้ และผล reachability ของหุ่นยนต์หนึ่งแบบไม่สามารถนำไปใช้กับอีกแบบได้

ค่าประมาณหลักด้าน localization คือการกระจายของ position error ใน scene families ที่กันไว้ทดสอบ ภายใต้ sensor model และ coordinate-frame contract ที่ประกาศไว้ ส่วน reachability จะรายงานได้เมื่อมี robot configuration ที่ระบุครบและ feasibility checker ที่ผ่านการตรวจแยกต่างหาก เนื่องจาก geometry และพารามิเตอร์เชิงกลของผลิตภัณฑ์ยังไม่ครบ สถานะ product-level reachability จึงต้องเป็น UNKNOWN ไม่ใช่อนุมานจาก simulator ทั่วไป

### 1.6 สัญญาพิกัดและการวัด

ทุกตำแหน่งต้องระบุ frame, หน่วย, ทิศแกน, handedness, timestamp และที่มาของ transform อย่างชัดเจน ต้นฉบับต้องแยก orchard/world, robot base, sensor optical, target และ tool frames การประกอบ transform ต้องตรวจสอบได้ จุดที่มีค่าตัวเลขสมเหตุสมผลแต่ใช้ frame ผิดถือว่าไม่ถูกต้อง ground truth ของเป้าหมายมาจาก geometry ที่กำหนดแน่นอนใน simulator ส่วน sensor observation เกิดจาก virtual-sensor model และห้ามใช้แทน ground truth

ระเบียนข้อมูลควรมี scene-family/scene IDs, target ID, world-frame truth, sensor-frame observation, estimated pose, transform chain, sensor-noise parameters, occlusion, range, timestamp, robot configuration ID และ validity flags ค่าที่ขาดหาย ล้าสมัย หรือไม่ถูกต้องต้องเก็บเป็น failure cases อย่างชัดเจน ไม่ลบทิ้งโดยไม่มีรายงาน

### 2.15 Pipeline localization และความเป็นธรรมของ baseline

ทุกวิธีต้องรับ sensor observations, coordinate conventions, target definitions และ train/validation/test partitions ชุดเดียวกัน baseline ควรมี estimator เชิงเรขาคณิตหรือ depth-only, estimator ที่จัดการ outlier อย่างระบุวิธี และ oracle upper bound เฉพาะเมื่อทำเครื่องหมายชัดเจน การปรับพารามิเตอร์ทำจาก validation families เท่านั้น ห้ามใช้ test เลือก threshold, filter size, depth correction หรือ model variant ต้องรายงานการกระจาย error และ failure rate ไม่ใช่เฉพาะค่าเฉลี่ย

### 2.16 นิยาม reachability เฉพาะหุ่นยนต์

สำหรับ robot configuration q, target pose x, tool geometry G, obstacles O และ operational constraints C ให้ reachability เป็น conjunction ของ inverse-kinematic feasibility, joint-limit compliance, collision-free swept volume, ความเป็นไปได้ของ approach/retreat, base/stabilizer support, payload/torque limits และ safety-zone compliance หากองค์ประกอบที่จำเป็นข้อใดไม่ทราบ ผลรวมระดับผลิตภัณฑ์ต้องเป็น UNKNOWN แขนกลสองข้อต่อทั่วไปใช้ทดสอบ unit tests ของ algorithm ได้ แต่ต้องระบุว่าเป็น generic-fixture feasibility และห้ามถ่ายโอนผลไปยังผลิตภัณฑ์เก็บเกี่ยวมะพร้าว

### 2.17 ตัวชี้วัดและการตีความทางสถิติ

การประเมิน localization ควรรายงาน axis-wise bias และ absolute error, Euclidean position error, median และ upper quantiles, failure-to-estimate, outlier rate และ coverage ทั้ง marginal และ joint สำหรับ uncertainty intervals ค่า coverage 95% แยกแต่ละแกนไม่ได้หมายความว่า joint 3D coverage เท่ากับ 95% หากมีขั้นตอน target proposal ให้รายงาน precision/recall/F1 พร้อม matching tolerance ที่แน่นอน ตัวชี้วัด reachability ในอนาคตต้องมี false-reachable และ false-unreachable rates สมมติฐาน collision checker และสัดส่วน UNKNOWN การ resampling ต้องทำระดับ family เมื่อ scenes มีแหล่งกำเนิดร่วมกัน

### 3.1 การอ่านผล pilot ปัจจุบัน

ผล depth-only pilot ที่มี precision/F1 ต่ำและ false proposals สูง แสดงว่าขั้นตอน proposal ยังเลือกเป้าหมายได้ไม่ดีพอ ค่า raw marginal 95% depth-axis coverage ที่เป็นศูนย์เป็นสัญญาณ calibration failure ภายใต้ configuration ที่ประเมิน การแก้ไขที่เลือกจาก validation แล้วทำให้ marginal coverage ดีขึ้น ไม่ได้พิสูจน์ joint 3D calibration และห้ามอธิบายว่าเป็นวิธีแก้ทั่วไป ผลนี้ชี้ให้เห็นความจำเป็นของ sensor modelling และ calibration analysis ที่ดีขึ้น แต่ไม่ใช่หลักฐานเกี่ยวกับกล้อง depth จริงหรือแขนเก็บเกี่ยวที่ทำงานได้

### 4.1 การส่งผ่านความไม่แน่นอนไปสู่ข้อจำกัดเชิงวิศวกรรม

การวิเคราะห์ต่อไปควรส่งผ่าน target-position uncertainty ผ่าน transform chain ไปยังขอบเขต workspace เฉพาะหุ่นยนต์ และแยก perception uncertainty ออกจาก geometric-model และ mechanical uncertainty เป้าหมายที่อยู่ใกล้ขอบเขต workspace ไม่ควรถูกระบุว่าเข้าถึงได้เพียงเพราะ point estimate อยู่ด้านใน ต้องมีเหตุผลรองรับ conservative margins จากแหล่งความไม่แน่นอนที่วัดหรือจำกัดขอบเขตได้ หากยังไม่มี bounds ระบบควร abstain หรือส่งผล UNKNOWN

### 5.1 ภัยคุกคามต่อความเที่ยงตรง

Virtual sensor อาจไม่ครอบคลุม depth failure จากพื้นผิวสะท้อน แสงแดด motion blur calibration drift และ occlusion จริง geometry ทั่วไปไม่แทน link dimensions, joint limits, boom flex, tool envelope, base stability, soil interaction หรือ payload ของผลิตภัณฑ์ oracle target truth และ proposal แบบง่ายอาจทำให้ผลดูดีเกินจริง จำนวน family อาจไม่พอสำหรับข้อสรุปด้าน uncertainty ที่แคบ ข้อจำกัดเหล่านี้ห้ามสรุป physical reachability หรือ field performance

### 6.1 เกณฑ์ก่อนกล่าวอ้าง reachability ของผลิตภัณฑ์

ก่อนรายงานผลระดับผลิตภัณฑ์ ต้องตรึง robot model ที่ traceable จาก CAD, joint/actuator limits, tool และ payload geometry, base/stabilizer constraints, mass และ centre of gravity, soil-support assumptions, collision geometry, sensor calibration และ feasibility checker ที่ทดสอบแยกต่างหาก โมเดลทั้งหมดต้องมี version และ provenance จนกว่าจะครบ สถานะ product-specific reachability คือ UNKNOWN และ journal submission ยังคง NO-GO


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

- หลักฐานการทำซ้ำ: [Coconut Research CI run 52487767811](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52487767811); [evidence artifact 18129828513](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52487767811/artifacts/18129828513); SHA-256 `c4a25f6eb7a662ce8ae9bc6051acdd6584481faba34e74dbd96f1c025330d2f3`.
- CI รอบ source commit ล่าสุดรัน standard-library tool tests 24 รายการ และ three-volume regression tests 110 รายการ รวมผ่าน 134/134 พร้อมขั้นตอนสร้าง/ตรวจข้อมูลสังเคราะห์ การเรนเดอร์ benchmark ทั้งสามเล่ม dynamic-retreat, compound-fault และ artifact
- ตัวเลขในต้นฉบับจำกัดอยู่เฉพาะการทดลองนำร่องใน simulator ตามนิยามและตัวหารที่บันทึกไว้ การผ่าน CI ยืนยันเส้นทางซอฟต์แวร์และการรันจำลองที่บันทึกได้ ไม่ได้ยืนยันความถูกต้องทางชีววิทยา สมรรถนะในสวนจริง ความปลอดภัยทางกายภาพ หรือการใช้งานภายนอก simulator
- ทะเบียนวรรณกรรมและขอบเขต novelty อยู่ใน research README และ Literature & Novelty Gap Register การค้นวรรณกรรมยังไม่ใช่ systematic review แบบครบถ้วน และยังไม่ได้ตรวจ metadata ของเอกสารอ้างอิงทุกชิ้นขั้นสุดท้ายกับผู้จัดพิมพ์/Crossref

**สถานะส่งวารสารยังเป็น NO-GO** งานต่อไปต้องอาศัยผลวิจัยใหม่หรือการยืนยันจากผู้เขียน/วารสาร ไม่ใช่เพียงการแก้ถ้อยคำ ได้แก่ การปิด experimental gates ของแต่ละเล่ม การทำซ้ำจาก clean checkout โดยอิสระ การตรวจ provenance/licence/origin แบบครบถ้วน การทบทวนวรรณกรรมอย่างเป็นระบบ การตรวจ references ขั้นสุดท้าย การตรวจ scope/ranking/fees/template ของวารสารเป้าหมาย และการยืนยัน declarations โดยผู้เขียน ห้ามแต่ง affiliation, funding, ethics approval, ORCID หรือ conflict of interest
