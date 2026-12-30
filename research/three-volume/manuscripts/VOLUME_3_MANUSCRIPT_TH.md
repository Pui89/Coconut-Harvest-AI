# Volume 3 — ร่างบทความวิจัยฉบับเต็ม (ภาษาไทย)

**ชื่อเรื่อง:** การตรวจสอบอันตรายแบบ fail-closed และการวางแผนกู้คืนสำหรับหุ่นยนต์เก็บเกี่ยวมะพร้าวในสภาพแวดล้อมสวนจำลอง  
**สถานะเอกสาร:** ร่างบทความ Draft C — ปรับให้ตรงกับผล synthetic planner, retreat และ compound-fault campaigns ล่าสุด ยังมีข้อจำกัดเรื่อง oracle occupancy, generic geometry และ sampled verification **ยังไม่อนุมัติให้ส่งวารสาร**

## บทคัดย่อ

### ที่มาและความสำคัญ
เครื่องจักรเกษตรอัตโนมัติทำงานใกล้คน สัตว์ โครงสร้างเหนือศีรษะ พื้นที่ลาดเอียง และอันตรายจากสภาพแวดล้อม ระบบวางแผนที่สร้างเส้นทางสั้นไม่ได้หมายความว่าปลอดภัย โดยเฉพาะเมื่อข้อมูลเซนเซอร์ขาดหาย ล้าสมัย ขัดแย้ง หรือไม่ถูกต้อง

### วัตถุประสงค์
ประเมินพฤติกรรมของ dynamic-grid planners, retreat verifier และ fail-closed compound-fault supervisor ในชุดสถานการณ์สังเคราะห์ที่กำหนดแน่นอน โดยแยกผล planner, geometric retreat screening และ state-vector fault handling ออกจากกัน

### วิธีการ
ประเมิน deterministic software campaigns แยกกันสามชุด ได้แก่ paired dynamic-grid planner 200 scenarios ใน 50 hazard families เปรียบเทียบ static A* กับ time-expanded A* ที่ได้รับ exact future occupancy schedule; generic two-link DH retreat 500 scenarios เทียบ verifier กับ independent planar forward-kinematics reference ที่สุ่มตรวจ 50 subdivisions ต่อช่วง; และ compound-fault supervisor 500 scenarios ที่ฉีด fault รวม 1,426 events การทดสอบ supervisor ใช้ state vectors และไม่ส่ง actuator commands ไม่มีการเชื่อมต่อหุ่นยนต์หรืออุปกรณ์จริง
### ผลการศึกษา

**ผลการทดลองจำลองนำร่อง (ไม่ใช่หลักฐานความปลอดภัยทางกายภาพ).** ใน paired grid scenarios 200 ฉาก แบ่งเป็น 50 hazard families static A* เกิด collision 77/200 (0.385; family-cluster 95% interval 0.35–0.42) ขณะที่ time-expanded A* ทั้งแบบ allow-wait และ no-wait เกิด collision 0/200 เมื่อได้รับ future occupancy schedule ที่ทราบแน่นอน ใน dynamic retreat campaign 500 ฉากของแขนกล DH สองข้อต่อแบบ generic ใช้ independent closed-form planar kinematics และ dense sampler 50 subdivisions ต่อช่วง พบฉากชน 166 ฉาก verifier อนุมัติ retreat 248 ฉาก เข้า STOP_HOLD 252 ฉาก และไม่พบ false-safe (exact one-sided 95% upper bound 0.0060) มี conservative stops 86 ฉาก ส่วน compound-fault campaign 500 ฉากฉีด fault 1,426 events และเข้า STOP_HOLD ครบ 500 ฉาก ไม่พบ false-safe และไม่มี actuator commands future schedule เป็น oracle และ dense reference ยังเป็น sampling ไม่ใช่ continuous-time proof

### สรุป
ผลงานที่มุ่งพัฒนาคือ protocol simulation ที่ทำซ้ำได้สำหรับทดสอบ fault handling และ recovery decision แบบอนุรักษนิยม ไม่สามารถรับรองเครื่องจักรจริงหรือยืนยันความปลอดภัยภาคสนาม การส่งวารสารต้องมี planner/simulator ที่ทำงานร่วมกันได้ การทดสอบ adversarial ผลเชิงปริมาณ และการเปรียบเทียบกับหลักความปลอดภัยของเครื่องจักรเกษตรที่มีอยู่

**คำสำคัญ:** หุ่นยนต์เกษตร; เครื่องจักรอัตโนมัติ; safety supervision; fail-closed control; fault injection; recovery planning; สวนจำลอง; risk assessment

## 1. บทนำ

หุ่นยนต์เกษตรทำงานในสภาพแวดล้อมที่อันตรายไม่ได้จำกัดอยู่แค่สิ่งกีดขวางนิ่ง คนหรือสัตว์อาจเข้าสู่เขตปฏิบัติงาน มีสายไฟฟ้าเหนือศีรษะ พื้นลาดหรือไม่มั่นคง ลม ใบไม้ และภาระผลผลิตที่อาจตกหล่น อีกทั้ง perception/localization อาจผิดพลาด และอาจเกิด communication หรือ actuation faults ระหว่างปฏิบัติงาน planner จึงต้องอยู่ภายใต้การกำกับด้วย safety constraints ที่ชัดเจนและมีวิธีตอบสนองต่อความไม่แน่นอน

ISO 12100 กำหนดหลักการทั่วไปของการประเมินและลดความเสี่ยงของเครื่องจักร ส่วนชุด ISO 18497:2024 ครอบคลุมหลักการออกแบบ ระบบป้องกันสิ่งกีดขวาง เขตปฏิบัติงานอัตโนมัติ และหลักการ verification/validation สำหรับเครื่องจักรเกษตรที่มีระบบอัตโนมัติบางส่วน กึ่งอัตโนมัติ และอัตโนมัติเต็มรูปแบบ มาตรฐานเหล่านี้เป็นบริบททางวิศวกรรม ไม่ได้หมายความว่างาน simulation นี้ผ่านการรับรองตามมาตรฐาน

