# การประเมินความทนทานแบบแยกกลุ่มครอบครัวของการระบุตำแหน่งทะลายมะพร้าวด้วยข้อมูลความลึกและความไม่แน่นอนแบบพินโฮลในฉากสวนสังเคราะห์

**ชื่อเรื่อง:** การประเมินความทนทานแบบแยกกลุ่มครอบครัวของการระบุตำแหน่งทะลายมะพร้าวด้วยข้อมูลความลึกและความไม่แน่นอนแบบพินโฮลในฉากสวนสังเคราะห์  
**English title:** Family-Disjoint Stress Evaluation of Depth-Only Coconut-Bunch Localization and Pinhole Uncertainty in Synthetic Orchard Scenes  
**ผู้เขียน:** Nuanmanee Phromnil; Olarik Surinta  
**สังกัด, ORCID และผู้ประสานงานบทความ:** [รอยืนยันจากผู้เขียน]  
**สถานะเอกสาร:** ร่างบทความ Draft E — งานวิจัยซอฟต์แวร์เท่านั้น ใช้ protocol v1.4: fit bias จาก training families, calibrate ด้วย validation-family split conformal และนับ target ที่ตรวจไม่พบเป็น uncovered; ผลยืนยัน 5 seeds ยังรอ CI ส่วนผลใน Section 3 ปัจจุบันเป็นผลพัฒนา v1.3 ไม่ใช่ผลยืนยัน v1.4 **ยังไม่อนุมัติให้ส่งวารสาร**

## บทคัดย่อ

### ที่มาและความสำคัญ
ซอฟต์แวร์ perception ต้องประมาณตำแหน่งเป้าหมายใน coordinate frame ที่กำหนด วัด uncertainty และแสดง false proposals/abstentions เมื่อมี depth noise หรือข้อมูลขาดหาย บทความนี้ประเมินผลลัพธ์ซอฟต์แวร์เท่านั้น ส่วน mechanical reachability อยู่นอกขอบเขต

### วัตถุประสงค์
ประเมิน depth-only localization ของทะลายมะพร้าว, RGB-D proposal comparator แบบ non-oracle, validation-only position-bias correction และ joint 3D uncertainty calibration ในฉากสวนจำลอง

### วิธีการ
สร้าง synthetic scene families 180 families ต่อ seed จากสาม fresh seeds (20270113–20270115) มีผล 1–3 ผลต่อฉาก ทดสอบ nominal (5 มม., dropout 5%), intermediate (10 มม., 15%) และ stress (20 มม., 25%) ใช้ depth connected components สร้าง proposals โดยไม่ใช้ simulator mask ระหว่าง inference เพิ่ม RGB-D detector ที่ใช้ RGB และ depth โดยเลือก threshold จาก validation families และประเมินบน locked test families ใช้ validation-only median bias correction และเปรียบเทียบ joint covariance สองวิธี ได้แก่ analytic covariance inflation และ empirical residual covariance ที่ shrink diagonal 15%

### ผลการศึกษา
จาก held-out 72 families ต่อ condition depth-only precision/recall/F1 เท่ากับ 0.375/0.804/0.511 (nominal), 0.306/0.816/0.446 (intermediate) และ 0.238/0.747/0.361 (stress) mean matched-centre error ลดจาก raw 0.155–0.163 ม. เป็น 0.058–0.080 ม. หลัง bias correction แต่ p95 ยัง 0.226–0.250 ม. raw analytic joint 3D coverage เป็นศูนย์ทุก condition empirical residual covariance ให้ mean held-out joint coverage 0.916, 0.948 และ 0.846 ตามลำดับ ส่วน RGB-D comparator ได้ F1 0.797, 0.800 และ 0.692

### สรุป
depth-only baseline ยังมีข้อจำกัดด้าน proposal precision; RGB-D ช่วยเพิ่ม selectivity และ empirical residual covariance ช่วยเพิ่ม uncertainty coverage แต่ stress coverage ยังต่ำกว่า 95% ทั้งหมดเป็นผลซอฟต์แวร์สังเคราะห์ ไม่ใช่ผลภาคสนามหรือการสอบเทียบเซนเซอร์จริง

## 1. บทนำ

หุ่นยนต์เก็บเกี่ยวทางการเกษตรทำงานในสภาพแวดล้อมที่ซับซ้อน เป้าหมายอาจถูกใบ กิ่ง และผลอื่นบดบัง pipeline ซอฟต์แวร์ด้าน perception ต้องประมาณตำแหน่งเป้าหมายใน coordinate frame ที่สอดคล้องกัน แสดงความไม่แน่นอน และ abstain เมื่อข้อมูล depth ไม่เพียงพอ ส่วนความสามารถในการเข้าถึงเป้าหมายของกลไกจริงเป็นงานวิศวกรรมปลายทางที่อยู่นอกขอบเขตบทความนี้

