> **การตรวจสอบการจัดแนวเวลา (2027-01-01):** ถอนผลนับ collision เดิมของการเปรียบเทียบ static กับ dynamic ออกจากการใช้อ้างอิงชั่วคราวจนกว่าจะรันซ้ำด้วยการแก้ไขแล้ว Static A* คืนเส้นทางที่จุดแรกอยู่ ณ เวลา \(t=0\) แต่ future-occupancy schedule เริ่มที่เวลา \(t=1\) ตัวให้คะแนนที่แก้ไขจะเปรียบเทียบ path index 1 กับ occupancy frame แรกของอนาคต และถือว่าหุ่นยนต์คงอยู่ที่ตำแหน่งปลายทางตลอดช่วงเวลาประเมินที่เหลือ ห้ามอ้างอัตรา collision ของ static baseline รุ่นก่อน จนกว่า full campaign ที่แก้ไขแล้วจะเสร็จและสร้างตารางกับรูปใหม่

# การตรวจสอบอันตรายเคลื่อนไหวแบบ fail-closed และการวางแผนฟื้นคืนสำหรับการเก็บเกี่ยวมะพร้าวด้วยหุ่นยนต์ในสวนสังเคราะห์ตามสถานการณ์

**ชื่อเรื่อง:** การตรวจสอบอันตรายเคลื่อนไหวแบบ fail-closed และการวางแผนฟื้นคืนสำหรับการเก็บเกี่ยวมะพร้าวด้วยหุ่นยนต์ในสวนสังเคราะห์ตามสถานการณ์  
**English title:** Scenario-Based Fail-Closed Dynamic-Hazard Verification and Recovery Planning for Robotic Coconut Harvesting in Synthetic Orchard Environments  
**ผู้เขียน:** Nuanmanee Phromnil; Olarik Surinta  
**สังกัด, ORCID และผู้ประสานงานบทความ:** [รอยืนยันจากผู้เขียน]  
**สถานะเอกสาร:** ร่างบทความ Draft D — งานซอฟต์แวร์สังเคราะห์เท่านั้น predictor แบบ reflection-aware ประเมินได้เฉพาะ motion model ที่กำหนด และเพิ่มการทดสอบ direction reversal, stop-go และ acceleration ที่อยู่นอกสมมติฐานแล้ว; ผลยืนยัน 5 seeds ยังรอ CI ไม่มีการอ้างความปลอดภัยของหุ่นยนต์จริงหรือการรับรองมาตรฐาน **ยังไม่อนุมัติให้ส่งวารสาร**

## บทคัดย่อ

### ที่มาและความสำคัญ
การวางแผนหุ่นยนต์เกษตรต้องคำนึงถึงสิ่งกีดขวางเคลื่อนที่และ fault ที่อาจทำให้ sensor data, target pose หรือ retreat route ใช้ไม่ได้ planner ที่ได้รับ future occupancy ที่ทราบแน่นอนไม่เทียบเท่ากับ planner ที่ทำงานภายใต้ prediction uncertainty

### วัตถุประสงค์
ประเมิน static/time-expanded planning, ตัวพยากรณ์ occupancy ที่ไม่รู้อนาคต, swept-volume screening แบบ interval สำหรับแขนกล generic, sampled retreat verification และ timestamp-aware compound-fault supervisor ใน software campaigns แบบสังเคราะห์

### วิธีการ
ประกอบด้วย planner comparison 200 scenarios, non-oracle constant-velocity prediction 400 scenarios จากสอง seed โดยใช้เพียงข้อมูลย้อนหลังสอง observations, adaptive interval-bounded planar two-link collision campaign 480 cases เทียบ dense numerical reference, generic-arm retreat 500 scenarios และ compound-fault 500 scenarios โดย oracle planner ได้รับ exact future occupancy แต่ predictor ไม่ได้รับ

### ผลการศึกษา
Static A* ชน 74/200 scenarios ขณะที่ oracle time-expanded planner ไม่ชน 0/200 ใน non-oracle campaign ทั้ง static A* และ constant-velocity predictor ชน 148/400 scenarios เท่ากัน จึงยังไม่ดีขึ้นจาก baseline interval verifier พบ collision 298 cases และ certified-clear 182 cases โดยไม่มี false-certified-clear เทียบ dense reference ใน 480 cases retreat verifier แบบ sampled ยืนยัน 252/500 cases และเข้า STOP_HOLD 248 cases ส่วน compound-fault supervisor เข้า STOP_HOLD ครบ 500 scenarios หลังฉีด fault 1,400 events

### สรุป
ผลชี้ให้เห็นช่องว่างระหว่าง oracle planning กับ prediction ภายใต้ occupancy ที่ไม่แน่นอน interval-bounded screening เข้มกว่า waypoint sampling ภายใน planar model ที่กำหนด แต่ยังไม่มีผลทดลองใดพิสูจน์ physical safety, product-specific collision freedom หรือ field reliability

