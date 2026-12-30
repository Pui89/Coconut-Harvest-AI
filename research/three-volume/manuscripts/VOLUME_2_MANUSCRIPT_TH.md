# Volume 2 — ร่างบทความวิจัยฉบับเต็ม (ภาษาไทย)

**ชื่อเรื่อง:** การสร้างข้อมูลอ้างอิงความจริงสามมิติแบบกำหนดแน่นอนและการระบุตำแหน่งทะลายมะพร้าวจากข้อมูลความลึกที่คำนึงถึงความไม่แน่นอนในฉากสวนจำลอง  
**สถานะเอกสาร:** ร่างบทความ Draft C — ปรับให้ตรงกับผล depth-only stress pilot และ CI artifact ล่าสุด precision และ uncertainty calibration ยังไม่เพียงพอ และ reachability ของหุ่นยนต์ผลิตภัณฑ์ยังเป็น UNKNOWN **ยังไม่อนุมัติให้ส่งวารสาร**

## บทคัดย่อ

### ที่มาและความสำคัญ
การเก็บเกี่ยวด้วยหุ่นยนต์ต้องทำมากกว่าตรวจพบผลไม้ในภาพ การตรวจจับในภาพ การระบุตำแหน่งสามมิติ และความสามารถในการเข้าถึงทางกลเป็นปัญหาคนละส่วน เป้าหมายที่มองเห็นได้อาจอยู่นอก workspace ที่หุ่นยนต์เข้าถึงได้โดยไม่ชนสิ่งกีดขวาง

### วัตถุประสงค์
เสนอ benchmark สังเคราะห์ที่สร้างเรขาคณิตเป้าหมายที่แน่นอนจาก scene graph ของ simulator และประเมินความคลาดเคลื่อนการระบุตำแหน่งสามมิติแยกจากความสามารถในการเข้าถึงของหุ่นยนต์

### วิธีการ
สร้าง 180 synthetic scene families แต่ละ family มีผลมะพร้าว 1–3 ผล และเรนเดอร์ RGB/depth/instance buffers ด้วย 3D point-splat renderer ประเมิน depth perturbation สองเงื่อนไข ได้แก่ nominal noise σ=0.005 m/dropout 5% และ stress noise σ=0.020 m/dropout 25% localizer สร้าง connected-component proposals จากภาพ depth โดยไม่ใช้ simulator mask ระหว่าง inference จับคู่ candidate กับ target centre ภายใน 0.35 m เพื่อให้คะแนนเท่านั้น ประเมิน first-order pinhole covariance และ fit bias/scale correction จาก validation matches เท่านั้น ส่วน product-specific reachability ปิดการคำนวณไว้เพราะแบบจำลองหุ่นยนต์ยังไม่ครบถ้วน
### ผลการศึกษา

**ผลนำร่อง depth-only stress test (ยังไม่ใช่การทดลองยืนยันผล).** ใช้ 180 scene families และ 29 held-out test families ต่อเงื่อนไข ภายใต้ depth noise ปกติ (σ=5 มม.; dropout 5%) ระบบได้ precision 0.280 (ช่วง 500-resample family-cluster 95% 0.238–0.323), recall 0.900 (0.803–0.967), F1 0.427 (0.373–0.481) และ mean matched-centre error 0.148 ม. (0.141–0.156) ใน stress (σ=20 มม.; dropout 25%) ได้ precision 0.160 (0.138–0.182), recall 0.883 (0.797–0.964), F1 0.270 (0.238–0.302) และ mean error 0.159 ม. (0.150–0.169) raw covariance มี marginal 95% coverage บนแกน depth เท่ากับศูนย์ การปรับ bias/scale จาก validation-only เพิ่ม marginal coverage แต่ใช้ matched validation 37 และ 44 targets ต่อแกนและมี depth bias สูง มีข้อมูล base-envelope เบื้องต้น แต่ยังขาด boom, tool, load-bearing stabilizer, mass, COG และ payload geometry จึงปิด solver และคง reachability เป็น UNKNOWN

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

### การทบทวนงานที่เกี่ยวข้องเพิ่มเติม