งานก่อนหน้าได้ศึกษาการประมาณ grasp pose โดยคำนึงถึงเรขาคณิตและ workspace ของสวนผลไม้ Liu และคณะ (2024) ใช้ RGB-D point-cloud obstacle geometry, แบบจำลองแขนกล Denavit–Hartenberg, Levenberg–Marquardt inverse kinematics และ Bi-RRT ในสวนจำลอง ส่วน Han และคณะ (2025) ผสาน reachability/inverse-reachability maps กับ camera/hand–eye calibration, ROS 2 และ simulated orchard ขณะที่ Zhang และคณะ (2024) รายงานระบบหุ่นยนต์เก็บแอปเปิลพร้อมการทดสอบภาคสนาม ดังนั้นการอ้าง novelty จาก RGB-D localization, DH kinematics, collision checking หรือ reachability maps โดยทั่วไปจึงไม่เพียงพอ งานนี้จำกัด contribution ด้านซอฟต์แวร์ไว้ที่ deterministic scene-graph ground-truth contract, ความหมายของ coordinate transforms และ invalid-depth ที่ชัดเจน, การประเมินกับ scene families ที่แยกจากชุดพัฒนา, การวัด non-oracle depth proposal และการปรับเทียบ uncertainty ด้วย validation เท่านั้น โดยไม่กล่าวอ้าง mechanical reachability หรือ physical integration

มีงานที่เกี่ยวข้องกับมะพร้าวโดยตรงเผยแพร่แล้ว Fu และคณะ (2026) รายงานการแบ่งส่วนภาพหลายเป้าหมายในเรือนยอดมะพร้าว ครอบคลุมทะลาย ก้านทะลาย และใบ พร้อมวิธีระบุตำแหน่งจุดตัด/จุดเก็บเกี่ยวจากเรขาคณิต งานดังกล่าวใช้ภาพเรือนยอดที่ติดป้ายกำกับโดยมนุษย์และรายงานผลการแบ่งส่วนกับการระบุตำแหน่งจุดเก็บเกี่ยว โครงการนี้จะไม่นำข้อมูลหรือ annotation ดังกล่าวมาใช้ เนื่องจากนโยบายปัจจุบันกำหนด synthetic-only และไม่ใช้ human annotations อย่างไรก็ตาม งานนี้ทำให้การอ้าง novelty แบบกว้าง ๆ ว่าเป็นผู้ริเริ่ม coconut target recognition หรือ picking-point localization ไม่สามารถป้องกันได้อีกต่อไป ความแตกต่างที่อาจพิสูจน์ได้ต้องอยู่ที่ deterministic 3D scene truth, ความหมายของ camera/coordinate ที่ชัดเจน, non-oracle depth localization, validation-only uncertainty calibration และการวิเคราะห์ error แบบแยก family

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

การระบุตำแหน่งผลไม้จาก RGB-D ที่มีสมรรถนะสูงมีงานวิจัยรองรับแล้ว Bhattacharya et al. (2025) รวม vision-language detection, instance segmentation และ DBSCAN โดยรายงาน mean absolute localization error 7.7 มม. จากแอปเปิล 219 ผลและทดสอบบนระบบเก็บเกี่ยวภาคสนาม Hossain et al. (2026) ผสาน YOLOv8, Mask R-CNN และ depth-aware back-projection โดยรายงาน F1 93.3% และ 86.42 FPS ส่วน Hu et al. (2026) รายงาน 3D localization 6.3 มม. ด้วย calibrated multi-view RGB-D ภายใต้ occlusion งานเหล่านี้ใช้ sensor/dataset และนิยามงานต่างกัน จึงไม่ใช่การเปรียบเทียบแบบ head-to-head แต่แสดงระดับสมรรถนะของงาน localization ที่พัฒนาแล้ว ซึ่งสูงกว่าผล depth-only baseline ปัจจุบันมาก (F1 0.427 nominal, 0.270 stress; mean error 148–159 มม.) ดังนั้นบทความนี้วางตำแหน่งเป็นการ stress-audit แบบแยก family ของ depth-only proposal failure และ pinhole uncertainty miscalibration ไม่ใช่วิธี localization ที่แม่นยำระดับ state-of-the-art สมมติฐาน contribution คือการแยก deterministic 3D simulator truth, non-oracle depth proposals, validation-only uncertainty correction และการรายงาน false proposals/uncertainty อย่างตรวจสอบได้ โดยไม่กล่าวอ้าง reachability ของผลิตภัณฑ์

### การทบทวนงานที่เกี่ยวข้องเพิ่มเติม

