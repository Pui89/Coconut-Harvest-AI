# Volume 3 — ร่างบทความวิจัยฉบับเต็ม (ภาษาไทย)

**ชื่อเรื่อง:** การตรวจสอบอันตรายแบบ fail-closed และการวางแผนกู้คืนสำหรับหุ่นยนต์เก็บเกี่ยวมะพร้าวในสภาพแวดล้อมสวนจำลอง  
**สถานะเอกสาร:** ร่างบทความ Draft C — ปรับให้ตรงกับผล synthetic planner, retreat และ compound-fault campaigns ล่าสุด ยังมีข้อจำกัดเรื่อง oracle occupancy, generic geometry และ sampled verification **ยังไม่อนุมัติให้ส่งวารสาร**

## บทคัดย่อ

### ที่มาและความสำคัญ
เครื่องจักรเกษตรอัตโนมัติทำงานใกล้คน สัตว์ โครงสร้างเหนือศีรษะ พื้นที่ลาดเอียง และอันตรายจากสภาพแวดล้อม ระบบวางแผนที่สร้างเส้นทางสั้นไม่ได้หมายความว่าปลอดภัย โดยเฉพาะเมื่อข้อมูลเซนเซอร์ขาดหาย ล้าสมัย ขัดแย้ง หรือไม่ถูกต้อง

### วัตถุประสงค์
ศึกษาสถาปัตยกรรม fail-closed สำหรับการวางแผนและ recovery supervisor ในสถานการณ์สวนจำลองที่กำหนดแน่นอน โดยฉีด fault อย่างชัดเจน กำหนด safe-stop states และตรวจสอบการตัดสินใจ recovery ได้

### วิธีการ
สถาปัตยกรรมจำลองแยกเป้าหมายงานออกจากข้อจำกัดด้านความปลอดภัย state machine ตรวจสอบ safety inputs ก่อนวางแผน ปฏิเสธสถานะที่ไม่ถูกต้องหรือล้าสมัย ตรวจ exclusion zones และ obstacle clearance และอนุญาตให้ถอยเฉพาะเมื่อมีการตรวจสอบเส้นทางถอยอย่างเป็นอิสระ การฉีด fault ครอบคลุม sensor dropout, stale timestamps, localization jumps, เส้นทางถูกปิดกั้น, communication loss และ actuator faults ในแบบจำลอง ประเมิน planner และ supervisor ด้วย raw transition logs และตัวชี้วัดความปลอดภัยที่กำหนดไว้ล่วงหน้า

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

## 2. วัสดุและวิธีการ

### 2.1 ขอบเขตและข้อจำกัดด้านความปลอดภัย

งานนี้จำกัดเฉพาะ simulation ไม่มี hardware actuator command path และไม่สามารถยืนยันการลดความเสี่ยงทางกายภาพ การรับรอง functional safety หรือความปลอดภัยในการเก็บเกี่ยวจริง ใช้มาตรฐานเป็นแนวทางออกแบบ ไม่ใช่เกณฑ์รับรองซอฟต์แวร์นี้

### 2.2 อนุกรมวิธานอันตราย

ตัวสร้างสถานการณ์ควรครอบคลุมคนหรือสัตว์เข้าสู่ exclusion zone; สายไฟฟ้าและสิ่งกีดขวางเหนือศีรษะ; ฐานอยู่บนพื้นลาด ไม่มั่นคง หรือแรงยึดเกาะต่ำ; ลมหรือสภาพแวดล้อมเกินขีดจำกัด; ลำต้น กิ่ง ใบ ภูมิประเทศ และอุปกรณ์; target pose ที่ไม่แน่นอนหรือล้าสมัย; camera/depth/calibration ที่ไม่ถูกต้อง ล้าสมัย ขัดแย้ง หรือขาดหาย; localization discontinuity หรือ frame mismatch; communication loss และ command timeout; เส้นทางหลักหรือเส้นทางถอยถูกปิดกั้น; joint/actuator fault ในแบบจำลอง; กลไกเก็บผลไม่พร้อมหรือรองรับน้ำหนักไม่ได้; และ emergency-stop activation

severity และ likelihood เป็นพารามิเตอร์ของสถานการณ์ ไม่ใช่ค่าประเมินความเสี่ยงภาคสนาม หากมี risk score ต้องระบุว่าเป็นเพียงค่าจัดลำดับภายใน simulator

