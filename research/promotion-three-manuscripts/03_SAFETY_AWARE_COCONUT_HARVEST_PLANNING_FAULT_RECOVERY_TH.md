# COCONUT-PROMOTION-03 — ร่างผลงานวิจัยภาษาไทยสำหรับชุดปรับตำแหน่ง

**ชื่อเรื่องภาษาอังกฤษ:** Safety-Aware Robotic Coconut Harvest Planning and Fault Recovery in Synthetic Orchard Environments  
**ชื่อเรื่องภาษาไทย:** การวางแผนการเก็บเกี่ยวมะพร้าวด้วยหุ่นยนต์ที่คำนึงถึงความปลอดภัยและการกู้คืนเมื่อเกิดข้อขัดข้องในสภาพแวดล้อมสวนจำลอง
**สถานะเอกสาร:** Promotion-track working draft 0.1 — นำเนื้อหาวิจัยฐานเดิมมาจัดกรอบใหม่สำหรับการประเมินผลงาน ต้องตรวจหลักฐาน บทบาทผู้จัดทำ และหลักเกณฑ์หน่วยงานก่อนใช้จริง **ยังไม่ใช่ฉบับพร้อมยื่น**


> **Promotion-track separation notice:** เอกสารนี้เป็นสำเนาพัฒนาสำหรับชุดผลงาน 3 เรื่องเพื่อประกอบการประเมินตำแหน่ง แยกจากแผนตีพิมพ์นานาชาติ PSP-C01/PSP-C02/PSP-C03 และไม่เปลี่ยนสถานะของแผนตีพิมพ์ดังกล่าว การมีร่างนี้ไม่ใช่หลักฐานว่าผู้จัดทำเป็นผู้ดำเนินการทุกขั้นตอนหรือว่าผลงานเป็นผลงานของกรมวิชาการเกษตร
>
> **Evidence boundary:** ผลตัวเลขในเอกสารเป็นผลจากข้อมูลสังเคราะห์/การจำลองตามที่ระบุ ไม่ใช่ผลภาคสนาม ไม่ใช่การทดสอบเครื่องจริง และไม่ยืนยันความสุกทางชีววิทยาหรือความปลอดภัยของเครื่องจักรจริง

## บทคัดย่อ

### ที่มาและความสำคัญ
เครื่องจักรเกษตรอัตโนมัติทำงานใกล้คน สัตว์ โครงสร้างเหนือศีรษะ พื้นที่ลาดเอียง และอันตรายจากสภาพแวดล้อม ระบบวางแผนที่สร้างเส้นทางสั้นไม่ได้หมายความว่าปลอดภัย โดยเฉพาะเมื่อข้อมูลเซนเซอร์ขาดหาย ล้าสมัย ขัดแย้ง หรือไม่ถูกต้อง

### วัตถุประสงค์
ศึกษาสถาปัตยกรรม fail-closed สำหรับการวางแผนและ recovery supervisor ในสถานการณ์สวนจำลองที่กำหนดแน่นอน โดยฉีด fault อย่างชัดเจน กำหนด safe-stop states และตรวจสอบการตัดสินใจ recovery ได้

### วิธีการ
สถาปัตยกรรมจำลองแยกเป้าหมายงานออกจากข้อจำกัดด้านความปลอดภัย state machine ตรวจสอบ safety inputs ก่อนวางแผน ปฏิเสธสถานะที่ไม่ถูกต้องหรือล้าสมัย ตรวจ exclusion zones และ obstacle clearance และอนุญาตให้ถอยเฉพาะเมื่อมีการตรวจสอบเส้นทางถอยอย่างเป็นอิสระ การฉีด fault ครอบคลุม sensor dropout, stale timestamps, localization jumps, เส้นทางถูกปิดกั้น, communication loss และ actuator faults ในแบบจำลอง ประเมิน planner และ supervisor ด้วย raw transition logs และตัวชี้วัดความปลอดภัยที่กำหนดไว้ล่วงหน้า