บททบทวนของ Gao et al. (2026) จัดกรอบ perception สำหรับ harvesting robot เป็น detection/segmentation, metric 3D localization, task-relevant pose/geometry และ environment reconstruction พร้อม actionability gate ที่พิจารณาความสอดคล้องของพิกัด uncertainty อายุของข้อมูล coverage ของฉาก และระบบปลายทาง งานตรวจจับมะพร้าวและระบุตำแหน่งจุดเก็บเกี่ยวมีรายงานแล้ว (Fu et al., 2025; Fu et al., 2026) รวมถึงหุ่นยนต์ปีนต้นมะพร้าวเพื่อเก็บเกี่ยว (Zheng et al., 2024) ขณะที่ RGB-D obstacle reconstruction ร่วมกับแขนกล 6-DoF/Bi-RRT และ reachability/inverse-reachability maps ก็มีงานรองรับแล้ว (Liu et al., 2024; Han et al., 2025) จึงไม่อ้าง novelty ของการตรวจจับมะพร้าว การระบุตำแหน่งจุดเก็บเกี่ยว RGB-D mapping, DH kinematics หรือ reachability แบบทั่วไป contribution ที่อาจปกป้องได้ต้องมี deterministic 3D coordinate truth, non-oracle localization พร้อม sensor uncertainty และ robot-specific actionability/reachability พร้อม false-safe accounting หากยังไม่มีมิติจริงของหุ่นยนต์และเครื่องมือ ต้องระบุ reachability เป็น UNKNOWN


## 2. วัสดุและวิธีการ

### 2.1 รูปแบบการศึกษาและขอบเขตของหลักฐาน

การศึกษานี้เป็นการประเมิน stress test แบบ simulation-only สำหรับการสร้างข้อเสนอเป้าหมายจาก depth และความไม่แน่นอนของตำแหน่งแบบ first-order ไม่ได้ใช้กล้อง RGB-D จริง หุ่นยนต์จริง หรือการวัดจากสวนจริง เรขาคณิตจาก simulator ใช้เป็น ground truth ของจุดศูนย์กลางเป้าหมายเพื่อการให้คะแนนเท่านั้น pipeline localization สร้าง candidate จากภาพ depth ที่ถูกรบกวน และไม่ได้ใช้ simulator instance mask เพื่อสร้าง candidate ความสามารถในการเข้าถึงเป้าหมายของหุ่นยนต์เฉพาะผลิตภัณฑ์อยู่นอกขอบเขตของการศึกษาซอฟต์แวร์ระบุตำแหน่งนี้ และไม่ใช่ตัวชี้วัดที่นำมาประเมิน


งานนี้กำหนดขอบเขตเป็นการวิจัยและพัฒนาซอฟต์แวร์ด้านการประมวลผล depth/RGB-D การระบุตำแหน่งเป้าหมายสามมิติ การแปลงพิกัด การประเมินความไม่แน่นอน การสร้างและจับคู่ข้อเสนอเป้าหมาย และการปรับเทียบทางสถิติ งานนี้ไม่กล่าวอ้างความสามารถในการเข้าถึงเป้าหมายของหุ่นยนต์เฉพาะผลิตภัณฑ์ ไม่ครอบคลุมการออกแบบเครื่องกล วิศวกรรมโรงงาน การเชื่อมต่อระบบจริง หรือการตรวจสอบภาคสนาม พารามิเตอร์กล้องและสัญญาณรบกวนที่จำลองเป็นสมมติฐานของแบบจำลองซอฟต์แวร์ ไม่ใช่ค่าที่วัดจากเซนเซอร์จริง กิจกรรมวิศวกรรมที่อยู่นอกขอบเขตเหล่านี้ไม่ใช่เงื่อนไขบังคับของข้อกล่าวอ้างด้านซอฟต์แวร์ระบุตำแหน่ง

### 2.2 การสร้าง scene family และแบบจำลองกล้อง

benchmark สร้าง 180 scene families แต่ละ family มีผลมะพร้าวเป้าหมาย 1, 2 หรือ 3 ผล โดยจำนวนผลกำหนดจาก family index จุดศูนย์กลางผลสุ่มในพิกัดกล้อง โดยจัดตำแหน่ง x รอบลำดับด้านข้างที่กำหนด มีการรบกวนด้านข้าง/แนวตั้งภายในขอบเขต และระยะ depth ประมาณ 3.3–4.5 m รัศมีผลทั้งสามแกนสุ่มอย่างอิสระในช่วง 0.15–0.23 m, 0.19–0.28 m และ 0.14–0.22 m ตามลำดับ appearance codes หมุนเวียนตาม known operational labels ทั้งสี่ประเภท โดยงานนี้ไม่ได้ใช้การจำแนกลักษณะปรากฏเป็น endpoint

ภาพ raster มีขนาด 96 × 72 pixels และ pinhole intrinsics fx = fy = 85 pixels, cx = 47.5 pixels และ cy = 35.5 pixels ระยะอ้างอิงของลำต้นเท่ากับ 5.2 m deterministic 3D point-splat renderer สร้าง RGB, depth และ instance buffers ขั้นตอน nuisance ใช้ illumination level คงที่ 0.75, texture strength 0.05 และ foreground-occlusion fraction ราย family ที่สุ่มในช่วง 0–0.12 กำหนดพิกัดกล้องเป็น x ไปทางขวา, y ลงด้านล่าง และ z ไปข้างหน้า โดยใช้หน่วยเมตร

### 2.3 การรบกวน depth sensor

ประเมินสามเงื่อนไขสำหรับ fresh seeds 20270113, 20270114 และ 20270115 โดยแต่ละ seed สร้าง 180 scene families:

