# หนังสือวิชาการฉบับรวมผลงานวิจัยมะพร้าว 3 เรื่อง

**สถานะ:** ต้นฉบับวิชาการฉบับร่างเพื่อพัฒนาต่อ; ยังไม่มีผลทดลองที่ยืนยันแล้วและยังไม่ใช่ฉบับพร้อมยื่นประเมิน  
**เป้าหมายการใช้:** ประกอบการประเมินตำแหน่งนักวิชาการเกษตรชำนาญการพิเศษ (ระดับความรู้ความสามารถ 3) โดยต้องตรวจหลักเกณฑ์และประเภทผลงานกับหน่วยงานบุคคลก่อน  
**แหล่งผลงานเดิม:** GitHub Private repositories ทั้งสามแห่งที่ระบุในส่วนแหล่งที่มา; ไม่ใช้หัวข้อหุ่นยนต์เก็บเกี่ยวสามเรื่องที่เคยร่างไว้แทนผลงานเดิม

## ชื่อหนังสือ

**ชื่อภาษาไทย:** การประยุกต์ใช้ปัญญาประดิษฐ์เพื่อจำแนกระดับความแก่ ตรวจจับและนับผลมะพร้าว และสนับสนุนการตัดสินใจเก็บเกี่ยว

**ชื่อภาษาอังกฤษ:** *Application of Artificial Intelligence for Coconut Maturity Classification, Fruit Detection and Counting, and Harvest Decision Support*

## บทคัดย่อภาษาไทย

หนังสือเล่มนี้รวบรวมกรอบการวิจัยสามด้านที่เชื่อมโยงกันในการประยุกต์ใช้ปัญญาประดิษฐ์กับงานมะพร้าว ได้แก่ (1) การพัฒนาแบบจำลองจากภาพถ่ายเพื่อจำแนกระดับลักษณะความแก่ของผลมะพร้าว (2) การตรวจจับและนับจำนวนผลมะพร้าวที่มองเห็นได้ในภาพ และ (3) การพัฒนาระบบสนับสนุนการตัดสินใจเก็บเกี่ยวโดยใช้ผลการประเมินระดับความแก่ร่วมกับข้อมูลบริบท งานทั้งสามมีขอบเขตและคำถามวิจัยต่างกัน แต่เชื่อมต่อกันผ่านสัญญาข้อมูล การกำกับแหล่งที่มา การจัดการความไม่แน่นอน และการแสดงผลเพื่อให้ผู้ใช้ตรวจสอบได้

งานที่หนึ่งมุ่งจำแนกกลุ่มลักษณะจากภาพ โดยต้องแยกสีหรือรูปลักษณ์ภายนอกจากความแก่ทางสรีรวิทยาและความพร้อมเก็บเกี่ยว งานที่สองมุ่งนับเฉพาะผลที่มองเห็นและระบุได้ในภาพ ไม่อนุมานผลที่ถูกบดบังหรือจำนวนทั้งต้นจากภาพเดียว งานที่สามนำผลการประเมินและข้อมูลประกอบมาจัดลำดับการตรวจสอบ โดยให้มนุษย์เป็นผู้ยืนยันการตัดสินใจเชิงปฏิบัติการ ระบบไม่อนุมัติการเก็บเกี่ยวหรือควบคุมเครื่องจักรโดยอัตโนมัติ

ระเบียบวิธีที่จัดทำในฉบับนี้กำหนดให้ใช้ข้อมูลสังเคราะห์ที่มีค่าความจริงจากสถานะจำลองอย่างกำหนดแน่นอนสำหรับการทดสอบซอฟต์แวร์และอัลกอริทึมภายในขอบเขตจำลองเท่านั้น ไม่ใช้ผลดังกล่าวอ้างเป็นค่าความจริงทางชีววิทยาหรือผลภาคสนาม และไม่สร้างตัวเลขผลการทดลองขึ้นเอง ข้อจำกัดสำคัญคือ README ต้นฉบับของงานจำแนกและงานนับกล่าวถึงการใช้ผู้เชี่ยวชาญกำหนด/ตรวจป้ายกำกับ แต่กฎการดำเนินงานปัจจุบันห้ามใช้ human annotation หรือ manual label correction เป็น ground truth จึงต้องถือเป็นประเด็นขัดแย้งที่ยังไม่อนุมัติ หากไม่เปลี่ยนกฎนี้ ข้อสรุปของงานจำแนกและนับจะจำกัดอยู่ที่การทดสอบบนข้อมูลสังเคราะห์และไม่อาจยืนยันความถูกต้องกับผลมะพร้าวจริงได้