งานหุ่นยนต์เกษตรระยะหลังพัฒนาการวางแผนหลบสิ่งกีดขวางสำหรับแขนกลในสวนด้วย RGB-D และ Bi-RRT รวมถึงการวางแผนเส้นทางสวนผลไม้ที่คำนึงถึงความเสี่ยงด้วย guidance-cost map และ safety-uncertainty map งานเหล่านี้แสดงว่า A* บน grid แบบพื้นฐานหรือ state machine แบบ fail-closed เพียงอย่างเดียวไม่ใช่ contribution ใหม่ งานนี้จึงต้องเน้น benchmark ที่ทำซ้ำได้สำหรับ fault injection และ recovery การจัดการ retreat path ที่ยังไม่ผ่านการตรวจสอบ การนับ false-safe อย่างชัดเจน และการแยก scenario families โดย planner grid 2 มิติปัจจุบันเป็นเพียง software baseline ไม่ใช่ dynamic orchard physics model, 3D swept-volume collision checking หรือ independent safety validation

งานประเมินความเสี่ยงของเครื่องจักรเกษตรอัตโนมัติยังชี้ข้อจำกัดของการใช้ข้อมูลความล้มเหลวในอดีตเพียงอย่างเดียวกับระบบอัตโนมัติที่ยังมีข้อมูลเหตุการณ์ไม่มาก การสร้างสถานการณ์ deterministic และการฉีด fault แบบควบคุมจึงอาจช่วยให้ทดสอบซ้ำได้ โดยต้องระบุขอบเขตของ simulator อย่างชัดเจน

บททบทวนของ Wu, Tian และ Ma (2026) สำรวจโครงสร้างแขนกลเก็บเกี่ยวและวิธีวางแผนการเคลื่อนที่ โดยสรุปว่าการวางแผนเรขาคณิตสำหรับเป้าหมายเดี่ยวได้รับการทดสอบค่อนข้างมากแล้ว ขณะที่ trajectory ภายใต้ข้อจำกัด การวางแผนใหม่ออนไลน์ วิธี learning-based และการประสานงานหลายแขนยังมีการทดสอบภาคสนามจำกัด ประเด็นนี้ย้ำข้อจำกัดสองประการของงานปัจจุบัน: planner แบบ grid หรือ fail-closed supervisor ทั่วไปไม่ใช่ novelty claim และผล simulator ต้องรายงานตามระดับ validation ที่เกิดขึ้นจริง contribution ที่อาจพิสูจน์ได้คือ benchmark สถานการณ์/fault ที่ทำซ้ำได้ พร้อม independent retreat verification และ false-safe accounting อย่างชัดเจน ไม่ใช่การรับประกันความปลอดภัย

### 1.1 คำถามวิจัย

สถาปัตยกรรมการวางแผนและ recovery แบบ fail-closed สามารถปฏิเสธข้อเสนอการเก็บเกี่ยวที่ไม่ปลอดภัยหรือทำไม่ได้ และกลับสู่สถานะปลอดภัยที่ผ่านการตรวจสอบได้ในชุดอันตรายและ fault ของสวนจำลองที่ทำซ้ำได้หรือไม่

### 1.2 วัตถุประสงค์

1. กำหนด hazard taxonomy และแยก task objectives ออกจาก safety constraints
2. พัฒนา state machine สำหรับ simulation-only ที่ตรวจสอบ input อย่างอนุรักษนิยม
3. ประเมินการวางแผนภายใต้ static/dynamic obstacles, exclusion zones และ clearance constraints
4. ฉีด fault จาก sensor, localization, communication, route และ actuator model
5. วัด collision, constraint violations, false-safe decisions, safe stops และ recovery outcomes
6. เก็บ raw state-transition และ decision logs เพื่อให้ทำซ้ำได้โดยอิสระ

### 1.3 สมมติฐาน

- H1: การตรวจสอบ preconditions และ margins แบบอนุรักษนิยมช่วยลด constraint violations ใน simulation เมื่อเทียบกับ planner ปกติ
- H2: recovery state machine ที่มี guard ช่วยปรับปรุงผล safe-stop และ recovery ภายใต้ fault ที่ควบคุมได้
- H3: การกำหนดให้ safety inputs ที่ขาดหาย ไม่ถูกต้อง ล้าสมัย ขัดแย้ง หรือไม่ finite นำไปสู่ STOP ช่วยลด false-safe outputs เมื่อเทียบกับค่าเริ่มต้นแบบผ่อนปรน

### 1.4 งานวิจัยที่เกี่ยวข้องและการกำหนดขอบเขต novelty

การเก็บเกี่ยวด้วยหุ่นยนต์ที่คำนึงถึง obstacle และ uncertainty เป็นหัวข้อที่มีงานวิจัยต่อเนื่อง Fu et al. (2026) เสนอ Push-or-Avoid ซึ่งใช้ semantic 3D Gaussian-splatting, uncertainty propagation และ dynamic action shielding สำหรับการเก็บเกี่ยวในสวน Zhao et al. (2026) ทบทวนการวางแผนแขนกลภายใต้ environmental uncertainty รวมถึง multi-objective, contact-aware และ learning-based planning มาตรฐาน ISO 18497-1/-2/-3/-4:2024 ครอบคลุม machine design principles, obstacle-protection systems, autonomous operating zones และ verification/validation principles ตามลำดับ Aby et al. (2024) ยังชี้ว่าการปฏิบัติตามมาตรฐานเพียงอย่างเดียวไม่ได้รับประกันความปลอดภัยของเครื่องจักรเกษตรอัตโนมัติ บทความนี้จึงไม่อ้าง novelty จาก generic obstacle avoidance, dynamic planning, STOP/HOLD logic หรือ safety certification แต่จำกัด contribution ไว้ที่ reproducible fail-closed scenario/fault campaign, false-safe accounting และ planar-kinematics reference ที่ implement แยกจาก DH implementation หลักฐานปัจจุบันยังเป็น simulation ใช้ oracle future occupancy และ sampled temporal reference ไม่ใช่ continuous safety proof หรือ conformity assessment

### การทบทวนงานที่เกี่ยวข้องเพิ่มเติม