### ผลการศึกษา

**ผลการทดลองจำลองรอบใหม่ (seed 20261231; ไม่ใช่หลักฐานความปลอดภัยทางกายภาพ).** ใน paired grid scenarios 200 ฉากจาก 50 hazard families static A* ชนกับ dynamic occupancy 74/200 (0.370; Wilson 95% interval 0.306–0.439; family-cluster interval 0.335–0.405) ส่วน time-expanded A* ทั้งแบบ wait และ no-wait ชน 0/200 เมื่อได้รับ future occupancy ที่ทราบแน่นอน ใน dynamic retreat campaign 500 ฉากของ generic DH arm พบ reference-collision 173 ฉาก, verified retreats 252, STOP_HOLD 248, conservative stops 75 และ false-safe 0 เมื่อเทียบ sampled reference (exact one-sided 95% upper bound 0.00597) ส่วน compound-fault campaign 500 ฉากมี fault events 1,400 รายการและ STOP_HOLD ครบ 500 ฉาก ไม่มี false-safe และไม่มี actuator commands ยังมีข้อจำกัดจาก oracle occupancy, generic geometry และ sampled verification

### สรุป
ผลงานที่มุ่งพัฒนาคือ protocol simulation ที่ทำซ้ำได้สำหรับทดสอบ fault handling และ recovery decision แบบอนุรักษนิยม ไม่สามารถรับรองเครื่องจักรจริงหรือยืนยันความปลอดภัยภาคสนาม การพัฒนาผลงานฉบับสมบูรณ์ต้องมี planner/simulator ที่ทำงานร่วมกันได้ การทดสอบ adversarial ผลเชิงปริมาณ และการเปรียบเทียบกับหลักความปลอดภัยของเครื่องจักรเกษตรที่มีอยู่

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

### 2.9 การวางแผนแบบ time-expanded และการตรวจ trajectory

เครื่องมือ time-expanded A* ขยายสถานะการค้นหาให้รวมเวลาและอนุญาต action สำหรับรอ โดยใช้ dynamic-occupancy schedule ที่ป้อนให้ล่วงหน้า schedule นี้เป็นข้อมูลอนาคตที่ทราบอยู่แล้วใน simulator จึงเป็น oracle input ไม่ใช่ perception หรือ prediction model ต้องรายงานผลเป็น baseline ภายใต้ known-future occupancy และห้ามกล่าวอ้างว่าระบบทำนายการเคลื่อนที่ของสิ่งกีดขวางได้

เครื่องมือ sampled joint-trajectory verifier แทรก configuration ระหว่างจุดตาม joint-space interpolation และแทน links เป็น capsule กับ obstacles เป็น sphere โดยเพิ่ม uncertainty margin ตามค่าที่กำหนด ผลการตรวจผ่านหมายถึงไม่พบ collision ใน configuration ที่สุ่มตรวจเท่านั้น ไม่ใช่ continuous collision proof หรือการยืนยัน dynamic feasibility ต้องรายงานจำนวน samples, interpolation convention, geometry approximation และ margin ที่ใช้

## 3. ผลการศึกษา

integrated rerun ใช้ source commit `0c7dd505fb6a7ac3f5e90d6782855ea86c175853`, master seed 20261231 (dynamic-retreat seed 902) และ deterministic synthetic scenarios รายงานแยกตาม campaign เนื่องจากนิยามสถานการณ์และ denominator แตกต่างกัน

