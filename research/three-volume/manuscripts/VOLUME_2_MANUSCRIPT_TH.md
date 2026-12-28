# Volume 2 — ร่างบทความวิจัยฉบับเต็ม (ภาษาไทย)

**ชื่อเรื่อง:** การสร้างข้อมูลอ้างอิงความจริงสามมิติแบบกำหนดแน่นอนเพื่อระบุตำแหน่งทะลายมะพร้าวและประเมินความสามารถในการเข้าถึงของหุ่นยนต์เก็บเกี่ยว  
**สถานะเอกสาร:** ร่างบทความ A — จัดทำกรอบวิจัยและวิธีการแล้ว แต่แบบจำลองเซนเซอร์สามมิติ แบบจำลองหุ่นยนต์ การทดลอง ผลลัพธ์ และการตรวจสอบ novelty ยังไม่เสร็จ **ยังไม่ใช่ฉบับพร้อมส่งวารสาร**

## บทคัดย่อ

### ที่มาและความสำคัญ
การเก็บเกี่ยวด้วยหุ่นยนต์ต้องทำมากกว่าตรวจพบผลไม้ในภาพ การตรวจจับในภาพ การระบุตำแหน่งสามมิติ และความสามารถในการเข้าถึงทางกลเป็นปัญหาคนละส่วน เป้าหมายที่มองเห็นได้อาจอยู่นอก workspace ที่หุ่นยนต์เข้าถึงได้โดยไม่ชนสิ่งกีดขวาง

### วัตถุประสงค์
เสนอ benchmark สังเคราะห์ที่สร้างเรขาคณิตเป้าหมายที่แน่นอนจาก scene graph ของ simulator และประเมินความคลาดเคลื่อนการระบุตำแหน่งสามมิติแยกจากความสามารถในการเข้าถึงของหุ่นยนต์

### วิธีการ
กำหนด coordinate frames ของ world, tree, base, camera และ tool รวมถึงหน่วย SI รูปแบบ transform การสอบเทียบ RGB-D และสถานะ depth ที่ใช้ไม่ได้ ใช้ scene seeds แบบ deterministic สร้างพิกัดและเรขาคณิตจริงของเป้าหมายจากสถานะฉากโดยตรง จากนั้นเปรียบเทียบค่าประมาณตำแหน่งกับพิกัด simulator และประเมินหุ่นยนต์รุ่นที่ระบุชัดด้วย joint limits, inverse kinematics, collision geometry, workspace constraints และ clearance margins ป้ายกำกับ reachability จำกัดเป็น reachable, unreachable หรือ unknown

### ผลการศึกษา
**พัฒนา software บางส่วนแล้ว แต่การทดลองทางวิทยาศาสตร์ยังรออยู่** repository มีแบบจำลองกล้อง depth แบบ pinhole ที่กำหนดแน่นอน, oracle-mask depth localization จาก simulator point IDs, DH forward kinematics/position-only inverse kinematics แบบกำหนดพารามิเตอร์ และ sphere-link collision utilities พร้อม smoke fixture เชิงคณิตศาสตร์ขนาดเล็ก เครื่องมือเหล่านี้ยังไม่ใช่เซนเซอร์จริงที่สอบเทียบแล้ว, RGB point-cloud estimator ที่สมบูรณ์, แบบจำลองหุ่นยนต์ผลิตภัณฑ์ที่เลือกแล้ว หรือการทดลองในสวนที่ตรวจ collision ครบถ้วน จึงยังไม่กล่าวอ้างความแม่นยำ localization หรือสมรรถนะ reachability ของหุ่นยนต์ผลิตภัณฑ์

### สรุป
ผลงานที่ตั้งใจพัฒนาคือ benchmark ที่ตรวจสอบย้อนกลับได้ โดยแยก perception/localization ออกจาก mechanical feasibility และวัด false-safe reachability decisions อย่างชัดเจน ต้องมี simulator สามมิติและแบบจำลองหุ่นยนต์ที่ระบุได้ก่อนจึงจะรองรับการส่งวารสาร

**คำสำคัญ:** หุ่นยนต์เกษตร; การเก็บเกี่ยวมะพร้าว; การระบุตำแหน่งสามมิติ; ground truth; RGB-D; inverse kinematics; reachability; collision checking; synthetic benchmark