หนังสือเล่มนี้จึงเป็นกรอบการทำงานที่ตรวจสอบย้อนกลับได้สำหรับพัฒนางานวิจัยทั้งสามเรื่อง โดยผลลัพธ์เชิงประจักษ์ การประเมินประโยชน์จริง การตรวจเอกสารอ้างอิง และความพร้อมส่งวารสารต้องดำเนินการและมีหลักฐานก่อนปิดต้นฉบับ

## Abstract

This monograph consolidates three connected but distinct research studies applying artificial intelligence to coconut production: (1) image-based classification of coconut fruit maturity-related appearance, (2) detection and counting of visibly identifiable coconut fruits in images, and (3) an AI-based decision-support workflow for harvest inspection and prioritization. The studies share data-governance, provenance, uncertainty, and traceability principles while retaining separate research questions, methods, and evaluation criteria.

Study 1 investigates image-based classification of operational appearance classes and explicitly distinguishes external appearance from physiological maturity and harvest readiness. Study 2 estimates only the number of fruits visibly identifiable in an image and does not infer fully occluded fruits or whole-tree totals from a single view. Study 3 combines model outputs with contextual information to prioritize human inspection; a qualified human remains responsible for operational harvest decisions. The system does not autonomously authorize harvesting or control machinery.

The methods in this draft prioritize deterministic synthetic data for software and algorithm testing within the simulator. Simulator-derived labels are not biological ground truth and do not establish field performance. No experimental results are invented. A material methodological conflict remains: the original repositories describe expert-defined or human-verified labels, whereas the current project-wide constraint prohibits human annotation and manual label correction as ground truth. Unless an explicit policy exception is approved, classification and counting claims must remain limited to synthetic benchmark performance and cannot be interpreted as validation on real coconuts.

This monograph therefore provides an auditable research framework. Empirical results, practical-benefit evidence, complete reference verification, and journal readiness remain pending and must be supported by retained evidence before final submission.

**คำสำคัญ:** มะพร้าว; ปัญญาประดิษฐ์; การจำแนกภาพ; การตรวจจับวัตถุ; การนับผล; ระบบสนับสนุนการตัดสินใจ  
**Keywords:** coconut; artificial intelligence; image classification; object detection; fruit counting; decision support system

## คำนำและบทนำ

มะพร้าวเป็นพืชเศรษฐกิจที่การจัดการผลผลิตต้องอาศัยข้อมูลเกี่ยวกับลักษณะผล จำนวนผล และการตัดสินใจเก็บเกี่ยว การประเมินด้วยสายตาหรือประสบการณ์มีบทบาทสำคัญ แต่การจัดเก็บข้อมูลอย่างเป็นระบบและตรวจสอบย้อนกลับได้อาจช่วยสนับสนุนการวางแผนและการให้คำแนะนำทางการเกษตรได้ เทคโนโลยีปัญญาประดิษฐ์และคอมพิวเตอร์วิทัศน์เปิดโอกาสให้พัฒนาระบบวิเคราะห์ภาพและจัดการข้อมูลจำนวนมาก อย่างไรก็ตาม ประสิทธิภาพของระบบขึ้นอยู่กับนิยามข้อมูลอ้างอิง คุณภาพภาพ ความหลากหลายของสภาพแวดล้อม และการออกแบบการประเมินที่เหมาะสม

หนังสือฉบับนี้จัดโครงสร้างจากผลงานวิจัยเดิมสามเรื่องในคลังข้อมูลส่วนบุคคล ได้แก่ การจำแนกระดับความแก่ การตรวจจับและนับผล และระบบสนับสนุนการตัดสินใจเก็บเกี่ยว โดยไม่ถือว่าการเชื่อมโยงสามเรื่องเป็นหลักฐานว่าระบบบูรณาการเสร็จสมบูรณ์แล้ว

