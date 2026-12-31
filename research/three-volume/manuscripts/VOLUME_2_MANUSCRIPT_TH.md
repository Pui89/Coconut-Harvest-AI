# การระบุตำแหน่งทะลายมะพร้าว 3 มิติและความไม่แน่นอนของการวัด

**ชื่อเรื่อง:** การระบุตำแหน่งทะลายมะพร้าว 3 มิติและความไม่แน่นอนของการวัด  
**ผู้เขียน:** Nuanmanee Phromnil; Olarik Surinta  
**สังกัด, ORCID และผู้ประสานงานบทความ:** [รอยืนยันจากผู้เขียน]  
**สถานะเอกสาร:** ร่างบทความ Draft C — ปรับให้ตรงกับผล depth-only stress pilot และ CI artifact ล่าสุด precision และ uncertainty calibration ยังไม่เพียงพอ ส่วน reachability ของหุ่นยนต์จริงอยู่นอกขอบเขตงานซอฟต์แวร์นี้และไม่ได้ทำการประเมิน **ยังไม่อนุมัติให้ส่งวารสาร**

## บทคัดย่อ

### ที่มาและความสำคัญ
การเก็บเกี่ยวด้วยหุ่นยนต์ต้องแยกการระบุตำแหน่งเป้าหมายออกจาก reachability เฉพาะหุ่นยนต์ ข้อเสนอจาก depth อาจระบุตำแหน่งที่เป็นไปได้แต่ยังมี false proposals จำนวนมาก ความคลาดเคลื่อนสูง หรือ uncertainty ที่ไม่ calibrated

### วัตถุประสงค์
ประเมิน depth-only multi-target localization ภายใต้ระดับ depth noise และ dropout หลายระดับ วิเคราะห์ความไม่ calibrated ของ pinhole uncertainty และกำหนดขอบเขตการใช้งานของผลประมาณตำแหน่งและเงื่อนไขที่ซอฟต์แวร์ต้อง abstain

### วิธีการ
สร้าง synthetic orchard 180 scene families ต่อ seed มีผล 1–3 ผลต่อฉาก ทดสอบ nominal (5 มม., dropout 5%), intermediate (10 มม., 15%) และ stress (20 มม., 25%) ใช้ depth connected components สร้าง proposals โดยไม่ใช้ simulator mask ระหว่าง inference และใช้ geometry จาก simulator เฉพาะตอนให้คะแนนแบบ one-to-one ภายใน tolerance 0.35 ม. เพิ่มอีกสอง seed สำหรับทั้งสามเงื่อนไข และใช้ family-cluster bootstrap จาก held-out families

### ผลการศึกษา
ผลรวม nominal จาก 99 held-out families ได้ precision 0.260 (family interval 95% 0.243–0.278), recall 0.851 และ F1 0.399 (0.375–0.422) intermediate จาก 70 families ได้ F1 0.317 (0.291–0.343) และ stress จาก 99 families ได้ F1 0.267 (0.249–0.286) raw marginal 95% coverage บนแกน depth ยังคงใกล้ศูนย์ (0.006, 0 และ 0.017 ตามลำดับ) การ calibration จาก validation ช่วยเพิ่ม marginal z-axis coverage แต่ยังไม่ยืนยัน joint 3D calibration และยังไม่ได้คำนวณ product-specific reachability

### สรุป
ระบบมี false proposals จำนวนมากและ raw depth uncertainty ที่ยังไม่ calibrated ภายใต้เงื่อนไขสังเคราะห์ ผลรองรับการวิเคราะห์ข้อจำกัดและ stress test ไม่ใช่ข้อกล่าวอ้าง localization accuracy สูงหรือ reachability ของผลิตภัณฑ์

**คำสำคัญ:** หุ่นยนต์เก็บเกี่ยวมะพร้าว; 3D localization; depth sensing; synthetic orchard; pinhole camera; uncertainty calibration; family-disjoint evaluation; robotic reachability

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

ประเมินสองเงื่อนไขแยกจากกันบน protocol การสร้าง family เดียวกัน ได้แก่