**คำสำคัญ:** หุ่นยนต์เกษตร; dynamic obstacle planning; occupancy prediction; fail-closed supervision; fault injection; swept-volume screening; synthetic orchard; reproducibility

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

การศึกษานี้เป็นการประเมินซอฟต์แวร์แบบ simulation-only ประกอบด้วย campaign แยกกันห้าชุด ได้แก่ dynamic-grid planner, non-oracle occupancy prediction, interval-bounded swept-volume screening, generic-arm dynamic retreat และ timestamp-aware compound-fault supervision สร้างสถานการณ์ด้วย deterministic pseudorandom generation และเก็บผลลัพธ์ราย scenario ไม่มีการเชื่อมต่อหุ่นยนต์จริง actuator, emergency-stop circuit, สวนจริง ผู้เข้าร่วมที่เป็นมนุษย์ หรือ field sensor ผลลัพธ์จึงมีเงื่อนไขตามสถานการณ์สังเคราะห์ที่ประกาศไว้ และไม่อาจตีความเป็น accident probabilities, physical risk reduction หรือการปฏิบัติตามมาตรฐาน


งานนี้กำหนดขอบเขตเป็นการวิจัยและพัฒนาซอฟต์แวร์ด้านการแทนสถานะอันตรายที่เปลี่ยนแปลงตามเวลา การพยากรณ์ การวางแผนเส้นทางตามเวลา การคัดกรองการชนด้วยช่วงขอบเขต ตรรกะกำกับดูแลความขัดข้อง และการตรวจสอบการฟื้นตัวในสถานการณ์จำลอง งานนี้ไม่ได้ออกแบบหรือรับรองหุ่นยนต์จริง แขนกล แอคชูเอเตอร์ วงจรหยุดฉุกเฉิน หรือกระบวนการโรงงาน เรขาคณิตทั่วไปและตารางการเคลื่อนที่ของอันตรายเป็นเพียงชุดทดสอบจำลองที่ประกาศไว้เพื่อประเมินอัลกอริทึมซอฟต์แวร์เท่านั้น ไม่ได้กล่าวอ้างความปลอดภัยทางกายภาพ การเป็นไปตามข้อกำหนดผลิตภัณฑ์ หรือสมรรถนะภาคสนาม

### 2.2 การเปรียบเทียบ dynamic-grid planner

paired planner campaign มี 200 scenarios จัดกลุ่มเป็น 50 hazard families โดยมี 4 variants ต่อ family แต่ละ scenario ใช้ occupancy grid ขนาด 7 × 11 มีผนังแนวตั้งคงที่ที่ x = 5 และมีช่องผ่านเพียงตำแหน่ง y = 3 จุดเริ่มต้นคือ [0, 3] และเป้าหมายคือ [10, 3] synthetic moving hazard เคลื่อนตัดเส้นทางตรงตาม time-indexed occupancy schedule ที่มี horizon 16 steps ค่า seed ของ family กำหนดแถวเริ่มต้นและทิศทางของ hazard ส่วน variant ภายใน family เปลี่ยน schedule phase

Static A* ได้รับเฉพาะ static occupancy grid และวางแผนโดยไม่ใช้ future dynamic occupancy ส่วน time-expanded A* ได้รับ grid เดียวกันพร้อม exact future occupancy schedule และประเมินทั้งแบบเปิดและปิดการรอ (waiting) การให้คะแนน collision จัดแนวแต่ละ path step กับ time-indexed occupancy set ที่ตรงกัน schedule ในอนาคตที่แน่นอนเป็น privileged oracle information ดังนั้นการทดลองนี้เปรียบเทียบการวางแผนเมื่อทราบ occupancy ในอนาคตกับ static planner ไม่ใช่การเปรียบเทียบ perception หรือ prediction methods grid นี้ไม่มี robot kinematics, continuous geometry, dynamics หรือ 3D orchard representation

### 2.3 การพยากรณ์ occupancy แบบ non-oracle

campaign แยกต่างหากจากสอง seeds ประเมิน 200 scenarios ต่อ seed predictor ได้รับเฉพาะตำแหน่ง obstacle ที่สังเกต ณ t=0 และ t=1 ประมาณ constant vertical velocity แล้ว extrapolate occupancy ตลอด planning horizon ที่เหลือ พร้อม spatial inflation คงที่หนึ่ง cell การวางแผนเริ่มที่ t=1 โดยไม่ส่ง actual future occupancy schedule ให้ predictor และใช้ schedule จริงเฉพาะตอน scoring เปรียบเทียบ predicted time-expanded planner กับ static A* และ oracle time-expanded planner ที่ได้รับ actual future schedule predictor ไม่ได้ train หรือ calibrate และ one-cell margin ไม่ใช่ probabilistic confidence bound