## วัตถุประสงค์

1. สังเคราะห์กรอบการจำแนกลักษณะ/ระดับความแก่ของผลมะพร้าวจากภาพถ่าย พร้อมกำหนดขอบเขตการตีความผล
2. สังเคราะห์กรอบการตรวจจับและนับผลมะพร้าวที่มองเห็นได้จากภาพ โดยจัดการการซ้อนทับและการบดบัง
3. สังเคราะห์กรอบระบบสนับสนุนการตัดสินใจเก็บเกี่ยวที่ใช้ผลการประเมินร่วมกับข้อมูลบริบทและการยืนยันโดยมนุษย์
4. กำหนดแนวทางการประเมินผล ความไม่แน่นอน การกำกับดูแลข้อมูล และการตรวจสอบย้อนกลับที่แยกตามคำถามวิจัย

## ขอบเขตและนิยาม

- **ระดับความแก่จากภาพ:** ในกรณีที่ไม่มีค่าความจริงทางชีววิทยาที่ผ่านการตรวจสอบ ให้ใช้คำว่า “กลุ่มลักษณะปรากฏเชิงปฏิบัติการ” และไม่สรุปความแก่ทางสรีรวิทยาจากสีเพียงอย่างเดียว
- **ผลที่ตรวจจับได้:** ผลรายผลที่มองเห็นและระบุได้ในภาพ ไม่รวมผลที่ถูกบังทั้งหมด
- **จำนวนผล:** จำนวนผลที่ตรวจจับได้ตามกฎการจับคู่และเกณฑ์ประเมินที่กำหนด ไม่ใช่จำนวนผลทั้งหมดบนต้นหรือในสวน
- **ระบบสนับสนุนการตัดสินใจ:** ระบบจัดข้อมูลและแนะนำลำดับการตรวจสอบ ไม่ใช่ผู้อนุมัติการเก็บเกี่ยว
- **ข้อมูลสังเคราะห์:** ใช้ทดสอบโค้ดและพฤติกรรมในฉากจำลอง ไม่ใช่ตัวแทนข้อมูลจริงทางชีววิทยาหรือหลักฐานภาคสนาม

## โครงสร้างเนื้อหา

### เรื่องที่ 1 การจำแนกระดับความแก่ของผลมะพร้าวจากภาพถ่าย

**ชื่อภาษาไทย:** การพัฒนาแบบจำลองปัญญาประดิษฐ์เพื่อจำแนกระดับความแก่ของผลมะพร้าวจากภาพถ่าย  
**English:** *Development of an Artificial Intelligence Model for Coconut Fruit Maturity Classification Using Image Analysis*

ศึกษาการจำแนกผลมะพร้าวรายผลจากภาพ โดยกำหนดกลุ่มเบื้องต้น ได้แก่ เขียวอ่อน เขียวแก่ เหลือง และน้ำตาล ประเด็นวิจัยครอบคลุมความแตกต่างระหว่างกลุ่ม การสับสนระหว่างกลุ่ม และผลของแสง เงา มุมมอง ระยะ และการบดบัง การรายงานผลต้องไม่เรียกกลุ่มสีว่าเป็นความแก่ทางชีววิทยาหรือความพร้อมเก็บเกี่ยวหากไม่มีการตรวจสอบกับเกณฑ์อ้างอิงที่เหมาะสม

**วิธีการที่เสนอ:** กำหนดนิยามชั้นข้อมูลและขอบเขตข้อมูล จัดทำสัญญาข้อมูลภาพและ metadata สร้างชุดทดสอบที่แยกตาม scene/tree family ใช้ baseline ที่ทำซ้ำได้ และรายงานผลรายชั้นพร้อมกรณีงดจำแนก เนื่องจากกฎปัจจุบันห้าม human annotation/manual correction เป็น ground truth การทดสอบด้วยข้อมูลสังเคราะห์ต้องระบุชัดว่าเป็นการจำแนก appearance attributes ที่ตั้งค่าใน simulator เท่านั้น หากต้องการยืนยันระดับความแก่จริง จำเป็นต้องมีระเบียบวิธีและการอนุมัติแยกต่างหากก่อนเก็บข้อมูลอ้างอิงทางชีววิทยา