- **Nominal:** เพิ่ม Gaussian depth noise โดยมี standard deviation 0.005 m และ independent per-pixel dropout probability 0.05
- **Stress:** เพิ่ม Gaussian depth noise โดยมี standard deviation 0.020 m และ independent per-pixel dropout probability 0.25

สำหรับ depth pixels ที่ valid จะเพิ่ม noise และจำกัดค่าต่ำสุดไว้ที่ 0.05 m ส่วน invalid/background pixels คงค่าเป็นศูนย์ พารามิเตอร์เหล่านี้เป็นการรบกวนสังเคราะห์ ไม่ใช่ค่าที่วัดจาก commercial depth camera หรือแบบจำลอง noise ของ sensor ที่ผ่านการสอบเทียบ

### 2.4 การสร้างข้อเสนอเป้าหมายจาก depth เพียงอย่างเดียว

localizer แบ่งภาพ depth เป็น connected components โดยใช้ absolute depth-jump threshold เท่ากับ max(0.025 m, 4σ), relative depth-jump threshold 0.02, ขนาด component ต่ำสุด 6 pixels, สูงสุด 1,200 pixels และ accepted depth range 2.5–5.5 m จากนั้นจำกัด candidate components ไว้ที่ 8–900 pixels ตำแหน่ง candidate ประมาณจากขอบเขตภาพของ component และ median depth โดยใช้ pinhole intrinsics ที่ประกาศไว้ โครงสร้างลำต้นและทางใบไม่ได้ถูกจำแนกเชิงความหมาย จึงอาจสร้าง false proposals ได้

ระหว่างสร้าง proposal ไม่มีการใช้ simulator mask หรือ target identity หลัง inference จะเรียง candidates ตามจำนวน pixels และจับคู่แบบ greedy ทีละหนึ่งกับ simulator target centre ที่เหลือซึ่งใกล้ที่สุด หากระยะ Euclidean centre ไม่เกิน 0.35 m กฎการจับคู่นี้ใช้เพื่อคำนวณ true positives, false positives, false negatives และ localization errors เท่านั้น ไม่ใช่ operational target-association algorithm

### 2.5 การแพร่กระจายความไม่แน่นอนแบบ first-order

ภายหลังได้ขยาย implementation ให้รับ full 7×7 symmetric positive-semidefinite input covariance ของ (u,v,z,fx,fy,cx,cy) และแพร่กระจายด้วย JΣJᵀ โดยยังรองรับ interface แบบ independent variances เดิม การขยายนี้รองรับ correlation ที่ผู้ใช้ระบุ แต่ไม่ได้ประมาณหรือ calibration correlation ดังกล่าว ผลการทดลองและตัวเลข historical campaigns ในต้นฉบับนี้ยังใช้ configuration แบบ independent variances ตามที่อธิบายไว้ข้างต้น และยังไม่มีผล campaign ที่สร้างจาก full-covariance path ใหม่ ได้ขยาย Monte Carlo validator ให้สุ่ม correlated Gaussian inputs จาก covariance ที่กำหนดด้วย semidefinite factorization และเพิ่ม regression tests สำหรับ deterministic replay กับ correlated covariance แล้ว แต่ยังไม่ได้ execute tests เหล่านี้ และยังไม่มีการอ้างผล joint-ellipsoid coverage หรือ calibration ใหม่ ขณะนี้ validator เพิ่มการคำนวณ nominal 3D chi-square ellipsoid coverage ที่ระดับ 50%, 80%, 90%, 95% และ 99% โดยใช้ analytic first-order covariance และรายงานสถานะ undefined เมื่อ covariance เป็น singular เพิ่ม prospective full-rank fixture จำนวน 20,000 draws เพื่อตรวจระดับ coverage 95% ภายใน tolerance ±2 percentage points แล้ว อย่างไรก็ตาม implementation และ fixture นี้ยังไม่ได้ execute เป็น repository tests และยังไม่มีการรายงานผล coverage ใหม่  นอกจากนี้เพิ่ม closed-form fixture สำหรับผลของ correlation ระหว่าง u–z ต่อ variance แกน x และเพิ่ม seeded Monte Carlo-versus-analytic agreement test จำนวน 20,000 draws แล้ว แต่ยังไม่ได้ execute repository tests เหล่านี้ และไม่ถือเป็นหลักฐาน sensor calibration หรือ empirical joint coverage   covariance utility แพร่กระจาย variance ที่กำหนดของ image coordinates, depth และ camera intrinsics ผ่าน Jacobian ของ pinhole projection input variances สำหรับ matched proposals คือ 0.25 pixel² สำหรับ u และ v, σ² สำหรับ depth และ 0.04 สำหรับ fx, fy, cx และ cy แต่ละค่า วิธีนี้ตั้งอยู่บนสมมติฐานว่า input errors เป็นอิสระต่อกันและมี local linearity ไม่ได้จำลอง correlated calibration errors, lens distortion, segmentation uncertainty, target-shape uncertainty หรือ non-Gaussian tails