**การเปรียบเทียบ dynamic-grid planner แบบ paired.** ประเมิน 200 scenarios แบ่งเป็น 50 hazard families โดยมี 4 variants ต่อ family static A* พบ collision 74/200 ฉาก (0.370; Wilson 95% interval 0.306–0.439; family-cluster interval 0.335–0.405) ส่วน time-expanded A* พบ 0/200 ทั้งแบบ allow-wait และ no-wait (Wilson upper 95% bound 0.0188; family-cluster interval 0–0) ทุกวิธีหาเส้นทางได้ครบ 200 ฉาก โดย time-expanded planners ได้รับ future occupancy schedule ที่ทราบแน่นอน จึงเป็นการเปรียบเทียบภายใต้ข้อมูล oracle ไม่ใช่ perception/prediction ผล paired exact McNemar test ระหว่าง static กับ time-expanded-with-wait ได้ p = 1.06 × 10⁻²² (มี discordant pairs 74 คู่ และไม่มีคู่ในทิศทางกลับกัน)

**Grid hazard/fault campaign.** ใน 2D grid scenarios 120 ฉาก มี dynamic hazard 42 ฉาก โดย 28 ฉากจบด้วย STOP_HOLD และอีก 14 ฉากใช้เส้นทางที่ replan และตรวจแล้วใน simulator มี fault injected 48 รายการและตรวจพบครบ 48/48 ไม่พบ grid-path collision, exclusion-zone violation หรือ false-safe; minimum abstract clearance เท่ากับ 0.1036 ม. ค่านี้ขึ้นกับ grid cell 0.25 ม. และ footprint หนึ่ง cell ไม่ใช่ระยะ clearance เชิงกล

**Fault/recovery campaign.** event campaign แยกต่างหาก 140 ฉาก มี fault injected และ detected 122/122 (fault-detection rate 1.0), safe stops 126 ครั้ง และ recovery attempts 18 ครั้ง โดยสำเร็จ 14 ครั้ง (0.778) ไม่พบ collision, exclusion-zone violation หรือ false-safe ตามนิยามของ log ทั้งนี้ recovery ที่ไม่สำเร็จ 4 ครั้งต้องคงรายงานเป็น unsuccessful outcomes ไม่ใช่นับเป็น successful recovery

**Dynamic retreat verifier.** ประเมิน 500 scenarios ด้วย generic two-revolute-joint DH arm เทียบ dense temporal reference ที่ใช้ independent closed-form planar forward kinematics และ 50 subdivisions ต่อ interval (500 reference samples ต่อ scenario) reference พบ collision scenarios 173 ฉาก (rate 0.346; Wilson 95% interval 0.306–0.389) verifier ยืนยัน retreat 252 ฉาก (verified fraction 0.504; Wilson 95% interval 0.460–0.548) และเข้า STOP_HOLD 248 ฉาก ไม่พบ false-safe เทียบ sampled reference (exact one-sided 95% upper bound 0.00597) มี conservative stops 75 ฉาก และตรวจ hazard pairs 22,178 คู่ temporal reference ยังเป็น sampling ไม่ใช่ formal continuous-time proof

**Compound-fault supervisor.** 500 state-vector scenarios มี fault events 1,400 รายการ ทุก scenario เข้า fail-closed STOP_HOLD ครบ 500/500 ไม่พบ false-safe (exact one-sided 95% upper bound 0.00597) และไม่มี actuator commands เป็นการทดสอบ supervisor logic เท่านั้น ไม่ได้พิสูจน์ physical fault detection หรือ machine response

**ตารางที่ 1 สรุปผลการทดลองจำลองด้านความปลอดภัยและการกู้คืนรอบใหม่**

| Campaign | จำนวนฉาก | ผลหลัก | ขอบเขต |
|---|---:|---|---|
| Static vs time-expanded A* | 200 / 50 families | Static 74/200 collisions (0.370; family CI 0.335–0.405); time-expanded 0/200 | ได้รับ future occupancy แบบ oracle; discrete grid |
| Grid hazard/fault | 120 | ตรวจพบ fault 48/48; collision 0; false-safe 0; hazard 42 ฉาก | 2D grid; abstract clearance 0.1036 ม. |
| Fault/recovery event log | 140 | ตรวจพบ fault 122/122; recovery สำเร็จ 14/18; unsafe outcomes 0 | Synthetic event definitions |
| Dynamic retreat verifier | 500 | verified 252; STOP_HOLD 248; false-safe 0; conservative stops 75 | Generic DH arm; sampled temporal reference |
| Compound-fault supervisor | 500 | 1,400 fault events; STOP_HOLD 500/500; false-safe 0 | Synthetic state vector; ไม่มี actuator output |