งานล่าสุดได้ศึกษาการวางแผนที่คำนึงถึงรูปทรงที่เปลี่ยนตามเวลาและ clearance ระหว่าง sample ของหุ่นยนต์เกษตร (Ge et al., 2026) การวินิจฉัยความขัดข้องและ self-recovery ของหุ่นยนต์เก็บผลไม้ (Sun et al., 2026) และการระบุตำแหน่งเป้าหมายร่วมกับ obstacle avoidance ของแขนกลเก็บเกี่ยว (Xu, 2026) นอกจากนี้ยังมีงานวางแผนแขนกลในสวนผลไม้และ risk-aware planning แล้ว (Liu et al., 2024; Ma et al., 2024; Wu et al., 2026) ดังนั้น dynamic hazard screening, motion-bound inflation, fault injection, STOP_HOLD หรือ state machine ทั่วไปไม่ใช่ novelty algorithm ของงานนี้ contribution ที่อาจปกป้องได้คือ benchmark ความขัดข้อง/อันตรายในสวนมะพร้าวที่ตรึงและทำซ้ำได้ เชื่อมเวลา hazard, การตัดสินใจของ planner, การตรวจ retreat แยกต่างหาก และ false-safe accounting ตัวตรวจ DH-arm ที่เพิ่มใหม่เป็นเพียงองค์ประกอบ simulation ทั่วไป ไม่ใช่ continuous collision proof, safety controller ของหุ่นยนต์จริง หรือหลักฐานการรับรองมาตรฐาน


## 2. วัสดุและวิธีการ

### 2.1 รูปแบบการศึกษาและขอบเขตด้านความปลอดภัย

การศึกษานี้เป็นการประเมินซอฟต์แวร์แบบ simulation-only ประกอบด้วย campaign แยกกันสามชุด ได้แก่ การเปรียบเทียบ dynamic-grid planner, การคัดกรอง dynamic retreat ของแขนกล generic และการกำกับดูแล compound faults แบบ timestamp-aware สร้างสถานการณ์ด้วย deterministic pseudorandom generation และเก็บผลลัพธ์ราย scenario ไม่มีการเชื่อมต่อหุ่นยนต์จริง actuator, emergency-stop circuit, สวนจริง ผู้เข้าร่วมที่เป็นมนุษย์ หรือ field sensor ผลลัพธ์จึงมีเงื่อนไขตามสถานการณ์สังเคราะห์ที่ประกาศไว้ และไม่อาจตีความเป็น accident probabilities, physical risk reduction หรือการปฏิบัติตามมาตรฐาน

### 2.2 การเปรียบเทียบ dynamic-grid planner

paired planner campaign มี 200 scenarios จัดกลุ่มเป็น 50 hazard families โดยมี 4 variants ต่อ family แต่ละ scenario ใช้ occupancy grid ขนาด 7 × 11 มีผนังแนวตั้งคงที่ที่ x = 5 และมีช่องผ่านเพียงตำแหน่ง y = 3 จุดเริ่มต้นคือ [0, 3] และเป้าหมายคือ [10, 3] synthetic moving hazard เคลื่อนตัดเส้นทางตรงตาม time-indexed occupancy schedule ที่มี horizon 16 steps ค่า seed ของ family กำหนดแถวเริ่มต้นและทิศทางของ hazard ส่วน variant ภายใน family เปลี่ยน schedule phase

Static A* ได้รับเฉพาะ static occupancy grid และวางแผนโดยไม่ใช้ future dynamic occupancy ส่วน time-expanded A* ได้รับ grid เดียวกันพร้อม exact future occupancy schedule และประเมินทั้งแบบเปิดและปิดการรอ (waiting) การให้คะแนน collision จัดแนวแต่ละ path step กับ time-indexed occupancy set ที่ตรงกัน schedule ในอนาคตที่แน่นอนเป็น privileged oracle information ดังนั้นการทดลองนี้เปรียบเทียบการวางแผนเมื่อทราบ occupancy ในอนาคตกับ static planner ไม่ใช่การเปรียบเทียบ perception หรือ prediction methods grid นี้ไม่มี robot kinematics, continuous geometry, dynamics หรือ 3D orchard representation

### 2.3 สถานการณ์ retreat ของแขนกล generic

retreat campaign สร้าง 500 scenarios โดยใช้ generic planar two-revolute-joint DH fixture ความยาว link เท่ากับ 0.60 m และ 0.40 m รัศมี link เท่ากับ 0.025 m และ 0.020 m และกำหนดขอบเขตของแต่ละ joint เป็น [−2.5, 2.5] rad ค่า joint เริ่มต้นและค่าสุดท้ายสุ่มอย่างอิสระในช่วง [−1.5, 1.5] rad แต่ละ trajectory มี 11 joint configurations ที่ interpolate แบบ linear ตลอด horizon 10 time intervals

แต่ละ scenario มี moving spherical hazards 1–3 ลูก จุดศูนย์กลางเริ่มต้นของ hazard สุ่มภายในขอบเขตพิกัดรอบ workspace ของแขนกล ความเร็วสุ่มอย่างอิสระภายในช่วงที่ประกาศ และรัศมี hazard สุ่มในช่วง 0.06–0.22 m ตำแหน่ง hazard interpolate แบบ linear ตลอด horizon 10 intervals เดียวกัน แบบจำลองหุ่นยนต์และ hazard เป็น generic synthetic fixtures ไม่ใช่หุ่นยนต์เก็บเกี่ยวมะพร้าวของผลิตภัณฑ์

### 2.4 retreat verifier และ independent reference

verifier ตรวจแต่ละ joint-space interval ด้วย midpoint samples โดยกำหนด maximum joint step 0.04 rad และ uncertainty margin 0.01 m ในแต่ละ substep ใช้ robot-motion bound และ hazard-motion bound เพื่อเพิ่มขนาด spherical obstacles ก่อนตรวจ collision ระหว่าง capsule/sphere ยอมรับ retreat เมื่อการตรวจแบบ sampled ทั้งหมดผ่านเท่านั้น มิฉะนั้นกำหนดผลเป็น STOP_HOLD