สำหรับ matched validation targets แต่ละรายการ เก็บ residual ระหว่าง estimated camera-frame position กับ simulator centre แยกตามแกน จากนั้น fit validation-only correction แยกสำหรับ x, y และ z โดย bias คือ median residual และ scale factor คือค่าที่มากกว่าระหว่าง 1 กับ percentile ที่ 95 ของ absolute bias-corrected standardized residual หารด้วย 1.96 แล้วนำ correction เดิมไปใช้กับ held-out test matches โดยไม่ปรับอีกครั้ง corrected marginal axis coverage ไม่ใช่ joint 3D coverage และไม่ยืนยัน calibrated multivariate confidence region

### 2.6 ตัวชี้วัด localization และการวิเคราะห์ทางสถิติ

candidate จะนับเป็น true positive เฉพาะเมื่อจับคู่กับ simulator target ที่ไม่ซ้ำกันภายในระยะ 0.35 m คำนวณ precision, recall และ F1 จากยอดรวม TP/FP/FN ส่วน mean และ 95th-percentile Euclidean centre error คำนวณเฉพาะ matched targets จึงไม่รวม localization errors ของเป้าหมายที่พลาดหรือ false proposals รายงาน raw และ validation-corrected marginal 95% coverage แยกตามแกนพิกัด ชุด held-out test มี 29 scene families ต่อเงื่อนไข ช่วงความเชื่อมั่นคำนวณด้วยการสุ่ม test scene families แบบ replacement (500 replicates ในการวิเคราะห์ดั้งเดิม และ 10,000 replicates ใน retained-prediction post-hoc audit) โดยคง targets ภายใน family เดียวกันไว้ด้วยกันระหว่าง resampling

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

การทดลอง depth-only localization ใช้ 180 scene families ต่อ seed และประเมินสามระดับ sensor condition โดย nominal และ stress ทำสาม seeds ส่วน intermediate ทำสอง additional seeds proposals สร้างจาก depth connected components และใช้ geometry จาก simulator เฉพาะเพื่อ scoring ผลด้านล่าง pool held-out families ข้าม seed และใช้ family-cluster bootstrap 10,000 รอบ โดย cluster คือคู่ seed/family

**ตารางที่ 1 ผล depth-only localization และ uncertainty แบบ pooled จาก held-out families**

| เงื่อนไข | Depth noise / dropout | Held-out families | Precision (95% CI) | Recall (95% CI) | F1 (95% CI) | Mean centre error (95% CI) | p95 centre error | Raw z-axis 95% coverage |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Nominal | 5 มม. / 5% | 99 | 0.260 (0.243–0.278) | 0.851 (0.807–0.898) | 0.399 (0.375–0.422) | 0.152 ม. (0.147–0.156) | 0.223 ม. | 0.006 |
| Intermediate | 10 มม. / 15% | 70 | 0.195 (0.177–0.213) | 0.849 (0.787–0.908) | 0.317 (0.291–0.343) | 0.151 ม. (0.143–0.159) | 0.249 ม. | 0.000 |
| Stress | 20 มม. / 25% | 99 | 0.157 (0.145–0.170) | 0.887 (0.847–0.927) | 0.267 (0.249–0.286) | 0.153 ม. (0.148–0.159) | 0.241 ม. | 0.017 |