บททบทวนของ Gao et al. (2026) จัดกรอบ perception สำหรับ harvesting robot เป็น detection/segmentation, metric 3D localization, task-relevant pose/geometry และ environment reconstruction พร้อม actionability gate ที่พิจารณาความสอดคล้องของพิกัด uncertainty อายุของข้อมูล coverage ของฉาก และระบบปลายทาง งานตรวจจับมะพร้าวและระบุตำแหน่งจุดเก็บเกี่ยวมีรายงานแล้ว (Fu et al., 2025; Fu et al., 2026) รวมถึงหุ่นยนต์ปีนต้นมะพร้าวเพื่อเก็บเกี่ยว (Zheng et al., 2024) ขณะที่ RGB-D obstacle reconstruction ร่วมกับแขนกล 6-DoF/Bi-RRT และ reachability/inverse-reachability maps ก็มีงานรองรับแล้ว (Liu et al., 2024; Han et al., 2025) จึงไม่อ้าง novelty ของการตรวจจับมะพร้าว การระบุตำแหน่งจุดเก็บเกี่ยว RGB-D mapping, DH kinematics หรือ reachability แบบทั่วไป contribution ที่อาจปกป้องได้ต้องมี deterministic 3D coordinate truth, non-oracle localization พร้อม sensor uncertainty และ robot-specific actionability/reachability พร้อม false-safe accounting หากยังไม่มีมิติจริงของหุ่นยนต์และเครื่องมือ ต้องระบุ reachability เป็น UNKNOWN


## 2. วัสดุและวิธีการ

### 2.1 รูปแบบการศึกษาและขอบเขตของหลักฐาน

การศึกษานี้เป็นการประเมิน stress test แบบ simulation-only สำหรับการสร้างข้อเสนอเป้าหมายจาก depth และความไม่แน่นอนของตำแหน่งแบบ first-order ไม่ได้ใช้กล้อง RGB-D จริง หุ่นยนต์จริง หรือการวัดจากสวนจริง เรขาคณิตจาก simulator ใช้เป็น ground truth ของจุดศูนย์กลางเป้าหมายเพื่อการให้คะแนนเท่านั้น pipeline localization สร้าง candidate จากภาพ depth ที่ถูกรบกวน และไม่ได้ใช้ simulator instance mask เพื่อสร้าง candidate ส่วน product-specific reachability ถูกปิดการทำงานโดยตั้งใจ เนื่องจากยังไม่มีแบบจำลองเรขาคณิตและข้อจำกัดทางกลของหุ่นยนต์ที่ครบถ้วน มีมิติชัดเจน และตรึงเวอร์ชันแล้ว

### 2.2 การสร้าง scene family และแบบจำลองกล้อง

benchmark สร้าง 180 scene families แต่ละ family มีผลมะพร้าวเป้าหมาย 1, 2 หรือ 3 ผล โดยจำนวนผลกำหนดจาก family index จุดศูนย์กลางผลสุ่มในพิกัดกล้อง โดยจัดตำแหน่ง x รอบลำดับด้านข้างที่กำหนด มีการรบกวนด้านข้าง/แนวตั้งภายในขอบเขต และระยะ depth ประมาณ 3.3–4.5 m รัศมีผลทั้งสามแกนสุ่มอย่างอิสระในช่วง 0.15–0.23 m, 0.19–0.28 m และ 0.14–0.22 m ตามลำดับ appearance codes หมุนเวียนตาม known operational labels ทั้งสี่ประเภท โดยงานนี้ไม่ได้ใช้การจำแนกลักษณะปรากฏเป็น endpoint

ภาพ raster มีขนาด 96 × 72 pixels และ pinhole intrinsics fx = fy = 85 pixels, cx = 47.5 pixels และ cy = 35.5 pixels ระยะอ้างอิงของลำต้นเท่ากับ 5.2 m deterministic 3D point-splat renderer สร้าง RGB, depth และ instance buffers ขั้นตอน nuisance ใช้ illumination level คงที่ 0.75, texture strength 0.05 และ foreground-occlusion fraction ราย family ที่สุ่มในช่วง 0–0.12 กำหนดพิกัดกล้องเป็น x ไปทางขวา, y ลงด้านล่าง และ z ไปข้างหน้า โดยใช้หน่วยเมตร

### 2.3 การรบกวน depth sensor

ประเมินสองเงื่อนไขแยกจากกันบน protocol การสร้าง family เดียวกัน ได้แก่

- **Nominal:** เพิ่ม Gaussian depth noise โดยมี standard deviation 0.005 m และ independent per-pixel dropout probability 0.05
- **Stress:** เพิ่ม Gaussian depth noise โดยมี standard deviation 0.020 m และ independent per-pixel dropout probability 0.25