![Figure 4. อัตรา collision ของ dynamic-grid planner ใน Paper 3](../three-volume/figures/v3_planner_collision_rate.svg)

![Figure 5. ผลลัพธ์ dynamic retreat verifier](../three-volume/figures/v3_dynamic_retreat_outcomes.svg)

![Figure 6. ผลลัพธ์ compound-fault supervisor](../three-volume/figures/v3_compound_fault_outcomes.svg)

*ภาพที่ 4–6. ผลขึ้นกับสถานการณ์สังเคราะห์, oracle occupancy และ generic arm geometry*

### 3.1 ขอบเขตทางสถิติและตัวชี้วัดความปลอดภัย

เมื่อไม่พบ false-safe ใน 500 scenarios exact one-sided 95% binomial upper bound เท่ากับ 0.00597 ซึ่งเป็นขอบเขต finite-sample เฉพาะ simulator scenarios ที่กำหนดไว้ evaluator แยก false-safe decisions ออกจาก unsafe outcomes (collision หรือ exclusion-zone violation) และไม่ตีความ verified replanned path หลัง dynamic hazard ว่าเป็นความผิดพลาดเพียงเพราะไม่ได้สั่ง stop ทั้งจำนวนศูนย์และ confidence bounds ไม่ได้ยืนยัน continuous-time collision freedom, physical risk reduction, product safety หรือ certification

## 4. อภิปรายผล

rerun seed 20261231 มี planner scenarios 200 ฉากใน 50 families โดย static A* ชน 74/200 ขณะที่ time-expanded ทั้งสองแบบชน 0/200 ภายใต้ oracle future occupancy ส่วน retreat campaign 500 ฉากมี verified retreats 252, STOP_HOLD 248, reference-collision 173 และ conservative stops 75 โดยไม่พบ false-safe เมื่อเทียบ sampled reference แต่ oracle occupancy และ sampled verification ยังคงเป็นข้อจำกัด ผลศูนย์ไม่ใช่ continuous-time guarantee หรือหลักฐานความปลอดภัยทางกายภาพ

fault/recovery event log 140 ฉากตรวจพบ fault ครบ 122/122 และมี recovery สำเร็จ 14 จาก 18 attempts (อีก 4 attempts ไม่สำเร็จและต้องคงเป็น failure outcomes) มี safe stops 126 ครั้งและไม่พบ collision, exclusion-zone violation หรือ false-safe ตามนิยาม log ตัวเลขเหล่านี้เป็นผล simulator เชิงพรรณนา ไม่ใช่ประสิทธิผลด้านความปลอดภัยในโลกจริง

2D grid campaign 120 ฉากตรวจพบ fault ครบ 48/48 และไม่พบ grid-path collisions หรือ false-safe มี dynamic hazard 42 ฉาก โดย 28 ฉาก STOP_HOLD และ 14 ฉากใช้ replanned path ที่ผ่านการตรวจใน simulator minimum clearance 0.1036 เมตรผูกกับ abstraction ของ cell 0.25 เมตรและ footprint หนึ่ง cell จึงห้ามตีความเป็นระยะ clearance เชิงกล ผลศูนย์ขึ้นกับ grid geometry, obstacle definitions และจำนวน scenario ไม่ได้แปลว่าความเสี่ยงจริงเป็นศูนย์