### เรื่องที่ 2 การตรวจจับและนับจำนวนผลมะพร้าวจากภาพถ่าย

**ชื่อภาษาไทย:** การพัฒนาแบบจำลองปัญญาประดิษฐ์เพื่อการตรวจจับและนับจำนวนผลมะพร้าวจากภาพถ่าย  
**English:** *Development of an Artificial Intelligence Model for Coconut Fruit Detection and Counting Using Image Analysis*

ศึกษาการตรวจจับตำแหน่งผลมะพร้าวรายผลและการประมาณจำนวนผลที่มองเห็นในภาพ ประเด็นสำคัญคือผลซ้อนทับ ผลถูกบังบางส่วน ความแตกต่างของขนาดผล แสง มุมกล้อง และฉากหลัง ต้องกำหนดชัดเจนว่าหน่วยประเมินคือภาพหรือ instance และต้องป้องกันการนับซ้ำ

**วิธีการที่เสนอ:** กำหนดเกณฑ์การนับ visible fruit, สัญญาข้อมูลภาพ, การแบ่งชุดข้อมูลตามต้น/สวน/รอบถ่ายภาพ, baseline detector, กฎจับคู่ detection กับ reference instance, IoU threshold และการคำนวณ count error ในชุดสังเคราะห์สามารถสร้างค่าจำนวนผลที่แน่นอนจาก scene graph ได้ แต่ผลดังกล่าวไม่พิสูจน์ความสามารถนับผลจริงในสวน การใช้ human-verified counts ขัดกับข้อจำกัดปัจจุบันและต้องได้รับการอนุมัติเป็นข้อยกเว้นก่อน

### เรื่องที่ 3 ระบบสนับสนุนการตัดสินใจเก็บเกี่ยวมะพร้าว

**ชื่อภาษาไทย:** การพัฒนาระบบสนับสนุนการตัดสินใจเก็บเกี่ยวมะพร้าวโดยใช้ปัญญาประดิษฐ์และข้อมูลระดับความแก่ของผล  
**English:** *Development of an AI-Based Decision Support System for Coconut Harvesting Using Fruit Maturity Information*

ศึกษาการรับข้อมูลจากแบบจำลองจำแนกและข้อมูลบริบท การตรวจสอบความครบถ้วนและความน่าเชื่อถือ การจัดลำดับความสำคัญเพื่อให้ผู้ใช้ตรวจสอบ และการบันทึกเหตุผลของคำแนะนำ ระบบต้องแยกค่าทำนายของแบบจำลองออกจากผลที่มนุษย์ยืนยัน และต้องไม่แปลงค่าความเชื่อมั่นต่ำหรือข้อมูลขาดหายให้เป็นคำแนะนำเด็ดขาด

**วิธีการที่เสนอ:** กำหนด input/output contract ที่มีรุ่น พัฒนากฎแบบโปร่งใส ทดสอบข้อมูลปกติ/ขาดหาย/ล้าสมัย/ขัดแย้ง/ความเชื่อมั่นต่ำ บันทึก provenance และ rule version และออกแบบขั้นตอน human confirmation ก่อนการตัดสินใจจริง การประเมิน usability กับผู้เข้าร่วมต้องผ่านการพิจารณาจริยธรรม/การอนุมัติที่เกี่ยวข้อง

## วิธีดำเนินการวิจัยร่วม

1. ยืนยันต้นฉบับและประวัติการพัฒนาจาก private repositories ทั้งสาม พร้อมบันทึก commit, ผู้จัดทำ และสิทธิ์
2. ตรึงคำถามวิจัยและขอบเขตที่ไม่ซ้ำกัน
3. จัดทำ data dictionary, schema, provenance, license และ SHA-256
4. สร้างข้อมูลสังเคราะห์และ ground truth จากสถานะจำลองเฉพาะสิ่งที่ simulator รู้ได้
5. แยก train/validation/test ตาม scene, tree, orchard หรือ collection family เพื่อลด leakage
6. กำหนด baseline และ metrics ก่อนการทดลอง
7. รันการทดลองและเก็บ raw predictions, configuration, software versions, seeds, logs และ hashes
8. วิเคราะห์ความผิดพลาดและกรณีไม่แน่นอน
9. ทำ clean-checkout rerun และตรวจสอบผลซ้ำ
10. ตรวจข้อจำกัดด้านข้อมูล จริยธรรม สิทธิ์ และการใช้ผลงานประกอบการประเมินตำแหน่ง