### 2.3 State machine และ fail-closed policy

ลำดับการทำงานปกติใน simulation:

`IDLE → ASSESS → PLAN → VERIFY → SUPERVISED_REVIEW → SIMULATED_EXECUTION → COMPLETE`

ลำดับเมื่อเกิด fault:

`FAULT_DETECTED → STOP_HOLD → STABILIZE → SAFE_RETREAT_IF_VERIFIED → REPLAN → SUPERVISED_RESET`

safety input ที่ขาดหาย ไม่ถูกต้อง ล้าสมัย ขัดแย้ง ไม่ finite หรืออยู่นอกช่วงที่กำหนด ต้องทำให้เข้าสู่ `STOP_HOLD` อนุญาตให้ถอยเฉพาะเมื่อ independent safety check ยืนยันว่าเส้นทางถอยปลอดภัยและเป็นไปได้ หากยืนยันไม่ได้ให้หยุดค้าง ไม่มี transition ใดส่งคำสั่ง actuator จริง

### 2.4 Planner และ safety supervisor

การทดลองต้องเปรียบเทียบ nominal planner กับ safety-supervised planner โดยประเมิน safety constraints แยกจาก task-cost optimization อย่างน้อยต้องมี exclusion zones, collision geometry, minimum clearance, base stability envelope, operating-zone boundaries และ sensor validity planner ห้าม override สถานะ STOP เพื่อเพิ่ม task completion

### 2.5 การฉีด fault

ฉีด fault ณ state ที่ควบคุมได้ พร้อมบันทึก deterministic seed และ injection index ครอบคลุม sensor dropout, stale timestamp, contradictory sensors, NaN/Inf, frame mismatch, localization jump, sudden obstacle, blocked retreat, communication loss, actuator fault ในแบบจำลอง และ emergency stop ต้องมี boundary cases และ fault ซ้ำระหว่าง recovery

### 2.6 Recovery policy

ขั้นตอน recovery ได้แก่ (1) ตรวจจับและจำแนก fault (2) เข้าสู่ STOP_HOLD และยับยั้งการดำเนินภารกิจใน simulation (3) ทำให้สถานะจำลองเสถียร (4) ประเมินเส้นทางถอยอย่างเป็นอิสระ (5) ถอยเฉพาะเมื่อผ่านเงื่อนไขทั้งหมด (6) วางแผนใหม่จากสถานะและอันตรายที่อัปเดต และ (7) ต้องมี supervised reset ก่อนกลับมาทำงาน ต้องแยก successful safe stop ออกจาก successful recovery การหยุดค้างเป็นผลลัพธ์ที่ถูกต้องเมื่อพิสูจน์ไม่ได้ว่าการถอยปลอดภัย

### 2.7 ตัวชี้วัด

รายงาน collision rate, exclusion-zone violation rate, minimum clearance, จำนวน constraint violations, false-safe rate, fault-detection rate, safe-stop rate, recovery success rate, recovery time, task-completion rate, unnecessary-stop rate, path length และ computation time false-safe เป็นความล้มเหลววิกฤต ต้องรายงานแยก ไม่ซ่อนไว้ในคะแนนรวม

### 2.8 การทำซ้ำและสถิติ

เก็บ scenario seed, hazard configuration, planner configuration, state transitions, decisions, constraint checks, fault-injection events และ raw metrics ทั้งหมด แบ่ง scenario ตาม family เพื่อป้องกันข้อมูลฉากใกล้เคียงรั่วไหล ใช้ family-level resampling สำหรับ uncertainty intervals และทำ clean-checkout reproduction จาก commit ที่ตรึงไว้

### 2.7 การวางแผนแบบ time-expanded และการตรวจ trajectory

เครื่องมือ time-expanded A* ขยายสถานะการค้นหาให้รวมเวลาและอนุญาต action สำหรับรอ โดยใช้ dynamic-occupancy schedule ที่ป้อนให้ล่วงหน้า schedule นี้เป็นข้อมูลอนาคตที่ทราบอยู่แล้วใน simulator จึงเป็น oracle input ไม่ใช่ perception หรือ prediction model ต้องรายงานผลเป็น baseline ภายใต้ known-future occupancy และห้ามกล่าวอ้างว่าระบบทำนายการเคลื่อนที่ของสิ่งกีดขวางได้