- **Nominal:** additive Gaussian depth noise σ = 0.005 ม. และ independent pixel dropout 0.05
- **Intermediate:** σ = 0.010 ม. และ dropout 0.15
- **Stress:** σ = 0.020 ม. และ dropout 0.25

แต่ละ condition มี held-out 72 scene families pooled จากสาม seeds seed campaigns ก่อนหน้าเก็บเป็น development evidence และไม่นำมารวมใน confirmatory result ค่ารบกวนเป็น synthetic assumptions ไม่ใช่ค่าที่วัดจาก depth camera เชิงพาณิชย์

### 2.4 การสร้างข้อเสนอจาก depth-only และ RGB-D

depth-only localizer แบ่ง depth image เป็น connected components โดยใช้ absolute depth-jump threshold max(0.025 ม., 4σ), relative depth-jump 0.02, minimum component size 6 pixels, maximum 1,200 pixels และ accepted depth range 2.5–5.5 ม. จากนั้นจำกัด candidate components ที่ 8–900 pixels และประมาณตำแหน่งจาก image bounds กับ median depth ตาม pinhole intrinsics trunk/frond ยังไม่ได้ semantic classification จึงสร้าง false proposals ได้

การสร้าง depth-only proposals ไม่ใช้ simulator mask หรือ target identity หลัง inference จึงใช้ simulator target centres เฉพาะ scoring ด้วย exact one-to-one assignment ภายใน tolerance 0.35 ม.

RGB-D comparator แบบ non-oracle ใช้ RGB และ depth เท่านั้น เลือก detector score threshold จาก validation families และประเมินครั้งเดียวบน locked test families ไม่มี simulator instance mask หรือ labels ระหว่าง inference การ matching ทั้งสองวิธีเป็น offline evaluation ไม่ใช่ temporal tracking algorithm

### 2.5 First-order uncertainty และ validation calibration

analytic covariance utility แพร่กระจาย variances ของ image coordinates, depth และ camera intrinsics ผ่าน Jacobian ของ pinhole projection โดยใช้ input variances 0.25 pixel² สำหรับ u/v, σ² สำหรับ depth และ 0.04 สำหรับ fx, fy, cx, cy สมมติฐานคือ input errors เป็นอิสระและ local linearity ไม่ครอบคลุม correlated calibration errors, lens distortion, segmentation uncertainty, target-shape uncertainty หรือ non-Gaussian tails

ขั้นตอน uncertainty confirmatory ใช้ protocol v1.4 ประมาณ componentwise median 3D residual bias จาก matched targets ใน training families เท่านั้น สำหรับ matched target แต่ละรายการใน validation families คำนวณ squared Mahalanobis residual ด้วย first-order pinhole covariance ราย candidate หลังหัก training-estimated bias คะแนน calibration ของแต่ละ family ใช้ค่าสูงสุดของ target scores ใน family นั้น ใช้ finite-sample split-conformal order statistic สำหรับ nominal coverage 90% และ 95% โดย rank = ceil((n_cal+1)(1-alpha)) หาก rank เกินจำนวน calibration families หรือ score ที่ถูกเลือกเป็น infinity เพราะ calibration family ไม่มี matched target ให้ระบุ finite_threshold_available=false และไม่รายงาน coverage test families ใช้ประเมินเพียงครั้งเดียว test families ที่ไม่มี matched targets นับเป็น uncovered ส่วน target-level coverage ใช้จำนวน simulator ground-truth targets ทั้งหมดเป็น denominator ดังนั้น missed targets นับเป็น uncovered ตรวจสอบว่า train, validation และ test family IDs ไม่ซ้ำกัน

analytic covariance inflation และ empirical residual covariance ที่ fit จาก validation ในรุ่น v1.3 เก็บไว้เป็น exploratory comparisons เท่านั้น ไม่ใช่ primary confirmatory calibration ภายใต้ v1.4 ห้ามใช้ test residual fit bias หรือ conformal threshold การวิเคราะห์นี้เป็น software-model uncertainty ไม่ใช่ physical sensor calibration

### 2.6 ตัวชี้วัด localization และการวิเคราะห์ทางสถิติ

depth-only candidate เป็น true positive เมื่อ match กับ simulator target ที่ไม่ซ้ำกันภายใน 0.35 ม. คำนวณ precision, recall และ F1 จาก aggregate TP/FP/FN mean และ p95 Euclidean centre error รายงานเฉพาะ matched targets จึงไม่รวม missed targets และ false proposals RGB-D comparator รายงาน precision/recall/F1 ที่ validation-selected threshold แยกต่างหาก รายงาน raw analytic joint coverage, bias-corrected analytic joint coverage และ empirical residual-covariance joint coverage แยกกัน แต่ละ condition pool held-out 72 families จากสาม fresh seeds family-cluster bootstrap ใช้ 10,000 resamples ของ (seed, scene-family) และอธิบายเฉพาะ synthetic generator ที่กำหนดไว้

### 2.7 ขอบเขตผลลัพธ์ซอฟต์แวร์และ semantics ของการ abstain