## การประเมินผล

| เรื่อง | ตัวชี้วัดที่กำหนดไว้ | ขอบเขตการตีความ |
|---|---|---|
| 1. จำแนกระดับความแก่/ลักษณะ | Precision, recall, F1 รายชั้น, macro-F1, confusion matrix, calibration, abstention, robustness, latency | เป็นผลจำแนกตามนิยาม label ที่ใช้เท่านั้น; synthetic labels ไม่ใช่ biological truth |
| 2. ตรวจจับและนับผล | Precision, recall, F1 ที่ IoU threshold ระบุชัด, average precision เมื่อเหมาะสม, MAE, count bias, duplicate/missed detection, per-condition results | นับเฉพาะผลที่มองเห็นในภาพ; ห้ามอนุมานผลที่ถูกบังหรือจำนวนทั้งต้น |
| 3. สนับสนุนการตัดสินใจ | Input validation rate, rule agreement, traceability completeness, abstention correctness, task completion/time/error, usability measures เมื่อได้รับอนุมัติ | คำแนะนำไม่ใช่ผลเก็บเกี่ยวที่ยืนยันแล้ว; ไม่อ้าง yield/labour/economic gains หากไม่ได้วัดจริง |

สำหรับทุกการทดลองต้องรายงานจำนวนตัวอย่าง วิธีแบ่งชุดข้อมูล seed รุ่นซอฟต์แวร์ เกณฑ์ตัดสิน confidence/IoU บันทึกผลดิบ ความแปรปรวน/ช่วงความเชื่อมั่น และกรณีล้มเหลว ห้ามรายงานผลเชิงตัวเลขก่อนมี log ที่ตรวจสอบได้

## การสังเคราะห์และอภิปรายผล

ทั้งสามงานเชื่อมโยงกันในระดับ workflow: งานจำแนกให้ข้อมูลลักษณะผล งานตรวจจับ/นับให้ข้อมูลตำแหน่งและจำนวนผลที่มองเห็น และระบบสนับสนุนการตัดสินใจนำข้อมูลเหล่านั้นมาจัดลำดับการตรวจสอบ อย่างไรก็ตาม การเชื่อมต่อเชิงสถาปัตยกรรมไม่ได้พิสูจน์ความถูกต้องของแบบจำลองแต่ละตัว และผลของงานหนึ่งไม่สามารถใช้แทนการประเมินอีกงานหนึ่งได้

ข้อจำกัดร่วม ได้แก่ ความไม่สอดคล้องระหว่างข้อมูลสังเคราะห์กับสวนจริง ความแปรปรวนของพันธุ์และสภาพแวดล้อม ความไม่แน่นอนของ label การบดบัง การเปลี่ยนแปลงของกล้อง และการพึ่งพาความถูกต้องของ input จากระบบต้นทาง ต้องแยกหลักฐานจำลอง หลักฐานจากข้อมูลจริง และหลักฐานการใช้ประโยชน์ออกจากกัน

## สรุป

หนังสือเล่มนี้รวบรวมผลงานเดิมสามด้าน ได้แก่ การจำแนกระดับความแก่จากภาพ การตรวจจับและนับผลมะพร้าว และระบบสนับสนุนการตัดสินใจเก็บเกี่ยว โดยกำหนดบทบาทและขอบเขตของแต่ละงานอย่างชัดเจน การพัฒนาต่อจำเป็นต้องยืนยันข้อมูลอ้างอิงที่เหมาะสม ดำเนินการทดลองจริง เก็บหลักฐานที่ทำซ้ำได้ และตรวจสอบผลการใช้ประโยชน์ก่อนสรุปประสิทธิผลหรือจัดทำฉบับยื่นประเมิน

## ข้อจำกัดและข้อเสนอแนะ