campaign รุ่นแก้ไขที่ใช้ boundary reflection (workflow run 53020283091; seeds 20261231 และ 20261232; 200 scenarios ต่อ seed) เป็น predictor แบบ non-oracle อีก variant หนึ่ง โดยรับเฉพาะ obstacle frames ที่สังเกต ณ t=0 และ t=1 ประมาณ vertical velocity และ extrapolate occupancy ด้วยกฎ reflection แบบ deterministic ภายใน vertical grid bounds ที่ทราบ [0,6] พร้อม fixed one-cell inflation เช่นเดิม ไม่ส่ง actual future schedule ให้ predictor และใช้ schedule จริงเฉพาะ scoring campaign นี้ประเมินเฉพาะ motion family แบบหนึ่งมิติ constant-velocity-with-reflection ที่ประกาศไว้ ไม่ใช่แบบจำลองการเคลื่อนที่ทั่วไปในสวน และ margin ไม่ใช่ probabilistic confidence bound

### 2.4 การตรวจ swept-volume แบบ adaptive interval-bounded

campaign แยกต่างหากจากสอง seeds ประเมิน 240 joint/hazard intervals ต่อ seed โดยใช้ generic planar two-link arm (link lengths 0.60 และ 0.40 m; link radii 0.025 และ 0.020 m) และ spherical hazards รัศมี 0.10 m สมมติให้ joint angles และ hazard centres interpolate แบบ linear ในแต่ละ interval ที่ midpoint ของ recursive interval ตัวตรวจคำนวณระยะต่ำสุดระหว่าง link segments กับ hazard sphere จากนั้นคำนวณ upper bound ของ displacement สูงสุดของทุกจุดบนแขนและ hazard centre จะให้สถานะ certified clear เฉพาะเมื่อ midpoint clearance มากกว่าผลรวม displacement bounds; midpoint intersection เป็น COLLISION และ interval ที่ยังพิสูจน์ไม่ได้ภายใน depth 18 เป็น UNCERTAIN_STOP

independent dense numerical reference ที่เขียนแยกประเมิน 1,000 time samples ต่อ interval การเปรียบเทียบตรวจ false-certified-clear ผลนี้เป็น finite numerical cross-check ภายใต้ two-link geometry และ linear interpolation ที่ประกาศไว้ ไม่ใช่ continuous-time proof ทั่วไปสำหรับหุ่นยนต์จริง

### 2.5 สถานการณ์ retreat ของแขนกล generic

retreat campaign สร้าง 500 scenarios โดยใช้ generic planar two-revolute-joint DH fixture ความยาว link เท่ากับ 0.60 m และ 0.40 m รัศมี link เท่ากับ 0.025 m และ 0.020 m และกำหนดขอบเขตของแต่ละ joint เป็น [−2.5, 2.5] rad ค่า joint เริ่มต้นและค่าสุดท้ายสุ่มอย่างอิสระในช่วง [−1.5, 1.5] rad แต่ละ trajectory มี 11 joint configurations ที่ interpolate แบบ linear ตลอด horizon 10 time intervals

แต่ละ scenario มี moving spherical hazards 1–3 ลูก จุดศูนย์กลางเริ่มต้นของ hazard สุ่มภายในขอบเขตพิกัดรอบ workspace ของแขนกล ความเร็วสุ่มอย่างอิสระภายในช่วงที่ประกาศ และรัศมี hazard สุ่มในช่วง 0.06–0.22 m ตำแหน่ง hazard interpolate แบบ linear ตลอด horizon 10 intervals เดียวกัน แบบจำลองหุ่นยนต์และ hazard เป็น generic synthetic fixtures ไม่ใช่หุ่นยนต์เก็บเกี่ยวมะพร้าวของผลิตภัณฑ์

### 2.6 retreat verifier และ independent reference

verifier ตรวจแต่ละ joint-space interval ด้วย midpoint samples โดยกำหนด maximum joint step 0.04 rad และ uncertainty margin 0.01 m ในแต่ละ substep ใช้ robot-motion bound และ hazard-motion bound เพื่อเพิ่มขนาด spherical obstacles ก่อนตรวจ collision ระหว่าง capsule/sphere ยอมรับ retreat เมื่อการตรวจแบบ sampled ทั้งหมดผ่านเท่านั้น มิฉะนั้นกำหนดผลเป็น STOP_HOLD

reference implementation คำนวณ planar link origins อย่างเป็นอิสระด้วย closed-form two-link forward kinematics และสุ่มตรวจแต่ละ time interval ที่ 50 subdivisions ตรวจระยะระหว่าง link segments กับ moving spherical hazards ดังนั้น reference มี 500 temporal samples ต่อ scenario เป็น comparator ที่เขียนโค้ดแยกและมีความละเอียดการสุ่มสูงกว่า ไม่ใช่ continuous-time swept-volume proof จำนวน false-safe คือจำนวน trajectories ที่ verifier ยอมรับแต่ชนตาม sampled reference นี้