Estimator ส่งออก candidate ตำแหน่งเป้าหมายใน camera frame พร้อมค่าความไม่แน่นอนภายใต้แบบจำลอง pinhole/depth สังเคราะห์ที่ประกาศไว้ ผลลัพธ์นี้เป็นค่าประมาณจากซอฟต์แวร์เท่านั้น ไม่ใช่คำสั่งอนุญาตให้หุ่นยนต์เคลื่อนที่ ไม่ใช่หลักฐาน grasp feasibility และไม่ยืนยัน collision-free reachability ระบบปลายทางต้อง abstain เมื่อ confidence ต่ำ มี candidate กำกวม หรือเป็นข้อมูลนอก distribution และห้ามอนุมานความเป็นไปได้เชิงกลจากพิกัดเป้าหมาย งานนี้ไม่ต้องใช้หรือประเมิน product geometry, arm model หรือ actuator interface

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
| Figures 1–6 และ Figure 8 | กราฟผลเชิงปริมาณและภาพสังเคราะห์ประกอบ | กราฟ 2–3 มี raw-output lineage/checksum; Figure 8 มี generator/seed/hash แยกและไม่ใช่ sensor capture |
| ตารางผลทดลอง | ตัวเลขในส่วนผลการศึกษา | ตรวจทุกค่ากับ raw outputs, ตัวหาร และ analysis scripts |
| แผนภาพ workflow/architecture | แผนภาพแนวคิด หากมี | ระบุว่าเป็นแผนภาพการออกแบบ ไม่ใช่ผลทดลอง |
| Figure 8 | `v2_synthetic_depth_and_pointcloud.svg` | SVG สังเคราะห์จาก generator v1.0.0, seed 20261232; depth/point cloud เป็น schematic ไม่ใช่ข้อมูล sensor จริง |

รูปเชิงปริมาณ Figures 2–3 มีทะเบียน raw-output lineage และ checksum แยกไว้แล้ว ส่วน Figure 8 เป็น SVG ภาพประกอบสังเคราะห์จาก `tools/generate_synthetic_science_figures.py` ไม่ใช่ภาพ benchmark ดิบหรือการวัดจาก sensor จริง

### 2.14 เอกสารเสริมและชุดหลักฐานทำซ้ำ

เอกสารเสริมที่ต้องจัดเตรียม ได้แก่ (S1) dataset schema/data dictionary (S2) generator และ label-rule specification (S3) frozen split manifest และ hashes (S4) software/dependency พร้อม license/provenance manifest (S5) hardware/runner environment report ต่อ run (S6) commands/configurations/seeds (S7) raw predictions หรือ event logs (S8) metric/statistical analysis scripts (S9) figure-generation scripts และ checksums และ (S10) CI logs กับ artifact index รายการที่ยังไม่มีจริงต้องระบุ NOT RUN หรือ NOT VERIFIED ห้ามเขียนเสมือนแนบไว้แล้ว


## 3. ผลการศึกษา

confirmatory depth-only campaign ใช้ 180 scene families ต่อ seed และสาม fresh seeds (20270113–20270115) แต่ละ condition มี held-out 72 families pooled จากสาม seeds RGB-D comparator ใช้ locked test families ชุดเดียวกัน

**ตารางที่ 1 ผล depth-only localization, RGB-D comparator และ uncertainty แบบ pooled**

| เงื่อนไข | Held-out families | Depth-only P/R/F1 | RGB-D P/R/F1 | Raw mean centre error | Bias-corrected mean error | Bias-corrected p95 error | Raw analytic joint coverage | Empirical joint coverage (mean) | Empirical covariance inflation (mean) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Nominal (5 มม. / 5%) | 72 | 0.375 / 0.804 / 0.511 | 0.891 / 0.722 / 0.797 | 0.155 ม. | 0.058 ม. | 0.226 ม. | 0.000 | 0.916 | 1.74 |
| Intermediate (10 มม. / 15%) | 72 | 0.306 / 0.816 / 0.446 | 0.845 / 0.759 / 0.800 | 0.157 ม. | 0.067 ม. | 0.250 ม. | 0.000 | 0.948 | 2.27 |
| Stress (20 มม. / 25%) | 72 | 0.238 / 0.747 / 0.361 | 0.701 / 0.684 / 0.692 | 0.163 ม. | 0.080 ม. | 0.249 ม. | 0.000 | 0.846 | 1.74 |

depth-only false proposals รวม 212 nominal, 292 intermediate และ 377 stress raw analytic joint coverage เป็นศูนย์ทุก condition empirical residual covariance เพิ่ม mean test joint coverage เป็น 0.916 nominal, 0.948 intermediate และ 0.846 stress ซึ่ง stress ยังต่ำกว่าเป้าหมาย 95% bias correction ลด mean matched-centre error แต่ p95 ยังสูง RGB-D comparator เพิ่ม precision/F1 แต่ stress recall อยู่ที่ 0.684

![Figure 2. Precision, recall และ F1 ของ localization ภายใต้ depth noise หลายระดับ](../figures/v2_localization_precision_recall.svg)