time-expanded A* เพิ่มขอบเขตการทดสอบการวางแผนโดยอนุญาตให้รอเมื่อมี dynamic-occupancy schedule ที่กำหนดไว้ แต่ไม่ได้แก้ปัญหา perception หรือ prediction และการรู้ตารางการเคลื่อนที่ล่วงหน้าอาจมองโลกดีเกินจริงเมื่ออนาคตไม่แน่นอน ส่วน sampled joint-trajectory checker เพิ่มการตรวจ collision ระหว่าง configuration แต่ capsule/sphere approximation และจำนวน sample จำกัดอาจพลาด collision ระหว่าง sample เครื่องมือทั้งสองไม่ได้เปลี่ยนการทดลอง 2D grid ให้กลายเป็น integrated 3D orchard safety benchmark

ดังนั้น contribution ที่ควรประเมินคือ benchmark ที่ทำซ้ำได้สำหรับ fail-closed hazard handling, independent retreat verification, dynamic occupancy และ false-safe accounting ไม่ใช่การอ้าง state machine ใหม่หรือ certified safety ต้องเปรียบเทียบกับ nominal planners และ permissive-input baselines บน scenario sets ที่ตรึงไว้และแยก family หลักการ ISO 12100 และ ISO 18497:2024 เป็นบริบทด้านวิศวกรรม แต่ software study นี้ไม่ได้ยืนยัน compliance กับมาตรฐานดังกล่าว


## 5. ข้อจำกัด

campaign ปัจจุบันเป็น deterministic 2D event/grid smoke tests ไม่ใช่ integrated 3D orchard simulation dynamic-occupancy planner สมมติว่าทราบ schedule ในอนาคต จึงไม่ได้ทดสอบ perception/prediction ภายใต้ความไม่แน่นอน trajectory checker ตรวจ configuration ที่สุ่มตัวอย่างด้วย capsule/sphere approximation และไม่พิสูจน์ continuous swept-volume safety ยังไม่มี baseline comparison ที่ครบ, family-held-out evaluation, adversarial scenario coverage, independent retreat verification ในทุกกรณี, independent safety review หรือ physical validation ไม่ได้ทดสอบ human/animal dynamics, mechanical stopping distance, structural failure, wind, sensor degradation แบบสมจริง หรือ common-cause failures จึงไม่สามารถกล่าวอ้าง risk reduction, functional safety, compliance หรือ field reliability


## 6. สรุป

หลักฐานปัจจุบันรองรับได้เฉพาะ simulation ที่มีขอบเขตชัดเจนสำหรับ dynamic-grid planning, sampled DH-arm retreat verification และ fail-closed compound-fault supervision ผลรอบใหม่มี static A* collision 74/200 เทียบกับ time-expanded 0/200 ภายใต้ oracle occupancy; retreat verifier ยืนยัน 252/500 และเข้า STOP_HOLD 248/500 โดยไม่พบ false-safe ใน sampled reference; compound-fault supervisor เข้า STOP_HOLD 500/500 จาก 1,400 fault events งานฉบับสมบูรณ์ยังต้องเปรียบเทียบ planner ภายใต้ข้อมูลเดียวกัน เพิ่ม hazard prediction uncertainty ใช้ geometry 3D ของผลิตภัณฑ์ และทำ collision analysis แบบ continuous หรือ conservative bound พร้อม independent safety review ไม่มีข้อกล่าวอ้างด้านความปลอดภัยทางกายภาพหรือการรับรองมาตรฐาน

## คำประกาศ

ทุนวิจัย ผลประโยชน์ทับซ้อน จริยธรรม บทบาทผู้เขียน การเปิดเผยการใช้ AI และ data/code availability ต้องกรอกตามข้อเท็จจริงและหลักเกณฑ์ที่เกี่ยวข้อง ห้ามแต่งสังกัด ORCID ทุน หรือการอนุมัติ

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

**หมายเหตุการตรวจอ้างอิง:** ตรวจสอบ edition/status ของมาตรฐานและ metadata บทความอีกครั้งก่อนใช้เป็นผลงานฉบับสมบูรณ์