## 1. บทนำ

หุ่นยนต์เก็บเกี่ยวทางการเกษตรทำงานในสภาพแวดล้อมที่ซับซ้อน เป้าหมายอาจถูกใบ กิ่ง และผลอื่นบดบัง ระบบที่เชื่อถือได้ต้องประมาณตำแหน่งเป้าหมายใน coordinate frame ที่สอดคล้องกัน และตรวจสอบว่าฐานเคลื่อนที่กับแขนกลรุ่นที่กำหนดสามารถเข้าถึงเป้าหมายโดยไม่ชนสิ่งกีดขวางได้หรือไม่ จึงไม่ควรรวมงานเหล่านี้ไว้ในคะแนน object detection เพียงค่าเดียว

งานก่อนหน้าได้ศึกษาการประมาณ grasp pose โดยคำนึงถึงเรขาคณิตและ workspace ของสวนผลไม้ Liu และคณะ (2024) ใช้ RGB-D point-cloud obstacle geometry, แบบจำลองแขนกล Denavit–Hartenberg, Levenberg–Marquardt inverse kinematics และ Bi-RRT ในสวนจำลอง ส่วน Han และคณะ (2025) ผสาน reachability/inverse-reachability maps กับ camera/hand–eye calibration, ROS 2 และ simulated orchard ขณะที่ Zhang และคณะ (2024) รายงานระบบหุ่นยนต์เก็บแอปเปิลพร้อมการทดสอบภาคสนาม ดังนั้นการอ้าง novelty จาก RGB-D localization, DH kinematics, collision checking หรือ reachability maps โดยทั่วไปจึงไม่เพียงพอ งานนี้จำกัด contribution ที่จะทดสอบไว้ที่ deterministic scene-graph ground-truth contract, ความหมายของ coordinate transforms และ invalid-depth ที่ชัดเจน, การประเมินกับ scene families ที่กันออกจากชุดพัฒนา และการวิเคราะห์ false-safe ที่เชื่อม localization เข้ากับ feasibility เฉพาะหุ่นยนต์อย่างตรวจสอบได้ การทดสอบกล้องหรือแขนกล fixture ขนาดเล็กเพียงอย่างเดียวไม่สามารถยืนยัน contribution ดังกล่าวได้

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

## 3. ผลการศึกษา

**หลักฐาน smoke test เชิงคณิตศาสตร์เบื้องต้น (CI run 52333080689; ไม่ใช่ benchmark result)** fixture กล้อง depth แบบ pinhole ขนาด 9×9 ให้ target pixels ที่มี depth ใช้ได้ 5 pixels เมื่อใช้ simulator point-ID oracle mask กับ target fixture แบบสมมาตรและไม่มี noise ค่า median 3D estimate ได้ [0, 0, 2] เมตร ตรงกับ ground truth ที่กำหนดไว้ (fixture error 0.000 เมตร; valid-depth coverage 1.0) DH fixture แขนกลสองข้อแบบ generic อีกชุดหนึ่งลู่เข้าเป้าหมาย [1, 1, 0] เมตร โดยมี position error 0.0000311 เมตร และผ่านการตรวจ sphere obstacle ที่ไม่ตัดกับแขน

ผลจาก fixture ที่กำหนดแน่นอนนี้ยืนยันเฉพาะ code paths และ known-answer geometry ไม่ได้วัดระบบ localization ที่เรียนรู้หรือไม่ใช้ oracle, ความแม่นยำกล้องจริง, เรขาคณิตทะลายมะพร้าว, reachability ของหุ่นยนต์ผลิตภัณฑ์, swept-volume clearance หรือสมรรถนะภาคสนาม หลักฐานวิจัยที่ยังต้องทำ ได้แก่ 3D orchard scene graph, target segmentation/localization ที่ไม่ใช้ oracle, การทดลอง perturbed-depth และ calibration, แบบจำลองหุ่นยนต์ที่ระบุครบ, robot-specific collision/swept-volume analysis, family-held-out evaluation และ uncertainty/statistical analysis

## 4. อภิปรายผล — ประเด็นที่ต้องวิเคราะห์หลังทดลอง