![Figure 3. Marginal uncertainty coverage ก่อนและหลัง validation-only correction](../figures/v2_uncertainty_coverage.svg)

*ภาพที่ 2 และ 3 ใช้ figure lineage ที่ลงทะเบียนไว้ ภาพที่ 3 แสดง marginal z-axis coverage เท่านั้น ไม่ใช่ joint 3D coverage*

![Figure 8. ภาพสังเคราะห์ depth raster และ point cloud จาก pinhole model](../figures/v2_synthetic_depth_and_pointcloud.svg)

*ภาพที่ 8 เป็นภาพสังเคราะห์ประกอบ ไม่ใช่ raw campaign frame หรือค่าที่วัดจาก physical sensor*

### 3.1 การรวมผลหลาย seed และ uncertainty

การวิเคราะห์ pooled ใช้ held-out scene families 72 families ต่อ condition จากสาม fresh seeds 20270113–20270115 depth-only F1 เท่ากับ 0.511 nominal, 0.446 intermediate และ 0.361 stress ส่วน RGB-D comparator F1 เท่ากับ 0.797, 0.800 และ 0.692 bias correction ลด mean matched-centre error แต่ p95 ยัง 0.226–0.250 ม. empirical residual covariance coverage เฉลี่ย 0.916, 0.948 และ 0.846 โดย stress ยังไม่ถึง 95% bias/covariance fit จาก validation families เท่านั้น ไม่มีการ tune บน test families

### 3.2 ขอบเขตการตีความผลซอฟต์แวร์

campaign นี้ประเมิน depth/RGB-D localization และ uncertainty estimation ของซอฟต์แวร์เท่านั้น ไม่ได้ประเมิน robot-specific reachability, mechanical feasibility, physical integration หรือ field deployment ซึ่งอยู่นอกขอบเขตและไม่สรุปผลจากพิกัด localization

## 4. อภิปรายผล

depth-only baseline มี recall สูงแต่ precision ต่ำ: pooled F1 เท่ากับ 0.511 nominal, 0.446 intermediate และ 0.361 stress ส่วน RGB-D comparator เพิ่ม F1 เป็น 0.797, 0.800 และ 0.692 ตามลำดับ แต่ stress recall ยังอยู่ที่ 0.684 การเพิ่ม RGB information และ validation-selected detector scoring ช่วยเพิ่ม proposal selectivity ภายใน synthetic generator นี้ แต่ไม่ได้ยืนยัน field generalization

raw analytic joint 3D coverage ยังคงเป็นศูนย์ validation-only bias correction ลด mean matched-centre error และ empirical residual covariance ให้ mean joint coverage 0.916 nominal, 0.948 intermediate และ 0.846 stress จึงยัง under-covered ใน stress empirical covariance inflation ประมาณ 1.0–2.5 ต่อ seed/condition เป็น software calibration จาก validation ไม่ใช่ physical sensor calibration

matched-centre error คำนวณเฉพาะ matched proposals ไม่รวม missed targets และ false proposals จึงไม่ใช่ end-to-end localization error และไม่ใช่หลักฐาน manipulation-grade accuracy tolerance 0.35 ม. เป็น evaluation convention ไม่ใช่ robot task tolerance

งานรายงาน localization ในฐานะผลลัพธ์ของซอฟต์แวร์ perception ไม่ใช่ manipulation-feasibility result พิกัดเป้าหมายเพียงอย่างเดียวไม่สามารถยืนยันว่าหุ่นยนต์จริงเข้าถึงหรือเก็บเกี่ยวเป้าหมายได้ ประเด็นดังกล่าวอยู่นอกขอบเขตและไม่ใช้เป็นเกณฑ์ตัดสิน contribution ด้านซอฟต์แวร์

contribution คือ multi-seed synthetic stress evaluation ของ depth-only connected-component baseline, RGB-D non-oracle comparator, false-proposal accounting, validation-only position-bias correction และ empirical joint-covariance calibration ไม่ใช่วิธี localization ความแม่นยำสูงภาคสนาม งานซอฟต์แวร์ต่อไปควรเพิ่ม depth proposal selectivity, stronger RGB-D baselines, ลด p95 error, ประเมิน depth failure model ที่สมจริงขึ้น และทดสอบ joint coverage บน synthetic families อิสระที่หลากหลายกว่า

## 5. ข้อจำกัด

scene generator และ virtual depth process เป็น synthetic approximations แบบง่าย Gaussian perturbation และ pixel dropout อิสระไม่แทน multipath, reflective surfaces, sunlight interference, motion, temporal correlation หรือ calibration drift ของ sensor จริง depth-only localizer ใช้ depth discontinuities และ size filters โดยไม่ reject trunk/frond clutter แบบ semantic tolerance 0.35 ม. เป็น evaluation convention ไม่ใช่ manipulation tolerance และ matched-centre error ไม่รวม unmatched targets กับ false proposals