reference implementation คำนวณ planar link origins อย่างเป็นอิสระด้วย closed-form two-link forward kinematics และสุ่มตรวจแต่ละ time interval ที่ 50 subdivisions ตรวจระยะระหว่าง link segments กับ moving spherical hazards ดังนั้น reference มี 500 temporal samples ต่อ scenario เป็น comparator ที่เขียนโค้ดแยกและมีความละเอียดการสุ่มสูงกว่า ไม่ใช่ continuous-time swept-volume proof จำนวน false-safe คือจำนวน trajectories ที่ verifier ยอมรับแต่ชนตาม sampled reference นี้

### 2.5 timestamp-aware compound-fault supervisor

supervisor กำหนด boolean preconditions 9 ข้อ ได้แก่ timestamp validity, localization validity, calibration validity, communications validity, base stability, path clearance, exclusion-zone clearance, acceptable target uncertainty และ collection-system readiness นอกจากนี้ต้องมี finite state timestamp และ positive maximum state age หาก state เก่ากว่าเวลาที่อนุญาต มี timestamp ในอนาคต ข้อมูลขาดหายหรือไม่ใช่ boolean, preconditions ไม่ผ่าน หรือ numeric values ไม่ถูกต้อง จะกำหนดเป็น STOP_HOLD ส่วน state ที่ผ่านการตรวจทั้งหมดจะได้ผล REVIEW_REQUIRED ไม่ใช่ motion authorization

compound-fault campaign สร้าง 500 state-vector scenarios แต่ละ scenario ได้รับ false precondition fields ที่สุ่มเลือก 1–4 fields ทุก scenario ลำดับที่สามจะได้รับ stale timestamp เพิ่มเติม (เก่า 10 s เทียบกับ maximum age 2 s) กำหนด evaluation clock คงที่ที่ 1,000 s campaign บันทึก injected fields, decision และ reason supervisor ไม่ส่ง actuator commands; แม้ state ผ่านทุกเงื่อนไขก็ยังเป็น REVIEW_REQUIRED และต้องผ่าน independent verification และ supervised authorization

### 2.6 ผลลัพธ์และการวิเคราะห์ทางสถิติ

ผลลัพธ์ของ planner ประกอบด้วย path-found status และ dynamic collision count ผล retreat ประกอบด้วย reference collision, accepted retreat, STOP_HOLD, false-safe count และ conservative stops (STOP_HOLD ในกรณีที่ sampled reference ไม่พบ collision) ส่วน compound-fault outcomes ประกอบด้วย injected fault events, fail-closed decision และ actuator-command count

ใช้ Wilson 95% intervals สำหรับ binomial proportions ตามที่รายงาน ช่วงความเชื่อมั่นของ planner collisions เพิ่มเติมใช้ scene-family cluster bootstrap 2,000 replicates กรณีไม่พบ false-safe events ใน 500 retreat หรือ fault scenarios รายงาน exact one-sided 95% upper confidence bound ประมาณ 0.0060 ขอบเขตจาก finite sample เหล่านี้ใช้ได้เฉพาะ synthetic scenarios และ reference procedure ที่ทดสอบเท่านั้น paired McNemar comparison แบบ post-hoc ระหว่าง static กับ time-expanded planner ระบุว่าเป็น post-hoc อย่างชัดเจนและมีเงื่อนไขตาม oracle future-occupancy schedule

### 2.7 การทำซ้ำและการนำไปใช้

campaigns implement ด้วย Python modules ที่พึ่งพา dependency น้อย สำหรับ grid planning, time-expanded planning, DH kinematics, dynamic retreat verification และ timestamp-aware supervision retreat campaign ใช้ fixed seed 901 ส่วน compound-fault campaign ใช้ deterministic seed และ fixed evaluation time ตามที่ประกาศ เก็บ source modules, regression tests และ historical CI run identifiers ไว้ใน repository ส่วน exact runner inventory, per-run package manifest, independent clean-checkout reproduction และ final source-to-figure checksums ยังอยู่ระหว่างดำเนินการ

**หลักฐานการรันที่เก็บถาวร:** [Coconut Research CI run 52487767811](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52487767811), source commit `3ef88522eac78d930a4249b40dbca12c0812e819`; evidence artifact [18129828513](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52487767811/artifacts/18129828513), SHA-256 `c4a25f6eb7a662ce8ae9bc6051acdd6584481faba34e74dbd96f1c025330d2f3` หลักฐานนี้เป็นการรัน synthetic research ในอดีต ไม่ใช่การรันซ้ำบน documentation branch ปัจจุบันและไม่ใช่ independent reproduction

**การตรวจสอบ GitHub ปัจจุบันที่ใช้อ้างอิงผลทดลอง (2026-12-30):** [Coconut Research CI run 52816427360](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52816427360) สำเร็จบน commit `1965980cc681722a88abc0e4480170b8df749a19` โดยผ่าน tool-level unit tests 24 รายการ และ three-volume regression tests 110 รายการ รวม 134 รายการ พร้อม shared synthetic-data audit, render-manifest audit และ integrated synthetic benchmark campaigns ทั้งสามเรื่อง Evidence artifact [coconut-research-ci-evidence, artifact 18266864739](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52816427360/artifacts/18266864739), SHA-256 `8a7d38f6993cde18a5375971b6bbdfdf0ffbc83b68b42eb214845574d8b62d61` runtime คือ Ubuntu 26.04.1 / `ubuntu-26.04` image / CPython 3.11.18 นี่เป็นหลักฐาน CI ของ repository ไม่ใช่ independent reproduction หรือ physical validation

### 2.8 การตีความด้านความปลอดภัย

ผล STOP_HOLD คือการหยุดแบบอนุรักษนิยม ไม่ใช่ความสำเร็จของ recovery retreat ที่ verifier ยอมรับเป็นเพียง RETREAT_VERIFIED_SAMPLED ภายใต้ generic fixture ไม่ใช่หลักฐานความปลอดภัยทางกายภาพ state ที่ได้ REVIEW_REQUIRED ไม่ใช่การอนุญาตให้เคลื่อนที่ ไม่มีผลการศึกษาใดแสดง physical emergency-stop chain, stopping distance, structural stability, human detection, actuator safety หรือ conformity กับ ISO standards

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