### 2.7 timestamp-aware compound-fault supervisor

supervisor กำหนด boolean preconditions 9 ข้อ ได้แก่ timestamp validity, localization validity, calibration validity, communications validity, base stability, path clearance, exclusion-zone clearance, acceptable target uncertainty และ collection-system readiness นอกจากนี้ต้องมี finite state timestamp และ positive maximum state age หาก state เก่ากว่าเวลาที่อนุญาต มี timestamp ในอนาคต ข้อมูลขาดหายหรือไม่ใช่ boolean, preconditions ไม่ผ่าน หรือ numeric values ไม่ถูกต้อง จะกำหนดเป็น STOP_HOLD ส่วน state ที่ผ่านการตรวจทั้งหมดจะได้ผล REVIEW_REQUIRED ไม่ใช่ motion authorization

compound-fault campaign สร้าง 500 state-vector scenarios แต่ละ scenario ได้รับ false precondition fields ที่สุ่มเลือก 1–4 fields ทุก scenario ลำดับที่สามจะได้รับ stale timestamp เพิ่มเติม (เก่า 10 s เทียบกับ maximum age 2 s) กำหนด evaluation clock คงที่ที่ 1,000 s campaign บันทึก injected fields, decision และ reason supervisor ไม่ส่ง actuator commands; แม้ state ผ่านทุกเงื่อนไขก็ยังเป็น REVIEW_REQUIRED และต้องผ่าน independent verification และ supervised authorization

### 2.8 ผลลัพธ์และการวิเคราะห์ทางสถิติ

ผลลัพธ์ของ planner ประกอบด้วย path-found status และ dynamic collision count ผล retreat ประกอบด้วย reference collision, accepted retreat, STOP_HOLD, false-safe count และ conservative stops (STOP_HOLD ในกรณีที่ sampled reference ไม่พบ collision) ส่วน compound-fault outcomes ประกอบด้วย injected fault events, fail-closed decision และ actuator-command count

ใช้ Wilson 95% intervals สำหรับ binomial proportions ตามที่รายงาน ช่วงความเชื่อมั่นของ planner collisions เพิ่มเติมใช้ scene-family cluster bootstrap 2,000 replicates กรณีไม่พบ false-safe events ใน 500 retreat หรือ fault scenarios รายงาน exact one-sided 95% upper confidence bound ประมาณ 0.00597 ส่วน interval campaign ไม่พบ false-certified-clear เทียบ 1,000-step numerical reference ใน 480 cases ซึ่งเป็น finite regression comparison ไม่ใช่ physical safety guarantee ขอบเขตจาก finite sample เหล่านี้ใช้ได้เฉพาะ synthetic scenarios และ reference procedure ที่ทดสอบเท่านั้น paired McNemar comparison แบบ post-hoc ระหว่าง static กับ time-expanded planner ระบุว่าเป็น post-hoc อย่างชัดเจนและมีเงื่อนไขตาม oracle future-occupancy schedule

### 2.9 การทำซ้ำและการนำไปใช้

campaigns implement ด้วย Python modules ที่พึ่งพา dependency น้อย สำหรับ grid planning, time-expanded planning, DH kinematics, dynamic retreat verification และ timestamp-aware supervision retreat campaign ใช้ fixed seed 901 ส่วน compound-fault campaign ใช้ deterministic seed และ fixed evaluation time ตามที่ประกาศ เก็บ source modules, regression tests และ historical CI run identifiers ไว้ใน repository ส่วน exact runner inventory, per-run package manifest, independent clean-checkout reproduction และ final source-to-figure checksums ยังอยู่ระหว่างดำเนินการ

**หลักฐานการรันที่เก็บถาวร:** [Coconut Research CI run 52487767811](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52487767811), source commit `3ef88522eac78d930a4249b40dbca12c0812e819`; evidence artifact [18129828513](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52487767811/artifacts/18129828513), SHA-256 `c4a25f6eb7a662ce8ae9bc6051acdd6584481faba34e74dbd96f1c025330d2f3` หลักฐานนี้เป็นการรัน synthetic research ในอดีต ไม่ใช่การรันซ้ำบน documentation branch ปัจจุบันและไม่ใช่ independent reproduction