สำหรับ depth pixels ที่ valid จะเพิ่ม noise และจำกัดค่าต่ำสุดไว้ที่ 0.05 m ส่วน invalid/background pixels คงค่าเป็นศูนย์ พารามิเตอร์เหล่านี้เป็นการรบกวนสังเคราะห์ ไม่ใช่ค่าที่วัดจาก commercial depth camera หรือแบบจำลอง noise ของ sensor ที่ผ่านการสอบเทียบ

### 2.4 การสร้างข้อเสนอเป้าหมายจาก depth เพียงอย่างเดียว

localizer แบ่งภาพ depth เป็น connected components โดยใช้ absolute depth-jump threshold เท่ากับ max(0.025 m, 4σ), relative depth-jump threshold 0.02, ขนาด component ต่ำสุด 6 pixels, สูงสุด 1,200 pixels และ accepted depth range 2.5–5.5 m จากนั้นจำกัด candidate components ไว้ที่ 8–900 pixels ตำแหน่ง candidate ประมาณจากขอบเขตภาพของ component และ median depth โดยใช้ pinhole intrinsics ที่ประกาศไว้ โครงสร้างลำต้นและทางใบไม่ได้ถูกจำแนกเชิงความหมาย จึงอาจสร้าง false proposals ได้

ระหว่างสร้าง proposal ไม่มีการใช้ simulator mask หรือ target identity หลัง inference จะเรียง candidates ตามจำนวน pixels และจับคู่แบบ greedy ทีละหนึ่งกับ simulator target centre ที่เหลือซึ่งใกล้ที่สุด หากระยะ Euclidean centre ไม่เกิน 0.35 m กฎการจับคู่นี้ใช้เพื่อคำนวณ true positives, false positives, false negatives และ localization errors เท่านั้น ไม่ใช่ operational target-association algorithm

### 2.5 การแพร่กระจายความไม่แน่นอนแบบ first-order

covariance utility แพร่กระจาย variance ที่กำหนดของ image coordinates, depth และ camera intrinsics ผ่าน Jacobian ของ pinhole projection input variances สำหรับ matched proposals คือ 0.25 pixel² สำหรับ u และ v, σ² สำหรับ depth และ 0.04 สำหรับ fx, fy, cx และ cy แต่ละค่า วิธีนี้ตั้งอยู่บนสมมติฐานว่า input errors เป็นอิสระต่อกันและมี local linearity ไม่ได้จำลอง correlated calibration errors, lens distortion, segmentation uncertainty, target-shape uncertainty หรือ non-Gaussian tails

สำหรับ matched validation targets แต่ละรายการ เก็บ residual ระหว่าง estimated camera-frame position กับ simulator centre แยกตามแกน จากนั้น fit validation-only correction แยกสำหรับ x, y และ z โดย bias คือ median residual และ scale factor คือค่าที่มากกว่าระหว่าง 1 กับ percentile ที่ 95 ของ absolute bias-corrected standardized residual หารด้วย 1.96 แล้วนำ correction เดิมไปใช้กับ held-out test matches โดยไม่ปรับอีกครั้ง corrected marginal axis coverage ไม่ใช่ joint 3D coverage และไม่ยืนยัน calibrated multivariate confidence region

### 2.6 ตัวชี้วัด localization และการวิเคราะห์ทางสถิติ

candidate จะนับเป็น true positive เฉพาะเมื่อจับคู่กับ simulator target ที่ไม่ซ้ำกันภายในระยะ 0.35 m คำนวณ precision, recall และ F1 จากยอดรวม TP/FP/FN ส่วน mean และ 95th-percentile Euclidean centre error คำนวณเฉพาะ matched targets จึงไม่รวม localization errors ของเป้าหมายที่พลาดหรือ false proposals รายงาน raw และ validation-corrected marginal 95% coverage แยกตามแกนพิกัด ชุด held-out test มี 29 scene families ต่อเงื่อนไข ช่วงความเชื่อมั่นคำนวณด้วยการสุ่ม test scene families แบบ replacement (500 replicates ในการวิเคราะห์ดั้งเดิม และ 10,000 replicates ใน retained-prediction post-hoc audit) โดยคง targets ภายใน family เดียวกันไว้ด้วยกันระหว่าง resampling

### 2.7 ประตูตรวจ reachability เฉพาะหุ่นยนต์