ดำเนินการทดลองจำลองนำร่อง 3 ชุด โดยใช้ source revision เดียวกัน

**การเปรียบเทียบ dynamic-grid planner แบบ paired.** ประเมิน 200 scenarios แบ่งเป็น 50 hazard families โดยมี 4 variants ต่อ family static A* พบ collision 77/200 เส้นทาง (rate 0.385; exact one-sided 95% upper bound interval 0.320–0.454; family-cluster bootstrap interval 0.35–0.42) ส่วน time-expanded A* พบ 0/200 ทั้งแบบ allow-wait และ no-wait (Wilson upper 95% 0.0188; family-cluster interval 0–0) ทุกวิธีหาเส้นทางได้ครบ 200 ฉาก อย่างไรก็ตาม time-expanded planners ได้รับ future occupancy schedule ที่ถูกต้องแน่นอน จึงเป็นการเปรียบเทียบภายใต้ข้อมูล oracle ไม่ใช่ perception/prediction

**Dynamic retreat verifier.** ประเมิน 500 scenarios ด้วย generic two-revolute-joint DH arm เทียบ dense temporal reference ที่ใช้ independent closed-form planar forward kinematics และแบ่ง 50 subdivisions ต่อช่วง (500 reference samples ต่อ scenario) พบฉากชน 166 ฉาก (rate 0.332; exact one-sided 95% upper bound interval 0.292–0.374) verifier ยืนยัน retreat 248 ฉาก (verified fraction 0.496; exact one-sided 95% upper bound interval 0.452–0.540) และเข้า STOP_HOLD 252 ฉาก ไม่พบ false-safe เทียบกับ sampled reference (Wilson upper 95% 0.0060) และมี conservative stops 86 ฉาก รวมตรวจ hazard pairs 22,723 คู่ independent planar FK ผ่าน regression cross-check กับ DH implementation แต่ temporal reference ยังเป็น high-resolution sampling ไม่ใช่ formal continuous-time proof

**Compound-fault supervisor.** 500 scenarios มี fault events รวม 1,426 events ทุก scenario เข้า fail-closed STOP_HOLD ทั้ง 500 ฉาก (exact one-sided 95% upper bound interval 0.992–1.000) ไม่พบ false-safe (Wilson upper 95% 0.0060) และไม่มีการส่ง actuator commands การทดลองนี้ทดสอบ supervisor logic เท่านั้น ไม่ได้พิสูจน์การตรวจจับ fault หรือการตอบสนองของเครื่องจักรจริง

| Campaign | จำนวนฉาก | ผลหลัก | ขอบเขต |
|---|---:|---|---|
| Static vs time-expanded A* | 200 / 50 families | Static 77/200 collisions (0.385; family CI 0.35–0.42); time-expanded 0/200 | ได้รับ future occupancy แบบ oracle; discrete grid |
| Dynamic retreat verifier | 500 | verified 248; STOP_HOLD 252; false-safe 0; conservative stops 86 | Generic DH arm; independent planar FK + sampled temporal reference |
| Compound-fault supervisor | 500 | 1,426 fault events; STOP_HOLD 500/500; false-safe 0 | Synthetic state vector; ไม่มี actuator output |

![Figure 4. อัตรา collision ของ dynamic-grid planner ใน Paper 3](../figures/v3_planner_collision_rate.svg)

![Figure 5. ผลลัพธ์ dynamic retreat verifier](../figures/v3_dynamic_retreat_outcomes.svg)

![Figure 6. ผลลัพธ์ compound-fault supervisor](../figures/v3_compound_fault_outcomes.svg)

*ภาพที่ 4–6. ผลขึ้นกับสถานการณ์สังเคราะห์, oracle occupancy และ generic arm geometry*

### 3.x การตรวจแบบจับคู่และ exact-binomial ภายหลัง

การวิเคราะห์แบบจับคู่ของ planner scenarios 200 รายการ (50 hazard families) พบ dynamic-occupancy collisions 77/200 สำหรับ static A* และ 0/200 สำหรับ time-expanded ทั้งสองแบบ โดย exact paired McNemar test ได้ p = 1.32 × 10⁻²³ อย่างไรก็ตาม ผลนี้เกิดภายใต้เงื่อนไขที่ time-expanded planners ได้รับตาราง future occupancy ที่ทราบแน่นอนล่วงหน้า จึงยังไม่แสดงสมรรถนะเมื่อ occupancy มีความไม่แน่นอนหรือมาจากการพยากรณ์ ทั้งแบบ wait และ no-wait ให้ผลเหมือนกันในชุดสถานการณ์นี้ ใน dynamic-retreat campaign 500 สถานการณ์ ยอมรับ retreat 248 สถานการณ์ เข้าสู่ STOP_HOLD 252 สถานการณ์ และไม่พบ false-safe เมื่อเทียบกับ sampled reference ที่แบ่ง 50 ช่วงต่อ interval โดย exact one-sided 95% upper bound ของอัตราเหตุการณ์ในตัวอย่างนี้เท่ากับ 0.0060 ใน compound-fault campaign 500 สถานการณ์ มี fault events 1,426 รายการ และเข้าสู่ STOP_HOLD ครบ 500 สถานการณ์ ไม่พบ false-safe และไม่มี actuator command โดย upper bound เท่ากับ 0.0060 เช่นกัน ขอบเขตเหล่านี้ใช้ได้เฉพาะสถานการณ์สังเคราะห์ที่กำหนดและ sampled reference เท่านั้น ไม่ใช่หลักฐานความปลอดภัยทางกายภาพแบบ continuous-time

## 4. อภิปรายผล

planner campaign ขยายเป็น 200 scenarios และ 50 families ส่วน retreat reference ใช้ independent planar FK แยกจาก DH implementation แต่ยังเป็น temporal sampling planner ยังคงได้รับ oracle future occupancy และผล false-safe เป็นศูนย์ไม่ได้เป็น continuous-time guarantee หรือหลักฐานความปลอดภัยทางกายภาพ