แต่ละ condition pool held-out 72 families จากสาม fresh seeds family-cluster intervals สะท้อนความแปรปรวนภายใน synthetic generator เท่านั้น analytic first-order covariance under-cover อย่างรุนแรง ส่วน validation bias correction และ empirical residual covariance ช่วยลด mean error/เพิ่ม coverage แต่ stress joint coverage ยังต่ำกว่า 95% ไม่มี physical sensor, orchard, robot หรือ harvesting trial; robot-specific reachability อยู่นอกขอบเขต

RGB-D comparator เป็น software detector ที่ประเมินบน synthetic RGB/depth observations ไม่ใช่โมเดลที่ฝึกหรือ calibrate สำหรับภาพสวนจริง และห้ามถ่ายโอน metrics ไปอ้าง field performance

## 6. สรุป

depth-only connected-component localizer ได้ pooled F1 เท่ากับ 0.511 nominal, 0.446 intermediate และ 0.361 stress ส่วน RGB-D comparator ได้ F1 0.797, 0.800 และ 0.692 validation-only bias correction ลด mean matched-centre error และ empirical residual covariance เพิ่ม joint coverage เป็น 0.916, 0.948 และ 0.846 แต่ stress ยังต่ำกว่า 95% และ raw analytic joint coverage เป็นศูนย์ ผลระบุ failure modes ของซอฟต์แวร์ภายใน synthetic benchmark ไม่ได้ยืนยัน field localization หรือ harvesting capability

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

## ภาคผนวก A: ข้อกำหนดวิธีวิจัยด้านซอฟต์แวร์ — C02

### ค่าประมาณเป้าหมายและสัญญาผลลัพธ์ซอฟต์แวร์

ค่าประมาณเป้าหมายคือการกระจายของ error บน held-out families สำหรับ depth-only proposals และตำแหน่งสามมิติใน camera frame ภายใต้ scene และ depth-noise model สังเคราะห์ที่ประกาศไว้ proposal เป็นสมมติฐานจากซอฟต์แวร์ ไม่ใช่การยืนยันตัวตนของผลหรือคำสั่ง manipulation การประเมินต้องรายงาน matched-target error ควบคู่กับ false proposals, missed targets, abstentions และ uncertainty coverage นิยาม target centre ใช้จุดศูนย์กลางจาก simulator ดังนั้น offset ระหว่างผิวที่มองเห็นกับจุดศูนย์กลางจะถูกรวมอยู่ใน error ของ estimator และห้ามแก้โดยใช้ test ground truth

### สัญญาพิกัดและการวัด

ทุกตำแหน่งต้องระบุ coordinate frame หน่วย ทิศแกน handedness timestamp และที่มาของ transform อย่างชัดเจน งานนี้ใช้ camera optical frame (x-right, y-down, z-forward; เมตร) และใช้ simulator world frame เฉพาะการสร้างฉากกับการให้คะแนน การประกอบ transform ต้องทดสอบได้ simulator truth ใช้เฉพาะการประเมิน ส่วน inference pipeline รับเฉพาะ depth observations และ camera intrinsics ที่กำหนดไว้

ระเบียนต้องเก็บ scene-family/scene IDs, target IDs, simulator truth, depth observation, estimated position, transform parameters, depth-noise/dropout parameters, occlusion, range, split, matching result และ validity/abstention flags ค่าที่หาย ล้าสมัย หรือไม่ถูกต้องต้องเก็บเป็น failure cases อย่างชัดเจน ห้ามตัดทิ้งโดยไม่รายงาน

### Pipeline localization และความเป็นธรรมของ baseline

ทุกวิธีต้องรับ sensor observations, coordinate conventions, target definitions และ family-disjoint train/validation/test partitions ชุดเดียวกัน baseline ควรมี depth-component estimator และอย่างน้อยหนึ่ง geometric หรือ robust depth estimator ที่แข็งแรงกว่า หากมี oracle upper bound ต้องแยกรายงานและติดป้ายให้ชัดเจน การเลือก hyperparameters ทำจาก validation families เท่านั้น ห้ามใช้ test families เลือก threshold, filter size, depth correction หรือ model variant ต้องรายงานการกระจาย error และ failure rates ไม่ใช่เฉพาะค่าเฉลี่ย

### ขอบเขต output ซอฟต์แวร์และ semantics ของการ abstain

Estimator ส่งออก candidate ตำแหน่งเป้าหมายใน camera frame และ uncertainty summaries ภายใต้แบบจำลอง pinhole/depth สังเคราะห์ที่ประกาศไว้ ผลลัพธ์นี้ไม่ใช่คำสั่งอนุญาตให้หุ่นยนต์เคลื่อนที่ ไม่ใช่หลักฐาน grasp feasibility และไม่ยืนยัน collision-free reachability ระบบปลายทางต้อง abstain เมื่อข้อมูลกำกวม ไม่ถูกต้อง confidence ต่ำ หรืออยู่นอก distribution งานซอฟต์แวร์นี้ไม่ต้องใช้หรือประเมิน product geometry, arm model, actuator interface หรือ mechanical feasibility checker

### ตัวชี้วัดและการตีความทางสถิติ