เครื่องมือ sampled joint-trajectory verifier แทรก configuration ระหว่างจุดตาม joint-space interpolation และแทน links เป็น capsule กับ obstacles เป็น sphere โดยเพิ่ม uncertainty margin ตามค่าที่กำหนด ผลการตรวจผ่านหมายถึงไม่พบ collision ใน configuration ที่สุ่มตรวจเท่านั้น ไม่ใช่ continuous collision proof หรือการยืนยัน dynamic feasibility ต้องรายงานจำนวน samples, interpolation convention, geometry approximation และ margin ที่ใช้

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


### การตีความหลักฐานเฉพาะหัวข้อ — C03

หลักฐานประกอบด้วยการวางแผนบน discrete grid สังเคราะห์ ชุดทดสอบ retreat ด้วย DH arm สองข้อต่อทั่วไป และการฉีด fault ใน state vector โดย time-expanded planner ได้รับ oracle future occupancy ตัวตรวจ retreat ใช้ temporal sampling ไม่ใช่ proof แบบ continuous-time และแขนกลที่ทดสอบไม่ใช่หุ่นยนต์เก็บเกี่ยวมะพร้าวของผลิตภัณฑ์ การไม่พบ false-safe เป็นผลจากตัวอย่างจำนวนจำกัดภายใต้ abstraction เหล่านี้ ไม่ใช่ความเสี่ยงทางกายภาพเป็นศูนย์ การรับรอง หรือหลักฐานพิสูจน์ความปลอดภัย STOP_HOLD และการปฏิเสธแบบ conservative เป็นผลลัพธ์ที่ถูกต้องเมื่อยืนยันความปลอดภัยไม่ได้ ห้ามรายงานเป็น successful recovery


## การขยายกรอบวิทยาศาสตร์และระเบียบวิธี — C03

### 1.5 ขอบเขตระบบและข้อกล่าวอ้างด้านความปลอดภัย

งานนี้ประเมินการตัดสินใจของซอฟต์แวร์ในสภาพแวดล้อมสังเคราะห์ที่กำหนดไว้ ไม่ได้ประเมินเครื่องจักรเกษตรทั้งระบบ ฟังก์ชันความปลอดภัยที่ได้รับการรับรอง หรือวงจร emergency stop ทางกายภาพ ขอบเขตระบบประกอบด้วย scenario generator, planner, state-estimator abstraction, safety supervisor, fault injector และ event recorder ส่วนการเบรกเชิงกล ความแข็งแรงโครงสร้าง human factors ขั้นตอนผู้ปฏิบัติงาน sensor diagnostics จริง และพลวัตสิ่งแวดล้อมยังอยู่นอกขอบเขตที่พิสูจน์แล้ว เว้นแต่จะเพิ่มและตรวจสอบโดยอิสระ

ค่าประมาณหลักคือความถี่ของการตัดสินใจที่ไม่ปลอดภัยหรือไม่พร้อมใช้งานใน held-out synthetic hazard/fault families ค่ารองคือสัดส่วน fault ที่นำไปสู่ safe state ที่จำแนกได้ถูกต้อง หรือ recovery outcome ที่ประกาศไว้ ค่าทั้งหมดมีเงื่อนไขตาม hazard taxonomy และ abstraction ใน simulator ไม่ใช่ค่าความน่าจะเป็นอุบัติเหตุในโลกจริง

### 1.6 อนุกรมวิธานอันตรายและสถานะการทำงาน

hazard record แต่ละรายการควรระบุ initiating condition, observable evidence, เหตุผลด้าน severity, exposure context, subsystem ที่ได้รับผล, detection deadline, safe response และ recovery preconditions กลุ่มอันตรายควรครอบคลุมคนหรือสัตว์เข้าสู่ exclusion zone, สิ่งกีดขวางเหนือศีรษะหรือพื้น, ฐานไม่มั่นคง, สภาพแวดล้อมเกินขีดจำกัด, target pose ล้าสมัยหรือขัดแย้ง, sensor dropout, coordinate-frame mismatch, communication timeout, เส้นทางหลักถูกปิดกั้น, เส้นทางถอยถูกปิดกั้น, actuator/joint fault และเครื่องมือเก็บเกี่ยวไม่พร้อม ทั้งหมดเป็นหมวดสถานการณ์ ไม่ใช่การอ้างว่าจำลองครบทุกกรณีแล้ว