ไม่ได้ประเมิน reachability มีเพียงข้อมูลอ้างอิง base-envelope เบื้องต้น ได้แก่ stowed length 2.4–2.8 m, width 1.35–1.60 m, height 1.65–1.95 m, deployed stabilizer width 2.8–3.6 m และ ground clearance 0.35–0.50 m ข้อมูล envelope นี้ระบุชัดว่าเป็น preliminary ยังไม่ตรึงแบบ และห้ามใช้เพื่อการผลิต ยังขาด boom sections, joints, tool และ actuators, load-bearing stabilizer geometry, mass, centre of gravity, payload และ soil-bearing model ดังนั้นจึงปิด solver และคง product reachability เป็น **UNKNOWN** ไม่มีการนำผลจาก generic arm fixture มาใช้แทนหุ่นยนต์ผลิตภัณฑ์

### 2.8 การทำซ้ำและการนำไปใช้

การทดลองใช้ Python modules ที่พึ่งพา dependency น้อย สำหรับ deterministic 3D scene generation, nuisance rendering, depth connected-component localization และ pinhole covariance propagation แต่ละเงื่อนไขใช้ master seed คงที่และ deterministic family split (70% training, 15% validation และ 15% test ด้วย hash) ใช้เฉพาะ validation-family matches เพื่อ fit uncertainty correction หลักฐาน historical research CI และ source ของ benchmark ระบุไว้ใน repository audit ส่วน per-run runner inventory, exact package versions, full environment provenance และ clean-checkout independent reproduction ยังอยู่ระหว่างดำเนินการ

**หลักฐานการรันที่เก็บถาวร:** [Coconut Research CI run 52487767811](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52487767811), source commit `3ef88522eac78d930a4249b40dbca12c0812e819`; evidence artifact [18129828513](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52487767811/artifacts/18129828513), SHA-256 `c4a25f6eb7a662ce8ae9bc6051acdd6584481faba34e74dbd96f1c025330d2f3` หลักฐานนี้เป็นการรัน synthetic research ในอดีต ไม่ใช่การรันซ้ำบน documentation branch ปัจจุบันและไม่ใช่ independent reproduction

**การตรวจสอบ GitHub ปัจจุบันที่ใช้อ้างอิงผลทดลอง (2026-12-30):** [Coconut Research CI run 52816427360](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52816427360) สำเร็จบน commit `1965980cc681722a88abc0e4480170b8df749a19` โดยผ่าน tool-level unit tests 24 รายการ และ three-volume regression tests 110 รายการ รวม 134 รายการ พร้อม shared synthetic-data audit, render-manifest audit และ integrated synthetic benchmark campaigns ทั้งสามเรื่อง Evidence artifact [coconut-research-ci-evidence, artifact 18266864739](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52816427360/artifacts/18266864739), SHA-256 `8a7d38f6993cde18a5375971b6bbdfdf0ffbc83b68b42eb214845574d8b62d61` runtime คือ Ubuntu 26.04.1 / `ubuntu-26.04` image / CPython 3.11.18 นี่เป็นหลักฐาน CI ของ repository ไม่ใช่ independent reproduction หรือ physical validation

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


## 3. ผลการศึกษา

การทดลอง depth-only multi-target ใช้ 180 synthetic scene families และ 29 held-out test families ต่อเงื่อนไข ระหว่าง inference สร้าง candidate จาก connected components ของ depth เท่านั้น ส่วน geometry จาก simulator ใช้เพื่อให้คะแนนแบบ one-to-one ภายใน tolerance ของ centre 0.35 ม. ทำ family-cluster bootstrap 500 รอบจาก 29 test families
**ตารางที่ 1 ผลการระบุตำแหน่งแบบ depth-only ภายใต้เงื่อนไข nominal และ stress**


| เงื่อนไข | Precision (95% CI) | Recall (95% CI) | F1 (95% CI) | Mean centre error (95% CI) | p95 centre error |
|---|---:|---:|---:|---:|---:|
| Nominal, σ=5 มม., dropout 5% | 0.280 (0.238–0.323) | 0.900 (0.803–0.967) | 0.427 (0.373–0.481) | 0.148 ม. (0.141–0.156) | 0.194 ม. |
| Stress, σ=20 มม., dropout 25% | 0.160 (0.138–0.182) | 0.883 (0.797–0.964) | 0.270 (0.238–0.302) | 0.159 ม. (0.150–0.169) | 0.236 ม. |

แม้ recall สูง แต่มี false proposals จำนวนมาก (139 nominal และ 279 stress) ทำให้ precision และ F1 ยังไม่เพียงพอสำหรับระบบเก็บเกี่ยว covariance แบบ pinhole first-order เดิมมี raw marginal 95% coverage [0.833, 0.981, 0.000] บนแกน x/y/z สำหรับ nominal และ [0.679, 0.849, 0.000] สำหรับ stress แสดง bias อย่างมากบนแกน depth