ต้องเปรียบเทียบ benchmark กับงาน geometry-aware grasp estimation และ reachability/inverse-reachability ที่มีอยู่ และแสดง contribution ที่มากกว่าการนำวิธีเดิมไปใช้กับภาพมะพร้าว ประเด็นสำคัญคือ deterministic simulator truth, การจัดการข้อมูลผิดปกติอย่างชัดเจน และ false-safe evaluation ที่ตรวจสอบได้ เพิ่มคุณค่าเหนือการศึกษาจำลองสวนผลไม้เดิมหรือไม่

ต้องแยกพิกัด simulator ที่แน่นอนออกจากพิกัดที่เซนเซอร์ประมาณได้ และแยก mathematical reachability ออกจากความเป็นไปได้ทางกายภาพที่ได้รับผลจาก compliance, vibration, wind, base stability และผลที่แบบจำลองไม่ได้ครอบคลุม ขอบเขตการเอื้อมต้องมาจากแบบจำลองหุ่นยนต์ที่ผ่านการตรวจสอบ ไม่ใช่ความสูงต้นไม้ตามข้อกำหนดเบื้องต้น

## 5. ข้อจำกัด

repository มี pinhole depth model, oracle-mask depth localization utility และ generic DH kinematics/collision fixtures แล้ว แต่ยังไม่มี full 3D orchard renderer/scene graph, non-oracle point-cloud estimator, calibrated sensor validation, product-specific robot geometry, swept-volume collision solver และ scientific benchmark ที่รันจริง renderer 2 มิติไม่สามารถรองรับการกล่าวอ้าง 3D localization หรือ physical reachability ได้ เรขาคณิตจำลองยังอาจไม่ครอบคลุมความยืดหยุ่นของใบไม้ การเคลื่อนที่ของผล ลม calibration drift และ mechanical compliance

## 6. สรุป

ร่างนี้กำหนด protocol เพื่อประเมิน coconut-bunch localization และ robot-specific reachability เป็นคนละภารกิจ contribution ทางวิทยาศาสตร์ยังไม่พิสูจน์จนกว่าจะพัฒนาแบบจำลอง 3D sensor และ robot ทดสอบ และประเมินกับฉาก held-out ที่ตรึงไว้ ไม่มีการกล่าวอ้างระยะเอื้อมทางกายภาพ 30 เมตร

## คำประกาศ

ทุนวิจัย ผลประโยชน์ทับซ้อน จริยธรรม บทบาทผู้เขียน การเปิดเผยการใช้ AI และ data/code availability ต้องยืนยันจากข้อมูลจริงและนโยบายวารสาร ห้ามแต่งสังกัด ORCID ทุน หรือพันธมิตรตรวจสอบ

## เอกสารอ้างอิง

1. Wang, X., Kang, H., Zhou, H., Au, W., & Chen, C. (2022). Geometry-aware fruit grasping estimation for robotic harvesting in apple orchards. *Computers and Electronics in Agriculture, 193*, 106716. https://doi.org/10.1016/j.compag.2022.106716
2. Liu, Z., Sampurno, R. M., Abeyrathna, R. M. R. D., Nakaguchi, V. M., & Ahamed, T. (2024). Development of a Collision-Free Path Planning Method for a 6-DoF Orchard Harvesting Manipulator Using RGB-D Camera and Bi-RRT Algorithm. *Sensors, 24*(24), 8113. https://doi.org/10.3390/s24248113
3. Zhang, K., Lammers, K., Chu, P., Li, Z., & Lu, R. (2024). An automated apple harvesting robot—From system design to field evaluation. *Journal of Field Robotics, 41*(7), 2384–2400. https://doi.org/10.1002/rob.22268
4. Han, J.-W., Cho, J.-H., & Kim, Y.-T. (2025). Design of Fruit Harvesting Robot System Based on a Reachability and Inverse Reachability Map. *AgriEngineering, 7*(12), 417. https://doi.org/10.3390/agriengineering7120417

**หมายเหตุการตรวจอ้างอิง:** ตรวจสอบชื่อผู้เขียน ชื่อเรื่อง ปี วารสาร เล่ม/เลขบทความ และ DOI จากหน้าผู้จัดพิมพ์/ฐานข้อมูลแล้ว ให้ปรับรูปแบบตามวารสารเป้าหมายก่อนส่ง