state machine ต้องแยกอย่างน้อย NORMAL, DEGRADED, STOP_HOLD, RECOVERY_PENDING, RECOVERY_EXECUTING และ RECOVERY_FAILED การเปลี่ยนสถานะต้องมี guards, input freshness checks, command acknowledgement และ timeout handling ที่ชัดเจน การกลับ NORMAL ต้องมีหลักฐานว่า fault เริ่มต้นหายไปและเงื่อนไขความปลอดภัยที่เกี่ยวข้องกลับมาครบ การส่ง reset command เพียงอย่างเดียวไม่ใช่หลักฐานว่าฟื้นคืนการทำงานแล้ว

### 2.15 สัญญาระหว่าง planner และ supervisor

Planner เสนอ trajectory แต่ไม่มีอำนาจอนุมัติให้เคลื่อนที่เอง Supervisor ต้องตรวจ trajectory แยกต่างหากกับ safety state และข้อจำกัดที่มีอยู่ record ของ interface ควรประกอบด้วย trajectory ID, timestamp, coordinate frame, predicted-occupancy assumptions, clearance margin, fault state, supervisor decision, reason code และ event-log sequence number ข้อมูลที่ล้าสมัยหรือขัดแย้งต้องทำให้ระบบ fail closed หาก planner ใช้ oracle future occupancy ต้องระบุว่าเป็นการจำลองที่รู้อนาคต ไม่ใช่ perception หรือ prediction

### 2.16 การออกแบบ fault injection

fault campaign ต้องกำหนด injection point, onset rule, duration, severity, observability, combination policy และ safe response ที่คาดหวังก่อนรัน การทดสอบ single fault ใช้ตรวจ transition coverage ส่วน compound fault ใช้ตรวจ interaction และข้อจำกัด common-cause scenario family ต้องถูกแบ่งเป็นชุดทั้ง family เพื่อไม่ให้ fault traces ที่คล้ายกันอยู่ทั้ง development และ evaluation campaign ควรมี negative controls, nominal scenarios และกรณีที่ไม่สามารถ recover ได้โดยตั้งใจ เพื่อประเมิน STOP_HOLD และการปฏิเสธในฐานะผลลัพธ์ที่ถูกต้อง

### 2.17 การตรวจ trajectory และ retreat

trajectory checker แบบสุ่มตัวอย่างอาจพลาดการชนระหว่าง sample ต้นฉบับต้องรายงาน temporal/spatial sampling resolution, geometric approximation, obstacle inflation, uncertainty margin และ blind spots ที่ทราบ การตรวจ retreat ของ generic DH arm แบบ sampled ไม่ใช่ continuous-time proof และไม่ใช่การตรวจแขนกลผลิตภัณฑ์ เกณฑ์ในอนาคตที่เข้มขึ้นควรใช้ conservative swept-volume bounds หรือ continuous collision checking กับ geometry จาก CAD พร้อมการทบทวนสมมติฐานและ implementation โดยอิสระ

### 3.1 ประเภทผลลัพธ์และการใช้ตัวหาร

ต้องรายงานแยก unsafe authorization, false-safe decision, correct STOP_HOLD, unnecessary stop, successful recovery ตามกฎจำลอง, recovery rejection, recovery timeout และ unresolved state การเข้าสู่ STOP_HOLD ไม่ใช่ successful recovery การปฏิเสธแบบ conservative อาจเป็นผลด้านความปลอดภัยที่ถูกต้องเมื่อหลักฐานไม่เพียงพอ ทุกอัตราต้องแสดง numerator, denominator, จำนวน families และ confidence interval การไม่พบ false-safe ใน synthetic campaign ที่มีจำนวนจำกัดไม่ได้พิสูจน์ว่าความเสี่ยงเป็นศูนย์

### 4.1 การตีความหลักฐานปัจจุบัน