ปรับ bias และ scale โดยใช้ validation families เท่านั้น nominal validation มี matched targets 37 ตัวอย่างต่อแกน ให้ bias [0.010, −0.005, −0.133] ม. และ scale [5.53, 1.00, 7.90] ทำให้ held-out marginal coverage เป็น [1.000, 0.981, 1.000] ส่วน stress validation มี matched targets 44 ตัวอย่างต่อแกน ให้ bias [−0.003, −0.001, −0.132] ม. และ scale [4.99, 2.20, 1.21] ทำให้ held-out coverage เป็น [0.981, 0.981, 0.906] ค่านี้เป็นช่วงรายแกน ไม่ใช่ joint 3D coverage และ bias/scale ที่สูงแสดงว่า covariance model เดิมยังไม่ calibrated

เชื่อม preliminary base-envelope geometry reference จาก PUI89 coconut-crawler study แล้ว ได้แก่ stowed length 2.4–2.8 ม., width 1.35–1.60 ม., height 1.65–1.95 ม., deployed stabilizer width 2.8–3.6 ม. และ ground clearance 0.35–0.50 ม. อย่างไรก็ตาม boom sections/joints/tool/actuators, load-bearing stabilizer geometry, mass, centre of gravity, payload และ soil-bearing model ยังขาด แหล่งข้อมูลยังเป็น preliminary และไม่ frozen for manufacture จึงปิดการคำนวณ reachability และคงสถานะ UNKNOWN

![Figure 2. Precision, recall และ F1 ของ localization ภายใต้ depth noise ปกติและ stress](../figures/v2_localization_precision_recall.svg)

![Figure 3. Marginal uncertainty coverage ก่อนและหลัง validation-only correction](../figures/v2_uncertainty_coverage.svg)

*ภาพที่ 2–3. Marginal coverage ไม่ใช่ joint 3D coverage; calibration ใช้ validation families เท่านั้น*

### 3.1 การตรวจสถิติภายหลังแบบ family-level

นำผลทดสอบที่เก็บไว้กลับมาวิเคราะห์ด้วย family-cluster bootstrap จำนวน 10,000 ครั้ง โดยใช้ seed 20261236 และ nearest-rank percentile limits จำกัดการประเมินไว้ที่ 29 held-out test families ต่อเงื่อนไข ภาวะ nominal มี precision 0.280 (ช่วง 95%: 0.238–0.322), recall 0.900 (0.814–0.980), F1 0.427 (0.372–0.481) และ false proposals 139 รายการ (เฉลี่ย 4.79 ต่อ test family) ช่วง bootstrap ของ matched 3D error เท่ากับ 0.141–0.156 เมตร ภาวะ stress มี precision 0.160 (0.138–0.181), recall 0.883 (0.797–0.964), F1 0.270 (0.238–0.302) และ false proposals 279 รายการ (เฉลี่ย 9.62 ต่อ test family) โดยช่วงของ matched error เท่ากับ 0.150–0.169 เมตร raw depth-axis 95% marginal coverage ยังคงเป็น 0/54 ใน nominal และ 0/53 ใน stress ส่วน validation-calibrated marginal coverage เท่ากับ 54/54, 53/54 และ 54/54 สำหรับแกน x/y/z ใน nominal และ 52/53, 52/53 และ 48/53 ใน stress ผลเหล่านี้เป็น marginal รายแกนจากตัวอย่างขนาดเล็ก ไม่ใช่ joint 3D calibration และ reachability ยังคงเป็น UNKNOWN

## 4. อภิปรายผล

ผลนำร่อง V2 ขยายเป็น 29 held-out families ต่อเงื่อนไข แต่ precision ยังต่ำ (0.280 nominal; 0.160 stress) และ raw depth-axis coverage ยังเป็นศูนย์ การปรับ validation-only ใช้ 37–44 matched targets ต่อแกน แต่ depth bias และ scale ยังสูง อีกทั้ง preliminary base envelope ยังไม่เพียงพอสำหรับคำนวณ reachability

การทดลอง geometry smoke fixture เป็น auxiliary software check แยกจาก depth-only benchmark หลัก โดย fixture ดังกล่าวใช้ pinhole projection และ inverse kinematics ของแขนสองข้อแบบ generic ภายใต้เรขาคณิตที่ทราบอยู่แล้ว ส่วน benchmark หลักสร้าง candidate จาก depth connected components โดยไม่ใช้ simulator mask ระหว่าง inference และใช้ simulator geometry หลัง inference เพื่อให้คะแนนเท่านั้น ดังนั้นผล localization หลักยังเป็นการประเมิน proposal ภายใน synthetic sensor model ไม่ใช่การวัดสมรรถนะกับ sensor หรือทะลายมะพร้าวจริง