smoke campaigns แสดงว่า software ปัจจุบันสามารถรัน fault injection แบบ deterministic และตรวจเส้นทางบน 2D grid ภายใต้นิยาม scenario ที่ป้อนให้ได้ standalone fault campaign ตรวจพบ injected faults ทั้ง 126 รายการ แต่มี retreat requests เพียง 7 จาก 14 รายการที่มีเส้นทางถอยผ่านการตรวจสอบ นี่ไม่จำเป็นต้องหมายถึงระบบล้มเหลว เพราะเมื่อไม่สามารถยืนยันความปลอดภัยของ retreat ได้ การคงสถานะ STOP_HOLD คือผลแบบ fail-closed ที่ตั้งใจไว้ อย่างไรก็ตาม อีกเจ็ดกรณีต้องวิเคราะห์แยกตาม fault type และ scenario family ก่อนกล่าวอ้างสมรรถนะ recovery จำนวน STOP_HOLD รวม 133/140 เป็นเพียงสถิติเชิงพรรณนา ไม่ใช่ตัวชี้วัดประสิทธิผลด้านความปลอดภัย

2D grid campaign แยกต่างหากตรวจพบ injected faults 55/55 และไม่พบ grid-path collisions หรือ false-safe decisions ใน 120 scenarios ผลศูนย์ดังกล่าวขึ้นกับ grid geometry, obstacle definitions, event logic และจำนวน scenario ที่ทดสอบ ไม่ได้แปลว่าความเสี่ยงจริงเป็นศูนย์หรือความน่าจะเป็นอุบัติเหตุภาคสนามต่ำมาก minimum clearance 0.10355 เมตรผูกกับ abstraction ของ cell 0.25 เมตรและ footprint หนึ่ง cell จึงห้ามตีความเป็นระยะ clearance เชิงกล

time-expanded A* เพิ่มขอบเขตการทดสอบการวางแผนโดยอนุญาตให้รอเมื่อมี dynamic-occupancy schedule ที่กำหนดไว้ แต่ไม่ได้แก้ปัญหา perception หรือ prediction และการรู้ตารางการเคลื่อนที่ล่วงหน้าอาจมองโลกดีเกินจริงเมื่ออนาคตไม่แน่นอน ส่วน sampled joint-trajectory checker เพิ่มการตรวจ collision ระหว่าง configuration แต่ capsule/sphere approximation และจำนวน sample จำกัดอาจพลาด collision ระหว่าง sample เครื่องมือทั้งสองไม่ได้เปลี่ยนการทดลอง 2D grid ให้กลายเป็น integrated 3D orchard safety benchmark

ดังนั้น contribution ที่ควรประเมินคือ benchmark ที่ทำซ้ำได้สำหรับ fail-closed hazard handling, independent retreat verification, dynamic occupancy และ false-safe accounting ไม่ใช่การอ้าง state machine ใหม่หรือ certified safety ต้องเปรียบเทียบกับ nominal planners และ permissive-input baselines บน scenario sets ที่ตรึงไว้และแยก family หลักการ ISO 12100 และ ISO 18497:2024 เป็นบริบทด้านวิศวกรรม แต่ software study นี้ไม่ได้ยืนยัน compliance กับมาตรฐานดังกล่าว


## 5. ข้อจำกัด

campaign ปัจจุบันเป็น deterministic 2D event/grid smoke tests ไม่ใช่ integrated 3D orchard simulation dynamic-occupancy planner สมมติว่าทราบ schedule ในอนาคต จึงไม่ได้ทดสอบ perception/prediction ภายใต้ความไม่แน่นอน trajectory checker ตรวจ configuration ที่สุ่มตัวอย่างด้วย capsule/sphere approximation และไม่พิสูจน์ continuous swept-volume safety ยังไม่มี baseline comparison ที่ครบ, family-held-out evaluation, adversarial scenario coverage, independent retreat verification ในทุกกรณี, independent safety review หรือ physical validation ไม่ได้ทดสอบ human/animal dynamics, mechanical stopping distance, structural failure, wind, sensor degradation แบบสมจริง หรือ common-cause failures จึงไม่สามารถกล่าวอ้าง risk reduction, functional safety, compliance หรือ field reliability


## 6. สรุป

หลักฐานปัจจุบันรองรับได้เฉพาะ simulation ที่มีขอบเขตชัดเจนสำหรับ dynamic-grid planning, sampled DH-arm retreat verification และ fail-closed compound-fault supervision มี family-cluster intervals และ Wilson intervals แล้ว และ dense reference ใช้ independent planar FK แต่ยังเป็น sampling ภายใต้ generic geometry และ oracle schedule งานฉบับสมบูรณ์ต้องเปรียบเทียบ planner ภายใต้ข้อมูลเดียวกัน เพิ่ม hazard prediction uncertainty ใช้ geometry 3D ของผลิตภัณฑ์ และทำ collision analysis แบบ continuous หรือ conservative bound พร้อม independent safety review ไม่มีข้อกล่าวอ้างด้านความปลอดภัยทางกายภาพหรือการรับรองมาตรฐาน

## คำประกาศ

ทุนวิจัย ผลประโยชน์ทับซ้อน จริยธรรม บทบาทผู้เขียน การเปิดเผยการใช้ AI และ data/code availability ต้องกรอกตามข้อเท็จจริงและกฎวารสาร ห้ามแต่งสังกัด ORCID ทุน หรือการอนุมัติ

## เอกสารอ้างอิง