หลักฐานปัจจุบันรองรับเฉพาะ discrete-grid planning tests, generic two-link DH retreat fixture ที่ตรวจแบบ temporal sampling และ state-vector fault-injection campaigns เท่านั้น Time-expanded planner ได้รับ oracle future occupancy, retreat reference เป็น sampled check ไม่ใช่ continuous proof และแขนกลไม่ใช่หุ่นยนต์ผลิตภัณฑ์ ดังนั้นผลเป็นการศึกษาความเป็นไปได้ของวิธีซอฟต์แวร์ภายใต้สมมติฐานที่เรียบง่าย ไม่ได้พิสูจน์การลดความเสี่ยงทางกายภาพ การรับรองความปลอดภัย continuous collision avoidance หรือความเชื่อถือได้ในสวนจริง

### 5.1 ภัยคุกคามต่อความเที่ยงตรง

scenario generator อาจละ hazard สำคัญหรือกำหนดความถี่เหตุการณ์ไม่สมจริง oracle future occupancy ให้ข้อมูลล่วงหน้าที่ระบบจริงอาจไม่มี discrete grid และ generic arm geometry ไม่แทน 3D kinematics หรือ contact dynamics การสุ่มตัวอย่างตามเวลาอาจพลาดการชนชั่วขณะ fault injection ไม่จำลอง hardware failure และ common-cause dependencies ได้ทั้งหมด จำนวน synthetic scenarios จำกัดไม่สามารถใช้ประมาณ accident probability จริงได้ และยังไม่มี independent safety engineering review หรือ physical validation

### 6.1 เกณฑ์ก่อนยกระดับข้อกล่าวอ้างด้านความปลอดภัย

ข้อกล่าวอ้างที่เข้มขึ้นต้องมี CAD และ actuator models เฉพาะผลิตภัณฑ์ fault models ของ sensor/communication ที่ผ่านการตรวจสอบ collision checking แบบ conservative การวิเคราะห์ stopping distance และ stability เกณฑ์ยอมรับที่ derive จาก hazard, adversarial held-out scenario families, independent code/safety review และ physical testing ภายใต้การกำกับดูแลที่เหมาะสม การอ้างมาตรฐานเป็นบริบทการออกแบบ ไม่ได้แปลว่าผ่านมาตรฐาน จนกว่าจะครบให้รายงานเป็นหลักฐานซอฟต์แวร์สังเคราะห์เท่านั้นและคงสถานะ journal submission NO-GO


## คำประกาศ

ทุนวิจัย ผลประโยชน์ทับซ้อน จริยธรรม บทบาทผู้เขียน การเปิดเผยการใช้ AI และ data/code availability ต้องกรอกตามข้อเท็จจริงและกฎวารสาร ห้ามแต่งสังกัด ORCID ทุน หรือการอนุมัติ

## ปรับปรุงการทบทวนงานที่เกี่ยวข้อง — 2026-12-29

งานล่าสุดได้ศึกษาการวางแผนที่คำนึงถึงรูปทรงที่เปลี่ยนตามเวลาและ clearance ระหว่าง sample ของหุ่นยนต์เกษตร (Ge et al., 2026) การวินิจฉัยความขัดข้องและ self-recovery ของหุ่นยนต์เก็บผลไม้ (Sun et al., 2026) และการระบุตำแหน่งเป้าหมายร่วมกับ obstacle avoidance ของแขนกลเก็บเกี่ยว (Xu, 2026) นอกจากนี้ยังมีงานวางแผนแขนกลในสวนผลไม้และ risk-aware planning แล้ว (Liu et al., 2024; Ma et al., 2024; Wu et al., 2026) ดังนั้น dynamic hazard screening, motion-bound inflation, fault injection, STOP_HOLD หรือ state machine ทั่วไปไม่ใช่ novelty algorithm ของงานนี้ contribution ที่อาจปกป้องได้คือ benchmark ความขัดข้อง/อันตรายในสวนมะพร้าวที่ตรึงและทำซ้ำได้ เชื่อมเวลา hazard, การตัดสินใจของ planner, การตรวจ retreat แยกต่างหาก และ false-safe accounting ตัวตรวจ DH-arm ที่เพิ่มใหม่เป็นเพียงองค์ประกอบ simulation ทั่วไป ไม่ใช่ continuous collision proof, safety controller ของหุ่นยนต์จริง หรือหลักฐานการรับรองมาตรฐาน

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