1. ต้องยืนยันว่าชั้นข้อมูลที่ใช้จำแนกสอดคล้องกับความหมายทางเกษตรที่ต้องการ
2. ต้องจัดการข้อขัดแย้งระหว่างแนวทาง expert annotation ใน README ต้นฉบับกับข้อห้าม human annotation ในกฎปัจจุบัน
3. ต้องมีหลักฐานภาคสนามแยกต่างหากหากต้องการอ้างความสามารถกับผลมะพร้าวจริง
4. ต้องทดสอบระบบสนับสนุนการตัดสินใจกับผู้ใช้และบริบทจริงภายใต้การอนุมัติ
5. ต้องตรวจหลักเกณฑ์ ก.พ./กรมวิชาการเกษตร จำนวนและประเภทผลงาน สัดส่วนผู้แต่ง และความเชื่อมโยงกับหน้าที่ราชการก่อนใช้ยื่น
6. ต้องตรวจ Q1/Q2/Q3 ตามฐานข้อมูล สาขา และปี พร้อมค่าธรรมเนียมทุกประเภทก่อนส่งบทความ

## เอกสารอ้างอิงตั้งต้น

1. Caladcad, J. A., Cabahug, S., Catamco, M. R., Villaceran, P. E., Cosgafa, L., Cabizares, K. N., Hermosilla, M., & Piedad, E. (2020). Determining Philippine coconut maturity level using machine learning algorithms based on acoustic signal. *Computers and Electronics in Agriculture, 172*, 105327. https://doi.org/10.1016/j.compag.2020.105327
2. Parvathi, S., & Tamil Selvi, S. (2021). Detection of maturity stages of coconuts in complex background using Faster R-CNN model. *Biosystems Engineering, 202*, 119–132. https://doi.org/10.1016/j.biosystemseng.2020.12.002
3. Hou, G., Chen, H., Jiang, M., & Niu, R. (2023). An overview of the application of machine vision in recognition and localization of fruit and vegetable harvesting robots. *Agriculture, 13*(9), 1814. https://doi.org/10.3390/agriculture13091814
4. Wang, X., Kang, H., Zhou, H., Au, W., & Chen, C. (2022). Geometry-aware fruit grasping estimation for robotic harvesting in apple orchards. *Computers and Electronics in Agriculture, 193*, 106716. https://doi.org/10.1016/j.compag.2022.106716
5. Zhang, K., Lammers, K., Chu, P., Li, Z., & Lu, R. (2024). An automated apple harvesting robot—from system design to field evaluation. *Journal of Field Robotics, 41*(7), 2384–2400. https://doi.org/10.1002/rob.22268
6. Department of Agriculture, Thailand. Official HR criteria and forms: https://www.doa.go.th/human/?page_id=28646
7. Office of the Civil Service Commission. Circular ว 25/2564: https://www.ocsc.go.th/?p=42871&post_type=laws

**หมายเหตุ:** รายการอ้างอิงเป็นชุดเริ่มต้นที่ตรวจ metadata เบื้องต้นแล้ว ไม่ใช่การทบทวนวรรณกรรมที่ครบถ้วน ต้องเพิ่มแหล่งปฐมภูมิที่ตรงกับแต่ละคำถามวิจัยและตรวจ DOI/ฉบับตีพิมพ์ก่อนส่ง

## แหล่งผลงานเดิม

- งานที่ 1: `Pui89/coconut-maturity-classification-research` (Private) — https://github.com/Pui89/coconut-maturity-classification-research
- งานที่ 2: `Pui89/coconut-fruit-detection-counting-research` (Private) — https://github.com/Pui89/coconut-fruit-detection-counting-research
- งานที่ 3: `Pui89/coconut-harvest-decision-support-research` (Private) — https://github.com/Pui89/coconut-harvest-decision-support-research

## สถานะเพื่อการประเมินตำแหน่ง

ต้นฉบับนี้ยังไม่ใช่หลักฐานว่าผลงานได้รับการยอมรับหรือตีพิมพ์ และไม่ได้รับประกันคุณสมบัติหรือผลการประเมินตำแหน่ง ต้องแยกงานที่ทำในหน้าที่ราชการออกจากงานอิสระ PUI89 พร้อมหลักฐานการมอบหมาย อนุมัติ สัดส่วนการมีส่วนร่วม สิทธิ์ข้อมูล และประโยชน์ต่อภารกิจที่เกิดขึ้นจริง