## บันทึกการปรับเข้าสู่ promotion track — 2 มกราคม 2027

เอกสารนี้เป็นร่างภาษาไทยแยกจาก publication track โดยใช้เนื้อหาและหลักฐานทางเทคนิคเดิมเป็นฐาน ไม่มีการอ้างว่ามีผลทดลองใหม่เกิดขึ้นจากการปรับเอกสารครั้งนี้

**งานที่ยังต้องดำเนินการก่อนใช้ยื่น**
1. ตรวจสอบ raw logs, source commit, artifact hash และตัวหารของผลทุกตาราง/รูป
2. ทำ clean-checkout reproduction โดยอิสระ และบันทึก environment/commands/outputs
3. ตรวจสอบเอกสารอ้างอิงและ DOI ทีละรายการ รวมถึงความถูกต้องของชื่อผู้แต่ง ปี และ metadata
4. ทำ claim-to-evidence matrix ให้ครบทุกข้อกล่าวอ้างในบทคัดย่อ ผล และอภิปราย
5. ตรวจความซ้ำซ้อนกับอีกสองผลงานและระบุ contribution เฉพาะของเรื่องนี้
6. ยืนยันผู้จัดทำ ผู้ร่วมงาน บทบาท สิทธิในข้อมูล/ซอฟต์แวร์ และการอนุญาตใช้ทรัพยากร
7. ตรวจหลักเกณฑ์การประเมินตำแหน่งที่หน่วยงานใช้จริงก่อนจัดรูปแบบฉบับยื่น

**สถานะ:** DRAFT 0.1 / HOLD FOR FINAL PROMOTION USE. การมีร่างฉบับนี้ไม่ใช่การรับรองว่าผลงานผ่านการประเมินหรือตีพิมพ์แล้ว.


## การออกแบบการทดลองและสถานะ protocol
ใช้ protocol matrix และ Amendment 1.1 ซึ่งกำหนดการแยก false-safe จาก unsafe outcomes, deterministic family splits และ fresh seeds ก่อน integrated CI. Campaigns แยกกัน ได้แก่ dynamic-grid 200 scenarios, grid hazard/fault 120, fault/recovery 140, dynamic retreat 500 และ compound-fault 500. ห้ามรวม denominator ข้าม campaign.

## การวิเคราะห์ข้อผิดพลาดและ robustness
Static A* ชน dynamic occupancy 74/200; time-expanded A* 0/200 แต่ได้รับ known future occupancy ล่วงหน้า. Fault/recovery มี recovery ไม่สำเร็จ 4/18; dynamic retreat มี STOP_HOLD 248/500 และ conservative stops 75; compound fault 500/500 STOP_HOLD. Zero observed false-safe ใน simulator ไม่ใช่หลักฐานว่า risk เป็นศูนย์หรือเป็น continuous-time safety proof.

## ผลงานทางวิทยาศาสตร์และนัยเชิงปฏิบัติ
หลักฐานปัจจุบันสนับสนุน simulation protocol สำหรับ fail-closed state handling และ conservative recovery accounting. ยังไม่ใช่ safety case ของหุ่นยนต์จริง ไม่ยืนยัน braking, dynamics, actuator latency, stability, payload, human/animal interaction หรือ certification.

## คำแถลงความพร้อมใช้ข้อมูล
Per-scenario logs และ summaries อยู่ใน artifact 18270791114; hash และการรวมผลซ้ำอยู่ใน `RAW_ARTIFACT_REANALYSIS_20270102.md`. การเผยแพร่ raw scenario logs ต้องตรวจสิทธิและใบอนุญาตก่อน.

## คำแถลงความพร้อมใช้รหัส
Planner, supervisor, fault and retreat tools อยู่ใน `research/three-volume/tools/`. สถานะ public release และสิทธิของผู้ร่วมพัฒนาต้องยืนยันก่อนเผยแพร่.

