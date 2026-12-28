# Volume 3 — ร่างบทความวิจัยฉบับเต็ม (ภาษาไทย)

**ชื่อเรื่อง:** การวางแผนการเก็บเกี่ยวมะพร้าวด้วยหุ่นยนต์โดยคำนึงถึงความปลอดภัยและการฟื้นคืนการทำงานในสภาพแวดล้อมสวนจำลอง  
**สถานะเอกสาร:** ร่างบทความ B — ปรับอภิปรายผลให้รวม time-expanded A* และ sampled joint-trajectory screening พร้อมระบุขอบเขต oracle occupancy schedule และข้อจำกัดของ geometric sampling แล้ว แต่ยังไม่มี integrated 3D orchard evaluation และ independent safety review **ยังไม่อนุมัติให้ส่งวารสาร**n แล้ว และรัน 2D grid/fault smoke campaigns เบื้องต้น แต่ integrated 3D orchard experiments และการทบทวนโดยอิสระยังไม่เสร็จ **ยังไม่ใช่ฉบับพร้อมส่งวารสาร**

## บทคัดย่อ

### ที่มาและความสำคัญ
เครื่องจักรเกษตรอัตโนมัติทำงานใกล้คน สัตว์ โครงสร้างเหนือศีรษะ พื้นที่ลาดเอียง และอันตรายจากสภาพแวดล้อม ระบบวางแผนที่สร้างเส้นทางสั้นไม่ได้หมายความว่าปลอดภัย โดยเฉพาะเมื่อข้อมูลเซนเซอร์ขาดหาย ล้าสมัย ขัดแย้ง หรือไม่ถูกต้อง

### วัตถุประสงค์
ศึกษาสถาปัตยกรรม fail-closed สำหรับการวางแผนและ recovery supervisor ในสถานการณ์สวนจำลองที่กำหนดแน่นอน โดยฉีด fault อย่างชัดเจน กำหนด safe-stop states และตรวจสอบการตัดสินใจ recovery ได้

### วิธีการ
สถาปัตยกรรมจำลองแยกเป้าหมายงานออกจากข้อจำกัดด้านความปลอดภัย state machine ตรวจสอบ safety inputs ก่อนวางแผน ปฏิเสธสถานะที่ไม่ถูกต้องหรือล้าสมัย ตรวจ exclusion zones และ obstacle clearance และอนุญาตให้ถอยเฉพาะเมื่อมีการตรวจสอบเส้นทางถอยอย่างเป็นอิสระ การฉีด fault ครอบคลุม sensor dropout, stale timestamps, localization jumps, เส้นทางถูกปิดกั้น, communication loss และ actuator faults ในแบบจำลอง ประเมิน planner และ supervisor ด้วย raw transition logs และตัวชี้วัดความปลอดภัยที่กำหนดไว้ล่วงหน้า

### ผลการศึกษา
**มีเพียง smoke tests จาก simulation เบื้องต้น** fault campaign 140 สถานการณ์ตรวจพบ injected faults 126/126 ครั้ง ตรวจสอบ retreat requests ผ่าน 7/14 ครั้ง และเข้าสู่ STOP_HOLD 133/140 สถานการณ์ ส่วน 2D grid campaign 120 สถานการณ์ตรวจพบ injected faults 55/55 ครั้ง และไม่พบ grid-path collision หรือ false-safe decision ผลจาก event/grid แบบ deterministic นี้ไม่ใช่หลักฐานความปลอดภัยทางกายภาพ ไม่มี 3D orchard หรือ swept-volume model และไม่ยืนยันการลดความเสี่ยง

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