จำนวน false proposals รวมเท่ากับ 472 ใน nominal, 488 ใน intermediate และ 926 ใน stress แม้ recall ค่อนข้างสูง แต่ precision และ F1 ยังต่ำ การ calibration ด้วย validation-only bias/scale เพิ่ม pooled marginal z-axis coverage เป็น 0.928, 0.949 และ 0.983 ตามลำดับ อย่างไรก็ตามค่านี้เป็น marginal รายแกน ไม่ใช่ joint 3D coverage และ correction factor ที่สูงไม่ควรถูกตีความว่าเป็นความเชื่อมั่นตำแหน่ง 3D ที่ calibrated แล้ว

![Figure 2. Precision, recall และ F1 ของ localization ภายใต้ depth noise หลายระดับ](../figures/v2_localization_precision_recall.svg)

![Figure 3. Marginal uncertainty coverage ก่อนและหลัง validation-only correction](../figures/v2_uncertainty_coverage.svg)

*ภาพที่ 2. Precision, recall และ F1 แบบ pooled พร้อม family-cluster intervals ภาพที่ 3. Raw เทียบกับ validation-only corrected marginal z-axis coverage ซึ่งไม่ใช่ joint 3D coverage*

![Figure 8. ภาพสังเคราะห์ depth raster และ point cloud จาก pinhole model](../figures/v2_synthetic_depth_and_pointcloud.svg)

*ภาพที่ 8 แสดง scene proxy, depth raster และการ back-project ด้วย pinhole model เป็นภาพสังเคราะห์เชิงอธิบาย ไม่ใช่ raw campaign output หรือค่าที่วัดจาก physical sensor; robot-specific reachability อยู่นอกขอบเขตและไม่ได้ประเมิน*

### 3.1 การรวมผลหลาย seed และ uncertainty

การ bootstrap แบบ pooled สุ่ม held-out scene families ภายในแต่ละ condition โดยรักษา seed/family เป็น cluster ช่วง F1 95% ของ nominal, intermediate และ stress เท่ากับ 0.375–0.422, 0.291–0.343 และ 0.249–0.286 ช่วง mean matched-centre-error เท่ากับ 0.147–0.156 ม., 0.143–0.159 ม. และ 0.148–0.159 ม. ตามลำดับ ค่าประมาณ pooled คำนวณจาก proposals ที่ match และไม่ match ทั้งหมด โดยไม่มีการปรับแต่งบน test set

### 3.2 ขอบเขตการตีความผลซอฟต์แวร์

campaign นี้ประเมินเฉพาะการระบุตำแหน่งจาก depth และการประมาณ uncertainty ของซอฟต์แวร์ ไม่ได้ประเมิน robot-specific reachability, mechanical feasibility, physical integration หรือ field deployment ซึ่งอยู่นอกขอบเขตงานวิจัยนี้ จึงไม่สรุปผลใด ๆ เกี่ยวกับประเด็นดังกล่าวจากพิกัด localization

## 4. อภิปรายผล

ผลหลักคือ recall สูงแต่ precision ต่ำในทุกระดับ noise pooled nominal F1 เท่ากับ 0.399, intermediate 0.317 และ stress 0.267 false proposals เพิ่มจาก 472 ใน nominal เป็น 926 ใน stress แสดงว่า proposal mechanism permissive และเพิ่มภาระ downstream association/planning ในระบบเก็บเกี่ยว

matched-centre error อยู่ประมาณ 0.15 ม. แต่คำนวณเฉพาะ proposals ที่ match และไม่รวม missed targets กับ false proposals จึงไม่ใช่ end-to-end localization error และไม่ใช่หลักฐานความแม่นยำระดับ manipulation tolerance