## ทุนวิจัย ผลประโยชน์ทับซ้อน และผู้มีส่วนร่วม
- ทุนวิจัย: [ยืนยันจากเอกสารจริง]
- ผลประโยชน์ทับซ้อน: [ผู้เขียนยืนยัน]
- ผู้มีส่วนร่วม/สัดส่วน: [กรอกเฉพาะงานที่ทำจริงและรับรองโดยผู้เกี่ยวข้อง]
- การใช้ AI: ใช้ generative AI ช่วยร่าง/เรียบเรียงและสนับสนุนการตรวจวิเคราะห์ใน workflow; ผู้เขียนมนุษย์ต้องตรวจสอบผล/มาตรฐาน/แหล่งอ้างอิงและรับผิดชอบฉบับสุดท้าย.

## ภาคผนวกและเอกสารเสริม
A. Hazard taxonomy and state-machine specification; B. planner and supervisor configurations; C. per-scenario logs and all failed recovery outcomes; D. retreat verifier settings and sampled-reference limitations; E. compound-fault event logs; F. ISO standards mapping and claim-to-evidence matrix.


## การทดลองเสริม: observable dynamic-hazard prediction (แยกจาก V3 CI หลัก)
จัดทำ grid benchmark ใหม่ 20×20 โดย predictor ได้รับเพียงตำแหน่งสิ่งกีดขวาง 2 observations ที่ t−1=(10,0) และ t=0=(10,1) แล้ว extrapolate constant velocity พร้อม uncertainty inflation แบบ Chebyshev. มี 50 scenario families × 4 motion patterns = 200 scenarios; แบ่ง validation 10 families/40 scenarios และ test 40 families/160 scenarios. เลือก inflation radius ที่สั้นที่สุดซึ่งไม่มี collision ใน validation: 2 cells.

ผล test: static A* ชน 88/160 (0.550; Wilson 95% 0.473–0.625; mean path 17 steps); predicted time-expanded A* ชน 0/160 (Wilson 95% 0–0.023; exact one-sided 95% upper bound 0.01855; mean path 22 steps); oracle time-expanded ชน 0/160 (mean path 17.55 steps). Prediction RMSE 6.59 grid cells, max error 19 cells. ผลนี้แสดง trade-off ของ conservative prediction ใน grid benchmark ขนาดเล็กเท่านั้น; oracle baseline ใช้ true future occupancy และไม่ใช่ deployable. ชุด validation/test แบ่ง family แต่ใช้ 4 motion-pattern types และ turn-time range เดียวกัน. ไม่ใช่ orchard/robot/physical safety validation. ดู `DYNAMIC_HAZARD_PREDICTION_BENCHMARK_20270102.md`.


## ภาพประกอบเสริม (Supplementary Visual Figure)

![ภาพเสริม S3 การเปรียบเทียบแนวคิดระหว่างการวางแผนเส้นทางแบบคงที่และแบบพลวัต ขอบเขตอันตรายที่คาดการณ์ และลำดับการหยุด/กู้คืนโดย supervisory controller แผนภาพนี้ไม่ใช่แบบระบบควบคุมความปลอดภัยที่ผ่านการรับรอง](../three-volume/figures/promotion_paper3_safety_planning_visuals.svg)

*ภาพเสริม S3 การเปรียบเทียบแนวคิดระหว่างการวางแผนเส้นทางแบบคงที่และแบบพลวัต ขอบเขตอันตรายที่คาดการณ์ และลำดับการหยุด/กู้คืนโดย supervisory controller แผนภาพนี้ไม่ใช่แบบระบบควบคุมความปลอดภัยที่ผ่านการรับรอง*

โปรดอ่านภาพนี้เป็นภาพสังเคราะห์/จำลอง/เชิงแนวคิดเท่านั้น ไม่ใช่ภาพถ่ายภาคสนามหรือหลักฐานผลการทดลองจริง