**หลักฐาน smoke test จาก simulation เบื้องต้น (CI run 52333402010; ไม่ใช่ผลความปลอดภัยทางกายภาพ)** standalone seeded fault campaign รัน 140 สถานการณ์: ตรวจพบ fault ที่ฉีด 126/126 รายการ; ประเมิน retreat requests 14 ครั้ง โดยมี 7 ครั้งที่เส้นทางถอยผ่านการตรวจสอบ (7/14); และ 133/140 สถานการณ์เข้าสู่ STOP_HOLD (0.95) log ที่ป้อนให้ evaluator บันทึก collision, exclusion-zone violation และ false-safe เท่ากับศูนย์ อีก campaign หนึ่งเป็น 2D grid replanning 120 สถานการณ์ มี dynamic hazards 39 สถานการณ์และ injected faults 55 รายการ ตรวจพบ fault 55/55; 20/39 hazard scenarios เข้าสู่ STOP_HOLD (0.5128); grid-path audit ไม่พบ path collision หรือ false-safe และ minimum grid clearance เท่ากับ 0.10355 เมตร ภายใต้ cell size 0.25 เมตรและ footprint หนึ่ง cell

ตัวเลขเหล่านี้เป็นเพียง deterministic software/simulation smoke metrics ซึ่งขึ้นกับ scenario generator และนิยาม event ไม่ใช่อัตราอุบัติเหตุ ค่าการลดความเสี่ยง การทดสอบ collision ทางกายภาพ หรือการรับรองความปลอดภัย 2D grid ไม่ได้จำลอง 3D swept volumes, human/animal dynamics, ระยะหยุดจริง หรือฟิสิกส์ของสวน
## 4. อภิปรายผล

smoke campaigns แสดงว่า software ปัจจุบันสามารถรัน fault injection แบบ deterministic และตรวจเส้นทางบน 2D grid ภายใต้นิยาม scenario ที่ป้อนให้ได้ standalone fault campaign ตรวจพบ injected faults ทั้ง 126 รายการ แต่มี retreat requests เพียง 7 จาก 14 รายการที่มีเส้นทางถอยผ่านการตรวจสอบ นี่ไม่จำเป็นต้องหมายถึงระบบล้มเหลว เพราะเมื่อไม่สามารถยืนยันความปลอดภัยของ retreat ได้ การคงสถานะ STOP_HOLD คือผลแบบ fail-closed ที่ตั้งใจไว้ อย่างไรก็ตาม อีกเจ็ดกรณีต้องวิเคราะห์แยกตาม fault type และ scenario family ก่อนกล่าวอ้างสมรรถนะ recovery จำนวน STOP_HOLD รวม 133/140 เป็นเพียงสถิติเชิงพรรณนา ไม่ใช่ตัวชี้วัดประสิทธิผลด้านความปลอดภัย

2D grid campaign แยกต่างหากตรวจพบ injected faults 55/55 และไม่พบ grid-path collisions หรือ false-safe decisions ใน 120 scenarios ผลศูนย์ดังกล่าวขึ้นกับ grid geometry, obstacle definitions, event logic และจำนวน scenario ที่ทดสอบ ไม่ได้แปลว่าความเสี่ยงจริงเป็นศูนย์หรือความน่าจะเป็นอุบัติเหตุภาคสนามต่ำมาก minimum clearance 0.10355 เมตรผูกกับ abstraction ของ cell 0.25 เมตรและ footprint หนึ่ง cell จึงห้ามตีความเป็นระยะ clearance เชิงกล

time-expanded A* เพิ่มขอบเขตการทดสอบการวางแผนโดยอนุญาตให้รอเมื่อมี dynamic-occupancy schedule ที่กำหนดไว้ แต่ไม่ได้แก้ปัญหา perception หรือ prediction และการรู้ตารางการเคลื่อนที่ล่วงหน้าอาจมองโลกดีเกินจริงเมื่ออนาคตไม่แน่นอน ส่วน sampled joint-trajectory checker เพิ่มการตรวจ collision ระหว่าง configuration แต่ capsule/sphere approximation และจำนวน sample จำกัดอาจพลาด collision ระหว่าง sample เครื่องมือทั้งสองไม่ได้เปลี่ยนการทดลอง 2D grid ให้กลายเป็น integrated 3D orchard safety benchmark