raw marginal 95% coverage บนแกน depth ใกล้ศูนย์ทุกเงื่อนไข (0.006 nominal, 0 intermediate, 0.017 stress) validation-only correction เพิ่ม marginal z-axis coverage แต่ต้องใช้ axis-wise adjustments สูงและยังไม่ยืนยัน joint 3D calibration marginal coverage ไม่เท่ากับ joint coverage

งานรายงาน localization ในฐานะผลลัพธ์ของซอฟต์แวร์ perception ไม่ใช่ผล manipulation feasibility พิกัดเป้าหมายเพียงอย่างเดียวไม่สามารถยืนยันว่าหุ่นยนต์จริงเข้าถึงหรือเก็บเกี่ยวเป้าหมายได้ ประเด็นปลายทางดังกล่าวอยู่นอกขอบเขตการศึกษานี้และไม่ใช้เป็นเกณฑ์ตัดสิน contribution ด้านซอฟต์แวร์

contribution จำกัดอยู่ที่ multi-seed synthetic stress evaluation ของ depth-only connected-component baseline การรายงาน false proposals และ pooled family-level uncertainty audit ไม่ใช่วิธี localization ความแม่นยำสูงหรือระบบเก็บเกี่ยวที่ทดสอบภาคสนาม งานซอฟต์แวร์ในอนาคตควรเพิ่ม proposal selectivity, ประเมิน depth failure model ที่สมจริงขึ้น, ลดการขยาย uncertainty, ทดสอบ calibration บน scene families อิสระ และเปรียบเทียบกับ depth/RGB-D baselines ที่แข็งแรงกว่า

## 5. ข้อจำกัด

scene generator และ virtual depth process เป็น synthetic approximation แบบง่าย Gaussian perturbation และ pixel dropout อิสระไม่แทน multipath, reflective surfaces, sunlight interference, motion, temporal correlation หรือ calibration drift ของ sensor จริง localizer ใช้ depth discontinuities และ size filters โดยไม่ reject trunk/frond clutter แบบ semantic tolerance 0.35 ม. เป็น evaluation convention ไม่ใช่ manipulation tolerance และ matched-centre error ไม่รวม unmatched targets กับ false proposals

nominal/stress pool 99 held-out families จากสาม seeds ส่วน intermediate pool 70 families จากสอง seeds ช่วง bootstrap สะท้อนความแปรปรวนภายใน synthetic generator เท่านั้น uncertainty model ใช้ first-order Jacobian และ independent input variances; correction เป็น axis-wise ไม่ใช่ joint 3D calibration ไม่มี physical sensor, orchard, robot หรือ harvesting trial robot-specific reachability อยู่นอกขอบเขตและไม่ได้ประเมิน

## 6. สรุป

depth-only connected-component localizer ได้ pooled F1 เท่ากับ 0.399 ใน nominal, 0.317 ใน intermediate และ 0.267 ใน stress precision ยังต่ำและ raw marginal depth-axis coverage ใกล้ศูนย์ validation-only correction เพิ่ม marginal coverage แต่ไม่ยืนยัน joint 3D calibration robot-specific reachability อยู่นอกขอบเขตและไม่ได้ประเมิน ผลระบุ failure modes ของ synthetic localization baseline ไม่ได้ยืนยัน field localization, harvesting capability หรือ physical reachability

## คำประกาศ

ทุนวิจัย ผลประโยชน์ทับซ้อน จริยธรรม บทบาทผู้เขียน การเปิดเผยการใช้ AI และ data/code availability ต้องยืนยันจากข้อมูลจริงและนโยบายวารสาร ห้ามแต่งสังกัด ORCID ทุน หรือพันธมิตรตรวจสอบ


## ชุดภาพสังเคราะห์เพื่อการทำซ้ำและขอบเขตของข้อมูล