1. International Organization for Standardization. (2010). *ISO 12100:2010 Safety of machinery — General principles for design — Risk assessment and risk reduction*. https://www.iso.org/standard/51528.html
2. International Organization for Standardization. (2024). *ISO 18497-1:2024 Agricultural machinery and tractors — Safety of partially automated, semi-autonomous and autonomous machinery — Part 1: Machine design principles and vocabulary*. https://www.iso.org/standard/82684.html
3. International Organization for Standardization. (2024). *ISO 18497-2:2024 Agricultural machinery and tractors — Safety of partially automated, semi-autonomous and autonomous machinery — Part 2: Design principles for obstacle protection systems*. https://www.iso.org/standard/82686.html
4. International Organization for Standardization. (2024). *ISO 18497-3:2024 Agricultural machinery and tractors — Safety of partially automated, semi-autonomous and autonomous machinery — Part 3: Autonomous operating zones*. https://www.iso.org/standard/82687.html
5. International Organization for Standardization. (2024). *ISO 18497-4:2024 Agricultural machinery and tractors — Safety of partially automated, semi-autonomous and autonomous machinery — Part 4: Verification methods and validation principles*. https://www.iso.org/standard/82688.html
6. Aby, G. R., Issa, S. F., & Chowdhary, G. (2024). Safety Risk Assessment of an Autonomous Agricultural Machine. *Journal of Agricultural Safety and Health, 30*(1), 1–15. https://doi.org/10.13031/jash.15756
7. Liu, Z., Sampurno, R. M., Abeyrathna, R. M. R. D., Nakaguchi, V. M., & Ahamed, T. (2024). Development of a Collision-Free Path Planning Method for a 6-DoF Orchard Harvesting Manipulator Using RGB-D Camera and Bi-RRT Algorithm. *Sensors, 24*(24), 8113. https://doi.org/10.3390/s24248113
8. Song, L., Bai, Z., Ma, W., Yang, S. X., Hong, S., & Su, L. (2026). Risk-aware Neural Lazy-Theta* path planning for orchard picking robots in complex terrains. *Computers and Electronics in Agriculture, 251*, 112015. https://doi.org/10.1016/j.compag.2026.112015

9. Wu, Y., Tian, Z., & Ma, W. (2026). Research status and challenges of robot arms and motion path planning for ground-based fruit and vegetable harvesting robots. *Agronomy, 16*(19), 1915. https://doi.org/10.3390/agronomy16191915

10. Sun, M., Zhao, C., Yang, L., Liu, H., Hu, S., & Xiong, Y. (2026). Vision-based early fault diagnosis and self-recovery for strawberry harvesting robots. *Artificial Intelligence in Agriculture*, in press, corrected proof (available online 2 June 2026). https://doi.org/10.1016/j.aiia.2026.05.009
11. Ge, Z., Lu, W., Gao, H., & Chen, P. (2026). Morphology-aware model predictive path integral control for agricultural robot navigation. *Frontiers in Robotics and AI, 13*. https://doi.org/10.3389/frobt.2026.2033499
12. Xu, Y. (2026). Harvesting target positioning and robotic arm obstacle avoidance algorithm based on improved YOLOv8 and BIT*. *Frontiers in Mechanical Engineering, 12*, 1741396. https://doi.org/10.3389/fmech.2026.1741396

13. Fu, H., Li, T., Feng, Q., & Chen, L. (2026). Push-or-Avoid: Deep reinforcement learning of obstacle-aware harvesting for orchard robots. *Agriculture, 16*(6), 670. https://doi.org/10.3390/agriculture16060670
14. Zhao, J., Yu, Y., Wu, G., Chen, L., & Zhu, Q. (2026). Path planning for agricultural harvesting manipulators under environmental uncertainty: Optimization objectives, engineering trade-offs, and learning-based adaptation. *Smart Agricultural Technology, 14*, 102418. https://doi.org/10.1016/j.atech.2026.102418

**หมายเหตุการตรวจอ้างอิง:** ตรวจสอบ edition/status ของมาตรฐานและ metadata บทความอีกครั้งก่อนส่งวารสาร

## ภาคผนวก A: รายละเอียดเพิ่มเติมด้านวิทยาศาสตร์และระเบียบวิธี — C03

### ขอบเขตระบบและข้อกล่าวอ้างด้านความปลอดภัย

งานนี้ประเมินการตัดสินใจของซอฟต์แวร์ในสภาพแวดล้อมสังเคราะห์ที่กำหนดไว้ ไม่ได้ประเมินเครื่องจักรเกษตรทั้งระบบ ฟังก์ชันความปลอดภัยที่ได้รับการรับรอง หรือวงจร emergency stop ทางกายภาพ ขอบเขตระบบประกอบด้วย scenario generator, planner, state-estimator abstraction, safety supervisor, fault injector และ event recorder ส่วนการเบรกเชิงกล ความแข็งแรงโครงสร้าง human factors ขั้นตอนผู้ปฏิบัติงาน sensor diagnostics จริง และพลวัตสิ่งแวดล้อมยังอยู่นอกขอบเขตที่พิสูจน์แล้ว เว้นแต่จะเพิ่มและตรวจสอบโดยอิสระ

ค่าประมาณหลักคือความถี่ของการตัดสินใจที่ไม่ปลอดภัยหรือไม่พร้อมใช้งานใน held-out synthetic hazard/fault families ค่ารองคือสัดส่วน fault ที่นำไปสู่ safe state ที่จำแนกได้ถูกต้อง หรือ recovery outcome ที่ประกาศไว้ ค่าทั้งหมดมีเงื่อนไขตาม hazard taxonomy และ abstraction ใน simulator ไม่ใช่ค่าความน่าจะเป็นอุบัติเหตุในโลกจริง

### อนุกรมวิธานอันตรายและสถานะการทำงาน

hazard record แต่ละรายการควรระบุ initiating condition, observable evidence, เหตุผลด้าน severity, exposure context, subsystem ที่ได้รับผล, detection deadline, safe response และ recovery preconditions กลุ่มอันตรายควรครอบคลุมคนหรือสัตว์เข้าสู่ exclusion zone, สิ่งกีดขวางเหนือศีรษะหรือพื้น, ฐานไม่มั่นคง, สภาพแวดล้อมเกินขีดจำกัด, target pose ล้าสมัยหรือขัดแย้ง, sensor dropout, coordinate-frame mismatch, communication timeout, เส้นทางหลักถูกปิดกั้น, เส้นทางถอยถูกปิดกั้น, actuator/joint fault และเครื่องมือเก็บเกี่ยวไม่พร้อม ทั้งหมดเป็นหมวดสถานการณ์ ไม่ใช่การอ้างว่าจำลองครบทุกกรณีแล้ว