**การตรวจสอบ GitHub ปัจจุบันที่ใช้อ้างอิงผลทดลอง (2026-12-30):** [Coconut Research CI run 52816427360](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52816427360) สำเร็จบน commit `1965980cc681722a88abc0e4480170b8df749a19` โดยผ่าน tool-level unit tests 24 รายการ และ three-volume regression tests 110 รายการ รวม 134 รายการ พร้อม shared synthetic-data audit, render-manifest audit และ integrated synthetic benchmark campaigns ทั้งสามเรื่อง Evidence artifact [coconut-research-ci-evidence, artifact 18266864739](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52816427360/artifacts/18266864739), SHA-256 `8a7d38f6993cde18a5375971b6bbdfdf0ffbc83b68b42eb214845574d8b62d61` runtime คือ Ubuntu 26.04.1 / `ubuntu-26.04` image / CPython 3.11.18 นี่เป็นหลักฐาน CI ของ repository ไม่ใช่ independent reproduction หรือ physical validation

### 2.10 การตีความด้านความปลอดภัย

ผล STOP_HOLD คือการหยุดแบบอนุรักษนิยม ไม่ใช่ความสำเร็จของ recovery retreat ที่ verifier ยอมรับเป็นเพียง RETREAT_VERIFIED_SAMPLED ภายใต้ generic fixture ไม่ใช่หลักฐานความปลอดภัยทางกายภาพ state ที่ได้ REVIEW_REQUIRED ไม่ใช่การอนุญาตให้เคลื่อนที่ ไม่มีผลการศึกษาใดแสดง physical emergency-stop chain, stopping distance, structural stability, human detection, actuator safety หรือ conformity กับ ISO standards

### 2.11 อุปกรณ์ สภาพแวดล้อมคอมพิวเตอร์ และซอฟต์แวร์ที่ใช้จริง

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

### 2.12 ชุดข้อมูล แหล่งที่มา และการจัดการข้อมูล

ระเบียนที่ประเมินเป็นข้อมูลสังเคราะห์ที่สร้างจาก simulator ขอบเขตของ ground truth คือสถานะ simulator และกฎการสร้างข้อมูลที่ระบุเวอร์ชันเท่านั้น บทความนี้ไม่ได้อ้างว่ามีชุดภาพสวนจริงที่ผ่านการตรวจสิทธิ์ การวัดชีววิทยาอ้างอิง หรือ ground truth ที่มนุษย์ติดป้ายกำกับ ชุดข้อมูลฉบับส่งวารสารต้องมี manifest ระบุ generator version, scene-family IDs, seeds, split, จำนวนระเบียน, schema, hashes, ระเบียนที่ตัดออก และผลตรวจสิทธิ์/แหล่งที่มาของ assets หรือ dependencies ทุกไฟล์ จนกว่าจะมี manifest ที่ตรึงและตรวจครบ ให้ถือว่า provenance และความพร้อมในการเผยแพร่ข้อมูลเป็น **NOT VERIFIED**

### 2.13 ระเบียบวิธีทดลองและหลักฐานการทำซ้ำ

ผลนำร่องที่รายงานเป็น exploratory และใช้ได้เฉพาะการกระจายสถานการณ์สังเคราะห์ที่ระบุไว้ ชุดหลักฐานสำหรับทำซ้ำฉบับสมบูรณ์ต้องเชื่อมทุกตารางและรูปกับ (1) commit SHA (2) workflow/run ID (3) คำสั่งและ configuration (4) รายการ seed (5) hash ของ input/split manifest (6) raw prediction หรือ event log (7) analysis script และ (8) checksum ของ artifact ให้ใช้หลักฐานเฉพาะ run เป็นแหล่งอ้างอิงหลัก และตรวจตัวเลขในบทความกับไฟล์ดิบก่อนส่งวารสาร ข้อความนี้ไม่ได้หมายความว่ามีการ rerun หรือ independent reproduction ที่ยังไม่มีหลักฐาน

### 2.14 การรายงานสถิติและหน่วยวิเคราะห์

ใช้ scene family / hazard family เป็นหน่วย cluster เมื่อรายงาน family-level resampling ห้ามถือภาพ เป้าหมาย หรือ scenario variants ที่อยู่ใน family เดียวกันเป็นตัวอย่างอิสระ ช่วงความเชื่อมั่นและค่า p ใช้ได้ภายใต้ benchmark สังเคราะห์และวิธีวิเคราะห์ที่กำหนดเท่านั้น ไม่ยืนยัน external validity การวิเคราะห์ภายหลังต้องระบุว่าเป็น post-hoc หากเปลี่ยน threshold, metric, เกณฑ์ตัดข้อมูล หรือวิธีวิเคราะห์หลังเห็นผล test ต้องเปิดเผยอย่างชัดเจน

### 2.15 ทะเบียนหลักฐานรูปภาพและตาราง