การเพิ่ม covariance propagation ทำให้สมมติฐานความไม่แน่นอนชัดเจนขึ้นและรองรับ sensitivity studies ได้ แต่ first-order covariance น่าเชื่อถือได้เท่ากับ input variances และสมมติฐาน independence เท่านั้น ไม่ได้รวม segmentation errors, camera calibration ที่มี correlation, depth discontinuities หรือ non-Gaussian outliers โดยอัตโนมัติ covariance ที่คำนวณจาก variance ที่ตั้งสมมติฐานไว้ห้ามเรียกว่า empirically calibrated uncertainty

เครื่องมือ sampled workspace และ generic DH collision เป็นโครงสร้างพื้นฐานสำหรับการทดลองเรขาคณิตที่ทำซ้ำได้ แต่ยังไม่ใช่หุ่นยนต์เก็บเกี่ยวมะพร้าวรุ่นที่เลือกจริง และยังไม่รวม links/tool/base/stabilizers ครบถ้วน การโก่งตัว โครงสร้างรับน้ำหนัก payload หรือข้อจำกัดพลวัต joint grid ที่มีจำนวนตัวอย่างจำกัดอาจพลาด feasible regions ที่แคบ เช่นเดียวกับการตรวจ collision ผ่านเฉพาะ sample ไม่ได้พิสูจน์ว่าเส้นทางต่อเนื่องระหว่าง sample ปลอดการชน trajectory checker ที่เพิ่มเข้ามาจึงเป็นเพียงเครื่องมือ screening แบบ sampled และต้องรายงานสมมติฐาน geometry กับ sampling resolution

คำถามวิจัยหลักยังไม่มีคำตอบว่า scene-graph และ coordinate-frame contract แบบ deterministic เมื่อรวมกับ uncertainty-aware localization และ robot reachability ที่ตรวจสอบได้โดยอิสระ เพิ่มคุณค่าเหนือวิธี orchard RGB-D และ reachability ที่มีอยู่หรือไม่ fixtures ปัจจุบันตอบคำถามนี้ไม่ได้ การศึกษาฉบับเต็มต้องมี 3D orchard scene graph, non-oracle target localization, sensor perturbations แบบควบคุม, robot model ที่ระบุครบ, family-held-out tests และ false-safe analysis ที่ไม่นับกรณี unknown เป็น reachable


## 5. ข้อจำกัด

benchmark depth-only หลักใช้ connected-component proposals จาก depth โดยไม่ใช้ oracle mask ระหว่าง inference แต่ simulator geometry ยังถูกใช้เพื่อ scoring และยังไม่มี semantic target association หรือ real sensor calibration แบบจำลองกล้องเป็น mathematical pinhole fixture ไม่ใช่ sensor ที่ผ่านการตรวจสอบ ไม่มี 3D orchard scene graph ที่มีความซับซ้อนเพียงพอ และยังไม่มี product-specific robot geometry, collision model ของ tool/base/stabilizers ที่ครบ หรือ independent robot validation ส่วน auxiliary geometry smoke fixture ใช้ oracle mask และ geometry สมมาตรแบบไม่มี noise จึงไม่ใช่หลักฐาน perception ที่ใช้งานจริง แขน DH สองข้อเป็น generic fixture และ sampled workspace/trajectory checker ไม่พิสูจน์ continuous reachability หรือ swept-volume clearance ยังไม่จำลอง structural compliance, wind, vibration, crop motion, base stability, payload หรือ dynamic feasibility จึงไม่รองรับข้อกล่าวอ้างระยะเอื้อมทางกายภาพหรือระยะสูงสุดเฉพาะใด ๆ


## 6. สรุป

งานปัจจุบันมี protocol และ software fixtures ที่แยก simulator truth, sensor-estimated position และ robot reachability ออกจากกัน ผล depth-only จาก 29 held-out families ให้ F1 0.427 nominal และ 0.270 stress พร้อม false proposals จำนวนมากและ raw depth-axis coverage เป็นศูนย์ การปรับ marginal coverage ยังไม่ทำให้ estimator เหมาะกับการตัดสินใจเก็บเกี่ยว ต้องปรับ segmentation/association ใช้ error model ที่สมจริง และมี robot model ผลิตภัณฑ์ครบถ้วน reachability ยังคง UNKNOWN