state machine ต้องแยกอย่างน้อย NORMAL, DEGRADED, STOP_HOLD, RECOVERY_PENDING, RECOVERY_EXECUTING และ RECOVERY_FAILED การเปลี่ยนสถานะต้องมี guards, input freshness checks, command acknowledgement และ timeout handling ที่ชัดเจน การกลับ NORMAL ต้องมีหลักฐานว่า fault เริ่มต้นหายไปและเงื่อนไขความปลอดภัยที่เกี่ยวข้องกลับมาครบ การส่ง reset command เพียงอย่างเดียวไม่ใช่หลักฐานว่าฟื้นคืนการทำงานแล้ว

### สัญญาระหว่าง planner และ supervisor

Planner เสนอ trajectory แต่ไม่มีอำนาจอนุมัติให้เคลื่อนที่เอง Supervisor ต้องตรวจ trajectory แยกต่างหากกับ safety state และข้อจำกัดที่มีอยู่ record ของ interface ควรประกอบด้วย trajectory ID, timestamp, coordinate frame, predicted-occupancy assumptions, clearance margin, fault state, supervisor decision, reason code และ event-log sequence number ข้อมูลที่ล้าสมัยหรือขัดแย้งต้องทำให้ระบบ fail closed หาก planner ใช้ oracle future occupancy ต้องระบุว่าเป็นการจำลองที่รู้อนาคต ไม่ใช่ perception หรือ prediction

### การออกแบบ fault injection

fault campaign ต้องกำหนด injection point, onset rule, duration, severity, observability, combination policy และ safe response ที่คาดหวังก่อนรัน การทดสอบ single fault ใช้ตรวจ transition coverage ส่วน compound fault ใช้ตรวจ interaction และข้อจำกัด common-cause scenario family ต้องถูกแบ่งเป็นชุดทั้ง family เพื่อไม่ให้ fault traces ที่คล้ายกันอยู่ทั้ง development และ evaluation campaign ควรมี negative controls, nominal scenarios และกรณีที่ไม่สามารถ recover ได้โดยตั้งใจ เพื่อประเมิน STOP_HOLD และการปฏิเสธในฐานะผลลัพธ์ที่ถูกต้อง

### การตรวจ trajectory และ retreat

trajectory checker แบบสุ่มตัวอย่างอาจพลาดการชนระหว่าง sample ต้นฉบับต้องรายงาน temporal/spatial sampling resolution, geometric approximation, obstacle inflation, uncertainty margin และ blind spots ที่ทราบ การตรวจ retreat ของ generic DH arm แบบ sampled ไม่ใช่ continuous-time proof และไม่ใช่การตรวจแขนกลผลิตภัณฑ์ เกณฑ์ในอนาคตที่เข้มขึ้นควรใช้ conservative swept-volume bounds หรือ continuous collision checking กับ geometry จาก CAD พร้อมการทบทวนสมมติฐานและ implementation โดยอิสระ

### ประเภทผลลัพธ์และการใช้ตัวหาร

ต้องรายงานแยก unsafe authorization, false-safe decision, correct STOP_HOLD, unnecessary stop, successful recovery ตามกฎจำลอง, recovery rejection, recovery timeout และ unresolved state การเข้าสู่ STOP_HOLD ไม่ใช่ successful recovery การปฏิเสธแบบ conservative อาจเป็นผลด้านความปลอดภัยที่ถูกต้องเมื่อหลักฐานไม่เพียงพอ ทุกอัตราต้องแสดง numerator, denominator, จำนวน families และ confidence interval การไม่พบ false-safe ใน synthetic campaign ที่มีจำนวนจำกัดไม่ได้พิสูจน์ว่าความเสี่ยงเป็นศูนย์

### การตีความหลักฐานปัจจุบัน

หลักฐานปัจจุบันรองรับเฉพาะ discrete-grid planning tests, generic two-link DH retreat fixture ที่ตรวจแบบ temporal sampling และ state-vector fault-injection campaigns เท่านั้น Time-expanded planner ได้รับ oracle future occupancy, retreat reference เป็น sampled check ไม่ใช่ continuous proof และแขนกลไม่ใช่หุ่นยนต์ผลิตภัณฑ์ ดังนั้นผลเป็นการศึกษาความเป็นไปได้ของวิธีซอฟต์แวร์ภายใต้สมมติฐานที่เรียบง่าย ไม่ได้พิสูจน์การลดความเสี่ยงทางกายภาพ การรับรองความปลอดภัย continuous collision avoidance หรือความเชื่อถือได้ในสวนจริง

### ภัยคุกคามต่อความเที่ยงตรง

scenario generator อาจละ hazard สำคัญหรือกำหนดความถี่เหตุการณ์ไม่สมจริง oracle future occupancy ให้ข้อมูลล่วงหน้าที่ระบบจริงอาจไม่มี discrete grid และ generic arm geometry ไม่แทน 3D kinematics หรือ contact dynamics การสุ่มตัวอย่างตามเวลาอาจพลาดการชนชั่วขณะ fault injection ไม่จำลอง hardware failure และ common-cause dependencies ได้ทั้งหมด จำนวน synthetic scenarios จำกัดไม่สามารถใช้ประมาณ accident probability จริงได้ และยังไม่มี independent safety engineering review หรือ physical validation

### เกณฑ์ก่อนยกระดับข้อกล่าวอ้างด้านความปลอดภัย

ข้อกล่าวอ้างที่เข้มขึ้นต้องมี CAD และ actuator models เฉพาะผลิตภัณฑ์ fault models ของ sensor/communication ที่ผ่านการตรวจสอบ collision checking แบบ conservative การวิเคราะห์ stopping distance และ stability เกณฑ์ยอมรับที่ derive จาก hazard, adversarial held-out scenario families, independent code/safety review และ physical testing ภายใต้การกำกับดูแลที่เหมาะสม การอ้างมาตรฐานเป็นบริบทการออกแบบ ไม่ได้แปลว่าผ่านมาตรฐาน จนกว่าจะครบให้รายงานเป็นหลักฐานซอฟต์แวร์สังเคราะห์เท่านั้นและคงสถานะ journal submission NO-GO