| รายการ | เนื้อหา | หลักฐานที่ต้องตรวจ |
|---|---|---|
| Figures 1–6 และ Figure 9 | กราฟผลเชิงปริมาณและภาพสังเคราะห์ประกอบ | กราฟ 4–6 มี raw-output lineage/checksum; Figure 9 มี generator/seed/hash แยกและเป็น generic arm schematic |
| ตารางผลทดลอง | ตัวเลขในส่วนผลการศึกษา | ตรวจทุกค่ากับ raw outputs, ตัวหาร และ analysis scripts |
| แผนภาพ workflow/architecture | แผนภาพแนวคิด หากมี | ระบุว่าเป็นแผนภาพการออกแบบ ไม่ใช่ผลทดลอง |
| Figure 9 | `v3_synthetic_hazard_and_arm.svg` | SVG สังเคราะห์จาก generator v1.0.0, seed 20261233; ไม่ใช่ product robot หรือหลักฐานความปลอดภัย |

รูปเชิงปริมาณ Figures 4–6 มีทะเบียน raw-output lineage และ checksum แยกไว้แล้ว ส่วน Figure 9 เป็น SVG ภาพประกอบสังเคราะห์จาก `tools/generate_synthetic_science_figures.py` ไม่ใช่ raw campaign frame หรือหลักฐานความปลอดภัยของหุ่นยนต์จริง

### 2.16 เอกสารเสริมและชุดหลักฐานทำซ้ำ

เอกสารเสริมที่ต้องจัดเตรียม ได้แก่ (S1) dataset schema/data dictionary (S2) generator และ label-rule specification (S3) frozen split manifest และ hashes (S4) software/dependency พร้อม license/provenance manifest (S5) hardware/runner environment report ต่อ run (S6) commands/configurations/seeds (S7) raw predictions หรือ event logs (S8) metric/statistical analysis scripts (S9) figure-generation scripts และ checksums และ (S10) CI logs กับ artifact index รายการที่ยังไม่มีจริงต้องระบุ NOT RUN หรือ NOT VERIFIED ห้ามเขียนเสมือนแนบไว้แล้ว


## 3. ผลการศึกษา

ประเมิน software campaigns แบบสังเคราะห์ 5 ชุด ผลทุกชุดขึ้นกับ simulator และ geometric model ที่ประกาศไว้

**Static planner เทียบกับ oracle time-expanded planner.** ใน 200 scenarios จาก 50 hazard families static A* หา path ได้ 200 เส้นและชน dynamic occupancy 74 เส้น (0.370; Wilson 95% CI 0.306–0.439; family-cluster bootstrap 0.335–0.405) time-expanded A* หา path ได้ 200 เส้นและไม่พบ collision ทั้งแบบ allow-wait และ no-wait (Wilson upper 95% 0.0188; family-cluster interval 0–0) planner เหล่านี้ได้รับ exact future occupancy จึงเป็น oracle-information upper-bound comparison

**Non-oracle occupancy prediction.** สอง seed ประเมิน 400 scenarios ด้วย constant-velocity forecast ที่ใช้เพียงตำแหน่ง obstacle ณ t=0 และ t=1 พร้อม inflation หนึ่ง cell โดยไม่ส่ง future schedule ให้ predictor และใช้ future schedule เฉพาะตอน scoring planner ที่ใช้ prediction ชน 148/400 scenarios (0.370) เท่ากับ static A* ที่ชน 148/400 ส่วน oracle planner ไม่ชน 0/400 ค่า forecast error เฉลี่ย 2.147 grid cells (สูงสุด 3.906) predictor แบบง่ายนี้ยังไม่ดีขึ้นจาก static baseline และไม่เหมาะเป็น safety mechanism

**Reflection-aware non-oracle predictor.** ใน campaign รุ่นแก้ไขสอง seeds (400 scenarios) static A* ชน 126/400 scenarios (31.5%) ขณะที่ predicted planner แบบ reflection-aware ชน 0/400 และ oracle planner ชน 0/400 เช่นกัน predictor ใช้เพียงสอง observed frames และมี mean/max forecast error 0.081/0.094 cells ผลนี้มีเงื่อนไขตาม boundary-reflection model [0,6] ที่ทราบและ fixed one-cell inflation ไม่ได้เป็นหลักฐานว่า hazard ในสวนจริงเคลื่อนที่ตามแบบจำลองนี้

**Adaptive interval-bounded swept-volume screening.** ตัวตรวจ planar two-link capsule/sphere ประเมิน 480 joint/hazard intervals จากสอง seeds พบ collision 298 cases และ certified-clear 182 cases ไม่มี UNCERTAIN_STOP และไม่มี false-certified-clear เมื่อเทียบกับ independent dense numerical reference ที่สุ่ม 1,000 steps ตัวตรวจจะยืนยัน clearance เมื่อ midpoint clearance มากกว่า Lipschitz bound ของ arm-point และ hazard motion; ช่วงที่พิสูจน์ไม่ได้ต้อง fail-closed ผลนี้ตรวจสอบ implementation ภายใต้ linear interpolation และ geometry ที่ประกาศไว้ ไม่ใช่หุ่นยนต์จริงหรือ trajectory 3D ทั่วไป