## คำประกาศ

ทุนวิจัย ผลประโยชน์ทับซ้อน จริยธรรม บทบาทผู้เขียน การเปิดเผยการใช้ AI และ data/code availability ต้องยืนยันจากข้อมูลจริงและนโยบายวารสาร ห้ามแต่งสังกัด ORCID ทุน หรือพันธมิตรตรวจสอบ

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

## ภาคผนวก A: รายละเอียดเพิ่มเติมด้านวิทยาศาสตร์และระเบียบวิธี — C02

### สิ่งที่ศึกษาและค่าประมาณเป้าหมาย

งานนี้แยกคำถามสองข้อออกจากกัน ได้แก่ ระบบประมาณตำแหน่งเป้าหมายได้ที่ใด และเครื่องจักรแบบใดสามารถเข้าถึงเป้าหมายนั้นได้จริง ความคลาดเคลื่อนตำแหน่งเป็นตัวชี้วัดของ estimator ส่วน reachability เป็นเงื่อนไขความเป็นไปได้ที่ขึ้นกับ geometry ของหุ่นยนต์ ขีดจำกัดข้อต่อ tool envelope แบบจำลองการชน ตำแหน่งฐาน สถานะ stabilizer น้ำหนักบรรทุก และข้อจำกัดสภาพแวดล้อม ความคลาดเคลื่อนต่ำไม่ได้พิสูจน์ว่าเข้าถึงได้ และผล reachability ของหุ่นยนต์หนึ่งแบบไม่สามารถนำไปใช้กับอีกแบบได้

ค่าประมาณหลักด้าน localization คือการกระจายของ position error ใน scene families ที่กันไว้ทดสอบ ภายใต้ sensor model และ coordinate-frame contract ที่ประกาศไว้ ส่วน reachability จะรายงานได้เมื่อมี robot configuration ที่ระบุครบและ feasibility checker ที่ผ่านการตรวจแยกต่างหาก เนื่องจาก geometry และพารามิเตอร์เชิงกลของผลิตภัณฑ์ยังไม่ครบ สถานะ product-level reachability จึงต้องเป็น UNKNOWN ไม่ใช่อนุมานจาก simulator ทั่วไป

### สัญญาพิกัดและการวัด

ทุกตำแหน่งต้องระบุ frame, หน่วย, ทิศแกน, handedness, timestamp และที่มาของ transform อย่างชัดเจน ต้นฉบับต้องแยก orchard/world, robot base, sensor optical, target และ tool frames การประกอบ transform ต้องตรวจสอบได้ จุดที่มีค่าตัวเลขสมเหตุสมผลแต่ใช้ frame ผิดถือว่าไม่ถูกต้อง ground truth ของเป้าหมายมาจาก geometry ที่กำหนดแน่นอนใน simulator ส่วน sensor observation เกิดจาก virtual-sensor model และห้ามใช้แทน ground truth

ระเบียนข้อมูลควรมี scene-family/scene IDs, target ID, world-frame truth, sensor-frame observation, estimated pose, transform chain, sensor-noise parameters, occlusion, range, timestamp, robot configuration ID และ validity flags ค่าที่ขาดหาย ล้าสมัย หรือไม่ถูกต้องต้องเก็บเป็น failure cases อย่างชัดเจน ไม่ลบทิ้งโดยไม่มีรายงาน

### Pipeline localization และความเป็นธรรมของ baseline

ทุกวิธีต้องรับ sensor observations, coordinate conventions, target definitions และ train/validation/test partitions ชุดเดียวกัน baseline ควรมี estimator เชิงเรขาคณิตหรือ depth-only, estimator ที่จัดการ outlier อย่างระบุวิธี และ oracle upper bound เฉพาะเมื่อทำเครื่องหมายชัดเจน การปรับพารามิเตอร์ทำจาก validation families เท่านั้น ห้ามใช้ test เลือก threshold, filter size, depth correction หรือ model variant ต้องรายงานการกระจาย error และ failure rate ไม่ใช่เฉพาะค่าเฉลี่ย

### นิยาม reachability เฉพาะหุ่นยนต์