รายงาน axis-wise bias และ absolute error, Euclidean position error, median และ upper quantiles, failure-to-estimate, false-proposal และ missed-target rates รวมทั้ง marginal และ joint uncertainty coverage ค่า marginal coverage 95% ในแต่ละแกนไม่ได้หมายความว่า joint 3D coverage เท่ากับ 95% ขั้นตอน proposal ต้องรายงาน precision/recall/F1 พร้อม matching tolerance ที่แน่นอน การ resampling ต้องทำระดับ scene family เมื่อ scenes ใช้ generator family ร่วมกัน การ calibration ต้อง fit จาก validation families เท่านั้นและประเมินครั้งเดียวบน locked test families

### Family-level split-conformal สำหรับ joint 3D uncertainty

การตรวจ uncertainty รุ่นปรับปรุงเพิ่ม family-level split-conformal diagnostic ควบคู่กับ analytic pinhole covariance และ validation-residual covariance โดยแยกหน้าที่ของข้อมูลทั้งสาม partition อย่างชัดเจน: matched residuals จาก training families ใช้ประมาณ bias 3D, validation families ใช้สร้าง calibration scores และ locked test families ใช้ประเมิน coverage ครั้งสุดท้ายเท่านั้น คะแนนของแต่ละ calibration family คือค่าสูงสุดของ squared Mahalanobis residual ใน targets ที่ match ได้ภายในฉากนั้น เพื่อไม่ให้นับ targets ที่สัมพันธ์กันในฉากเดียวเป็น calibration samples อิสระ สูตร finite-sample order statistic ใช้ดัชนี \(k=\lceil(n_{cal}+1)(1-\alpha)\rceil\) หาก \(k>n_{cal}\) จะไม่มี finite threshold ที่รองรับระดับ coverage ตามต้องการ และต้องรายงานว่า threshold ใช้ไม่ได้ ห้ามแทนด้วย empirical test quantile สำหรับ nominal coverage 95% ต้องมี calibration families อย่างน้อย 19 กลุ่มก่อนพิจารณาครอบครัวที่ไม่มี matched target ครอบครัวที่มี ground-truth target อย่างน้อยหนึ่งรายการแต่ไม่มี matched estimate ที่ valid จะถูกเก็บไว้และกำหนด score เป็น infinity เพื่อให้ calibration fail-closed ส่วน test family ที่มี target ใด ๆ ไม่ถูก match จะนับว่า uncovered และ ground-truth targets ทุกตัวจะยังอยู่ในตัวหารของ target-weighted coverage รายงานทั้ง family-weighted และ target-weighted test coverage โดย target-weighted ไม่ได้ใช้แทน guarantee ระดับ family วิธีนี้เป็น diagnostic ภายใน synthetic distribution ไม่ใช่ physical sensor calibration หรือการรับประกันเมื่อเกิด distribution shift

### การตีความหลักฐาน pilot ปัจจุบัน

precision/F1 ต่ำและ false proposals จำนวนมากแสดงว่าขั้นตอน proposal ปัจจุบันยังเลือกเป้าหมายได้ไม่น่าเชื่อถือ raw marginal z-axis coverage ที่เป็นศูนย์แสดง calibration failure ภายใต้ configuration ที่ประเมิน การแก้จาก validation อาจเพิ่ม coverage แต่ไม่ได้ยืนยันสมมติฐาน covariance เดิมด้วยตัวมันเอง และการขยาย covariance มากเกินไปอาจทำให้ช่วง uncertainty ไม่มีประโยชน์ ผลเหล่านี้เป็นผล benchmark ซอฟต์แวร์ ไม่ใช่หลักฐานเกี่ยวกับ depth camera หรือหุ่นยนต์เก็บเกี่ยวจริง

### ภัยคุกคามต่อความเที่ยงตรง

virtual sensor อาจไม่ครอบคลุมความล้มเหลวจากพื้นผิวสะท้อน แสงแดด motion blur temporal correlation calibration drift และ occlusion จริง renderer ใช้ point-splat geometry แบบง่าย และ depth-component proposal อาจรวมผลเข้ากับ trunk/frond clutter ได้ simulator truth แบบ oracle และ proposal แบบง่ายอาจทำให้ความยากของงานคลาดเคลื่อน จำนวน families อาจไม่เพียงพอสำหรับข้อสรุป uncertainty ที่แคบ ข้อจำกัดเหล่านี้จำกัดข้อกล่าวอ้างให้อยู่ภายใน synthetic distribution ที่ประกาศไว้

### เกณฑ์การปล่อยผลงานวิธีการซอฟต์แวร์

ก่อนกล่าวอ้าง contribution ด้าน software localization ต้องตรึง target/coordinate contract, source และ dependency versions, deterministic family splits, non-oracle inference path, fair baselines, validation-only calibration, locked test results, confidence intervals, failure/abstention accounting และ source-to-artifact hashes หากยังมี failure ต้องรายงานเป็น negative result หรือ limitation ห้ามเปลี่ยน test set หรือ acceptance threshold หลังเห็นผล test เพื่อเปลี่ยน failure ให้เป็น pass