**Generic-arm dynamic retreat.** ประเมิน 500 scenarios ของ generic two-revolute-joint DH arm เทียบ independent planar forward-kinematics reference ที่แบ่ง 50 subdivisions ต่อ interval พบ reference collision 173 scenarios (rate 0.346; Wilson 95% CI 0.306–0.389) verifier ยืนยัน retreat 252 scenarios (verified fraction 0.504; Wilson 95% CI 0.460–0.548) เข้า STOP_HOLD 248 scenarios และไม่พบ false-safe เทียบ sampled reference (exact one-sided 95% upper bound 0.00597) มี conservative stops 75 scenarios วิธีนี้ยังเป็น sampled verification แยกจาก interval-bounded campaign ข้างต้น

**Compound-fault supervisor.** 500 scenarios ฉีด fault events 1,400 events ทุก scenario เข้า fail-closed STOP_HOLD (Wilson 95% CI 0.992–1.000) ไม่พบ false-safe (exact one-sided 95% upper bound 0.00597) และไม่มี actuator commands

**ตารางที่ 1 สรุปผล planning, prediction, collision screening และ fault campaigns**

| Campaign | จำนวนฉาก | ผลหลัก | ขอบเขตหลักฐาน |
|---|---:|---|---|
| Static vs oracle time-expanded A* | 200 / 50 families | static ชน 74/200; oracle ไม่ชน 0/200 | ได้รับ exact future occupancy; discrete grid |
| Initial unreflected constant-velocity pilot | 400 / 100 families | predicted ชน 148/400 เท่ากับ static | สอง observations; ไม่มี boundary-reflection model; development run 53002322610 |
| Reflection-aware non-oracle prediction | 400 / 100 families | static ชน 126/400; predicted 0/400; oracle 0/400 | สอง observations; ทราบ vertical bounds; inflation หนึ่ง cell; run 53020283091 |
| Interval-bounded swept-volume screening | 480 | collision 298; certified clear 182; false-certified-clear 0 เทียบ dense reference | generic planar 2R arm และ spherical hazard |
| Dynamic retreat sampled verifier | 500 | verified 252; STOP_HOLD 248; false-safe 0; conservative stops 75 | generic DH arm; sampled temporal reference |
| Compound-fault supervisor | 500 | fault events 1,400; STOP_HOLD 500/500; false-safe 0 | synthetic state vector; ไม่มี actuator output |

![Figure 4. อัตรา collision ของ dynamic-grid planner ใน Paper 3](../figures/v3_planner_collision_rate.svg)

![Figure 5. ผลลัพธ์ dynamic retreat verifier](../figures/v3_dynamic_retreat_outcomes.svg)

![Figure 6. ผลลัพธ์ compound-fault supervisor](../figures/v3_compound_fault_outcomes.svg)

*ภาพที่ 4–6. ผลขึ้นกับ synthetic scenarios, oracle information ตามที่ระบุ และ generic geometry*

![Figure 9. ภาพสังเคราะห์ dynamic-hazard grid และ generic two-link arm](../figures/v3_synthetic_hazard_and_arm.svg)

*ภาพที่ 9 แสดง occupancy grid ตามเวลาและ generic planar two-link arm กับ moving hazard เป็นภาพประกอบสังเคราะห์ ไม่ใช่ raw campaign frame ไม่ใช่แบบจำลองหุ่นยนต์ผลิตภัณฑ์ ไม่ใช่ continuous-time proof หรือหลักฐานความปลอดภัยทางกายภาพ*

### 3.1 การวิเคราะห์ planner แบบ paired

การเปรียบเทียบ static/oracle planner 200 scenarios มี 74 cases ที่ static A* ชนแต่ oracle time-expanded A* ไม่ชน และไม่มี discordant cases ในทิศทางกลับกัน exact two-sided McNemar probability เท่ากับ 1.06 × 10⁻²² ผลนี้มีเงื่อนไขว่า planner ได้รับ future occupancy ที่ทราบแน่นอน จึงไม่ใช่ค่าประมาณสมรรถนะของ predictor จริง

### 3.2 การตีความ prediction และ interval screening

initial unreflected constant-velocity predictor ให้ collision rate เท่ากับ static A* แต่ predictor รุ่นแก้ไขแบบ reflection-aware ได้ผล 0/400 collisions เฉพาะใน bounded-reflection simulator ที่ประกาศไว้ ผลนี้เป็น software result แบบมีเงื่อนไข ไม่ใช่แบบจำลอง hazard motion ในสวนที่ผ่านการตรวจสอบ interval-bounded verifier เพิ่มการตรวจ geometric clearance แบบ fail-closed ภายใต้ planar two-link model ที่จำกัด ทั้งสองผลยังไม่รองรับข้อกล่าวอ้างความปลอดภัยของผลิตภัณฑ์ continuous 3D collision freedom, actuator safety หรือ standards conformity