สำหรับ robot configuration q, target pose x, tool geometry G, obstacles O และ operational constraints C ให้ reachability เป็น conjunction ของ inverse-kinematic feasibility, joint-limit compliance, collision-free swept volume, ความเป็นไปได้ของ approach/retreat, base/stabilizer support, payload/torque limits และ safety-zone compliance หากองค์ประกอบที่จำเป็นข้อใดไม่ทราบ ผลรวมระดับผลิตภัณฑ์ต้องเป็น UNKNOWN แขนกลสองข้อต่อทั่วไปใช้ทดสอบ unit tests ของ algorithm ได้ แต่ต้องระบุว่าเป็น generic-fixture feasibility และห้ามถ่ายโอนผลไปยังผลิตภัณฑ์เก็บเกี่ยวมะพร้าว

### ตัวชี้วัดและการตีความทางสถิติ

การประเมิน localization ควรรายงาน axis-wise bias และ absolute error, Euclidean position error, median และ upper quantiles, failure-to-estimate, outlier rate และ coverage ทั้ง marginal และ joint สำหรับ uncertainty intervals ค่า coverage 95% แยกแต่ละแกนไม่ได้หมายความว่า joint 3D coverage เท่ากับ 95% หากมีขั้นตอน target proposal ให้รายงาน precision/recall/F1 พร้อม matching tolerance ที่แน่นอน ตัวชี้วัด reachability ในอนาคตต้องมี false-reachable และ false-unreachable rates สมมติฐาน collision checker และสัดส่วน UNKNOWN การ resampling ต้องทำระดับ family เมื่อ scenes มีแหล่งกำเนิดร่วมกัน

### การอ่านผล pilot ปัจจุบัน

ผล depth-only pilot ที่มี precision/F1 ต่ำและ false proposals สูง แสดงว่าขั้นตอน proposal ยังเลือกเป้าหมายได้ไม่ดีพอ ค่า raw marginal 95% depth-axis coverage ที่เป็นศูนย์เป็นสัญญาณ calibration failure ภายใต้ configuration ที่ประเมิน การแก้ไขที่เลือกจาก validation แล้วทำให้ marginal coverage ดีขึ้น ไม่ได้พิสูจน์ joint 3D calibration และห้ามอธิบายว่าเป็นวิธีแก้ทั่วไป ผลนี้ชี้ให้เห็นความจำเป็นของ sensor modelling และ calibration analysis ที่ดีขึ้น แต่ไม่ใช่หลักฐานเกี่ยวกับกล้อง depth จริงหรือแขนเก็บเกี่ยวที่ทำงานได้

### การส่งผ่านความไม่แน่นอนไปสู่ข้อจำกัดเชิงวิศวกรรม

การวิเคราะห์ต่อไปควรส่งผ่าน target-position uncertainty ผ่าน transform chain ไปยังขอบเขต workspace เฉพาะหุ่นยนต์ และแยก perception uncertainty ออกจาก geometric-model และ mechanical uncertainty เป้าหมายที่อยู่ใกล้ขอบเขต workspace ไม่ควรถูกระบุว่าเข้าถึงได้เพียงเพราะ point estimate อยู่ด้านใน ต้องมีเหตุผลรองรับ conservative margins จากแหล่งความไม่แน่นอนที่วัดหรือจำกัดขอบเขตได้ หากยังไม่มี bounds ระบบควร abstain หรือส่งผล UNKNOWN

### ภัยคุกคามต่อความเที่ยงตรง

Virtual sensor อาจไม่ครอบคลุม depth failure จากพื้นผิวสะท้อน แสงแดด motion blur calibration drift และ occlusion จริง geometry ทั่วไปไม่แทน link dimensions, joint limits, boom flex, tool envelope, base stability, soil interaction หรือ payload ของผลิตภัณฑ์ oracle target truth และ proposal แบบง่ายอาจทำให้ผลดูดีเกินจริง จำนวน family อาจไม่พอสำหรับข้อสรุปด้าน uncertainty ที่แคบ ข้อจำกัดเหล่านี้ห้ามสรุป physical reachability หรือ field performance

### เกณฑ์ก่อนกล่าวอ้าง reachability ของผลิตภัณฑ์

ก่อนรายงานผลระดับผลิตภัณฑ์ ต้องตรึง robot model ที่ traceable จาก CAD, joint/actuator limits, tool และ payload geometry, base/stabilizer constraints, mass และ centre of gravity, soil-support assumptions, collision geometry, sensor calibration และ feasibility checker ที่ทดสอบแยกต่างหาก โมเดลทั้งหมดต้องมี version และ provenance จนกว่าจะครบ สถานะ product-specific reachability คือ UNKNOWN และ journal submission ยังคง NO-GO