สามารถสร้างชุดภาพสาธิต depth visualization ที่ทำซ้ำได้ใน `synthetic_benchmark_assets/C02/` ด้วย generator ที่เพิ่มใน repository และกำหนด `--seed 20270101 --per-paper 6` (ภาพ SVG จำนวน 6 ภาพ) โดยแต่ละระเบียนเก็บ depth raster สังเคราะห์ รูปแบบ invalid pixel/dropout สมมติฐาน noise ค่า camera intrinsics จุดศูนย์กลางเป้าหมายในภาพ และพิกัดศูนย์กลาง 3 มิติจาก simulator ใน camera frame ที่ประกาศไว้ พร้อม generator และ SHA-256 manifest ภาพเหล่านี้เป็น **ข้อมูลสาธิต ไม่ใช่ raw depth frames ที่ใช้ใน campaigns ซึ่งรายงานในบทความ** ค่า noise/dropout เป็นสมมติฐานของ simulator ไม่ใช่ค่าที่วัดหรือ calibration ของเซนเซอร์จริง และไม่ยืนยัน joint 3D uncertainty calibration, physical reachability หรือสมรรถนะภาคสนาม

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

### การตีความหลักฐาน pilot ปัจจุบัน

precision/F1 ต่ำและ false proposals จำนวนมากแสดงว่าขั้นตอน proposal ปัจจุบันยังเลือกเป้าหมายได้ไม่น่าเชื่อถือ raw marginal z-axis coverage ที่เป็นศูนย์แสดง calibration failure ภายใต้ configuration ที่ประเมิน การแก้จาก validation อาจเพิ่ม coverage แต่ไม่ได้ยืนยันสมมติฐาน covariance เดิมด้วยตัวมันเอง และการขยาย covariance มากเกินไปอาจทำให้ช่วง uncertainty ไม่มีประโยชน์ ผลเหล่านี้เป็นผล benchmark ซอฟต์แวร์ ไม่ใช่หลักฐานเกี่ยวกับ depth camera หรือหุ่นยนต์เก็บเกี่ยวจริง

### ภัยคุกคามต่อความเที่ยงตรง

virtual sensor อาจไม่ครอบคลุมความล้มเหลวจากพื้นผิวสะท้อน แสงแดด motion blur temporal correlation calibration drift และ occlusion จริง renderer ใช้ point-splat geometry แบบง่าย และ depth-component proposal อาจรวมผลเข้ากับ trunk/frond clutter ได้ simulator truth แบบ oracle และ proposal แบบง่ายอาจทำให้ความยากของงานคลาดเคลื่อน จำนวน families อาจไม่เพียงพอสำหรับข้อสรุป uncertainty ที่แคบ ข้อจำกัดเหล่านี้จำกัดข้อกล่าวอ้างให้อยู่ภายใน synthetic distribution ที่ประกาศไว้

### เกณฑ์การปล่อยผลงานวิธีการซอฟต์แวร์

ก่อนกล่าวอ้าง contribution ด้าน software localization ต้องตรึง target/coordinate contract, source และ dependency versions, deterministic family splits, non-oracle inference path, fair baselines, validation-only calibration, locked test results, confidence intervals, failure/abstention accounting และ source-to-artifact hashes หากยังมี failure ต้องรายงานเป็น negative result หรือ limitation ห้ามเปลี่ยน test set หรือ acceptance threshold หลังเห็นผล test เพื่อเปลี่ยน failure ให้เป็น pass


## การเพิ่มชุดทดลอง coverage ของ correlated covariance แบบขนาน
เพิ่ม runner สำหรับ Monte Carlo 5 seeds โดยทดสอบ correlation ระหว่าง u–z ที่ −0.5, 0 และ +0.5 จำนวน 20,000 draws ต่อ seed/correlation และคำนวณ nominal joint 3D ellipsoid coverage ที่ระดับ 50%, 80%, 90%, 95% และ 99% พร้อม Wilson intervals แยกตามรอบทดลอง ชุดทดลองนี้ประเมินพฤติกรรมเชิงตัวเลขภายใต้ Gaussian covariance model ที่ประกาศไว้เท่านั้น ไม่ได้ประมาณ covariance จาก sensor จริงหรือยืนยัน field calibration ขณะนี้ยังไม่มีผล execution ของ runner และ regression tests บน target commit จึงยังไม่อ้างผล campaign