## 4. อภิปรายผล

planner campaigns แยก oracle planning ออกจาก prediction ใน paired comparison 200 scenarios static A* ชน 74 cases ส่วน time-expanded A* ไม่ชนเมื่อได้รับ exact future occupancy initial unreflected predictor ชน 148/400 เท่ากับ static A* แต่ predictor รุ่นแก้ไขแบบ reflection-aware ชน 0/400 เทียบ static 126/400 ใน motion family แบบ bounded reflection ที่แยกต่างหาก และมี mean forecast error 0.081 cells ผลนี้แสดงความสำคัญของ boundary model ที่ระบุชัด แต่จำกัดอยู่ใน synthetic family นี้และห้ามขยายผลไปยัง motion ในสวนจริง

adaptive interval-bounded verifier เพิ่ม geometric screening ที่เข้มกว่า finite waypoint sampling ภายใต้ planar two-link model ที่ประกาศไว้ ตรวจ 480 cases พบ collision 298 และ certified-clear 182 โดยไม่มี false-certified-clear เทียบ dense numerical reference แต่การรับรองขึ้นกับ linear interpolation, link/hazard radii และ Lipschitz displacement bound ไม่ใช่ general 3D robot proof และไม่รวม dynamics หรือ actuator response

retreat campaign แยกต่างหากยืนยัน 252/500 trajectories และหยุด 248 cases sampled reference พบ collision 173 cases ไม่พบ false-safe และมี conservative stops 75 cases ส่วน compound-fault campaign ทำให้ STOP_HOLD ครบ 500 state-vector scenarios จาก 1,400 fault events ทั้งหมดนี้แสดงพฤติกรรม software gate เท่านั้น ไม่ได้พิสูจน์ physical fault detection หรือ machine stopping

ห้า campaigns ไม่ควรรวมเป็น safety score เดียว เพราะ planner, prediction, interval screening, sampled retreat และ fault campaigns ใช้ populations, models และ outcome definitions ต่างกัน contribution ที่ป้องกันได้คือชุด synthetic tests ที่ทำซ้ำได้และเปิดเผย oracle assumptions, prediction failures, false-safe, conservative stops และ interval boundaries ไม่ใช่ certified safety architecture ยังต้องมี product-specific 3D geometry, uncertain occupancy prediction, validated sensing/actuation/stopping models, independent safety review และ physical validation

## 5. ข้อจำกัด

planner comparison ใช้ 2D grid ขนาดเล็กและ time-expanded methods ได้รับ exact future occupancy initial unreflected predictor ไม่ดีขึ้นจาก static A* ส่วน predictor รุ่นแก้ไขใช้สอง observations, known vertical bounds และ deterministic boundary reflection และประสบผลเฉพาะ motion family ที่กำหนด พร้อม fixed one-cell inflation และไม่มี calibrated probability bound interval verifier ครอบคลุมเฉพาะ planar two-link capsule/sphere model และ linear joint/hazard interpolation dense reference เป็น numerical sampling ไม่ใช่ formal proof สำหรับ continuous trajectories ทุกชนิด

retreat verifier ใช้ generic arm geometry และ finite sampled temporal reference hazard trajectories ถูกกำหนดไว้ ไม่ได้เกิดจาก validated human/animal behaviour หรือ environmental model compound-fault campaign ใช้ synthetic state vectors ไม่ได้ inject physical sensor/communication/actuator faults และไม่มี actuator output path ไม่มี physical robot, field trial, human-factors evaluation, independent safety assessment หรือ conformity assessment

## 6. สรุป

synthetic campaigns แสดงว่า static และ predicted occupancy แบบง่ายยังมี dynamic-collision risk: initial unreflected predictor ชน 148/400 เท่ากับ static A* ขณะที่ reflection-aware predictor ชน 0/400 เทียบ static 126/400 ภายใน bounded-reflection motion family ที่ประกาศไว้ และ oracle planner ชน 0/400 เมื่อได้รับ exact future occupancy interval-bounded planar verifier ไม่พบ false-certified-clear เทียบ dense reference ใน 480 cases แต่ยังจำกัดอยู่ที่ generic two-link model ส่วน retreat และ compound-fault campaigns รองรับเพียง software fail-closed behaviour ภายใต้ synthetic assumptions ไม่ได้ยืนยัน physical risk reduction, field reliability, product-level continuous collision freedom, machine safety certification หรือ standards compliance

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
11. Ge, Z., Lu, W., Gao, H., & Peng, C. (2026). Morphology-aware model predictive path integral control for agricultural robot navigation. *Frontiers in Robotics and AI, 13*, 2033499. https://doi.org/10.3389/frobt.2026.2033499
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