ดังนั้น contribution ที่ควรประเมินคือ benchmark ที่ทำซ้ำได้สำหรับ fail-closed hazard handling, independent retreat verification, dynamic occupancy และ false-safe accounting ไม่ใช่การอ้าง state machine ใหม่หรือ certified safety ต้องเปรียบเทียบกับ nominal planners และ permissive-input baselines บน scenario sets ที่ตรึงไว้และแยก family หลักการ ISO 12100 และ ISO 18497:2024 เป็นบริบทด้านวิศวกรรม แต่ software study นี้ไม่ได้ยืนยัน compliance กับมาตรฐานดังกล่าว


## 5. ข้อจำกัด

campaign ปัจจุบันเป็น deterministic 2D event/grid smoke tests ไม่ใช่ integrated 3D orchard simulation dynamic-occupancy planner สมมติว่าทราบ schedule ในอนาคต จึงไม่ได้ทดสอบ perception/prediction ภายใต้ความไม่แน่นอน trajectory checker ตรวจ configuration ที่สุ่มตัวอย่างด้วย capsule/sphere approximation และไม่พิสูจน์ continuous swept-volume safety ยังไม่มี baseline comparison ที่ครบ, family-held-out evaluation, adversarial scenario coverage, independent retreat verification ในทุกกรณี, independent safety review หรือ physical validation ไม่ได้ทดสอบ human/animal dynamics, mechanical stopping distance, structural failure, wind, sensor degradation แบบสมจริง หรือ common-cause failures จึงไม่สามารถกล่าวอ้าง risk reduction, functional safety, compliance หรือ field reliability


## 6. สรุป

ร่างนี้กำหนด protocol simulation แบบ fail-closed สำหรับการวางแผนและ recovery ของหุ่นยนต์เก็บเกี่ยวมะพร้าว contribution ยังเป็นข้อเสนอจนกว่าจะพัฒนา planner, hazard model, fault injection, การประเมินเชิงปริมาณ และหลักฐานการทำซ้ำครบถ้วน ไม่ใช่การรับรองความปลอดภัยหรือคำกล่าวอ้างว่าการเก็บเกี่ยวจริงปลอดภัย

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

10. Sun, M., Zhao, C., Yang, L., Liu, H., Hu, S., & Xiong, Y. (2026). Vision-based early fault diagnosis and self-recovery for strawberry harvesting robots. *Artificial Intelligence in Agriculture, 16*(3), 1552–1566. https://doi.org/10.1016/j.aiia.2026.05.009
11. Ge, Z., Lu, W., Gao, H., & Chen, P. (2026). Morphology-aware model predictive path integral control for agricultural robot navigation. *Frontiers in Robotics and AI, 13*. https://doi.org/10.3389/frobt.2026.2033499
12. Xu, Y. (2026). Harvesting target positioning and robotic arm obstacle avoidance algorithm based on improved YOLOv8 and BIT*. *Frontiers in Mechanical Engineering, 12*, 1741396. https://doi.org/10.3389/fmech.2026.1741396

**หมายเหตุการตรวจอ้างอิง:** ตรวจสอบ edition/status ของมาตรฐานและ metadata บทความอีกครั้งก่อนส่งวารสาร


## ภาคผนวกการปรับปรุง Draft B — 2026-12-29

ต้นฉบับภาษาไทยฉบับนี้ปรับให้สอดคล้องกับ English Draft B และเอกสาร `EXPERIMENT_PREREGISTRATION_AND_EVALUATION_MATRIX.md` โดยเพิ่มข้อกำหนด/ข้อจำกัดของเครื่องมือที่พัฒนาแล้ว และเขียนอภิปรายผลจากหลักฐานที่มีจริง ไม่ได้เพิ่มผลการทดลองใหม่หรืออ้างว่าทำ confirmatory benchmark แล้ว การผ่าน unit tests/CI เป็นหลักฐานการตรวจสอบซอฟต์แวร์ ไม่ใช่ผลพิสูจน์สมมติฐานทางวิทยาศาสตร์

**สถานะการส่งวารสาร: NO-GO** จนกว่าจะมีผล benchmark ที่ทำซ้ำได้ การตรวจสอบ novelty, provenance/licence/origin, independent reproduction, figures/tables ที่สร้างจาก raw outputs, references ที่ตรวจสอบครบ และ declarations/journal compliance ที่ผู้เขียนยืนยันตามจริง
