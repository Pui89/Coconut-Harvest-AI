# COCONUT-PROMOTION-01 — ร่างผลงานวิจัยภาษาไทยสำหรับชุดปรับตำแหน่ง

**ชื่อเรื่องภาษาอังกฤษ:** Synthetic-Image-Based Classification of Coconut External Appearance with Deterministic Simulator-Grounded Labels  
**ชื่อเรื่องภาษาไทย:** การจำแนกลักษณะปรากฏภายนอกของมะพร้าวจากภาพสังเคราะห์ด้วยป้ายกำกับอ้างอิงจากตัวจำลองแบบกำหนดแน่นอน
**สถานะเอกสาร:** Promotion-track working draft 0.1 — นำเนื้อหาวิจัยฐานเดิมมาจัดกรอบใหม่สำหรับการประเมินผลงาน ต้องตรวจหลักฐาน บทบาทผู้จัดทำ และหลักเกณฑ์หน่วยงานก่อนใช้จริง **ยังไม่ใช่ฉบับพร้อมยื่น**


> **Promotion-track separation notice:** เอกสารนี้เป็นสำเนาพัฒนาสำหรับชุดผลงาน 3 เรื่องเพื่อประกอบการประเมินตำแหน่ง แยกจากแผนตีพิมพ์นานาชาติ PSP-C01/PSP-C02/PSP-C03 และไม่เปลี่ยนสถานะของแผนตีพิมพ์ดังกล่าว การมีร่างนี้ไม่ใช่หลักฐานว่าผู้จัดทำเป็นผู้ดำเนินการทุกขั้นตอนหรือว่าผลงานเป็นผลงานของกรมวิชาการเกษตร
>
> **Evidence boundary:** ผลตัวเลขในเอกสารเป็นผลจากข้อมูลสังเคราะห์/การจำลองตามที่ระบุ ไม่ใช่ผลภาคสนาม ไม่ใช่การทดสอบเครื่องจริง และไม่ยืนยันความสุกทางชีววิทยาหรือความปลอดภัยของเครื่องจักรจริง

## บทคัดย่อ

### ที่มาและความสำคัญ
งานด้านคอมพิวเตอร์วิทัศน์ทางการเกษตรมีข้อจำกัดจากต้นทุนการเก็บภาพและการสร้างป้ายกำกับที่สม่ำเสมอ ข้อมูลสังเคราะห์สามารถสร้างป้ายกำกับซ้ำได้จากสถานะของฉากจำลอง แต่ประโยชน์ของข้อมูลดังกล่าวขึ้นอยู่กับการกำหนดการกระจายของลักษณะภาพและการจำกัดข้อกล่าวอ้างให้อยู่ภายในขอบเขตของแบบจำลอง

### วัตถุประสงค์
งานนี้มุ่งพัฒนาชุดทดสอบที่ทำซ้ำได้สำหรับจำแนกลักษณะปรากฏของผลมะพร้าว 4 กลุ่มเชิงปฏิบัติการ จากภาพที่สร้างด้วยกระบวนการเชิงขั้นตอน โดยใช้ป้ายกำกับจาก simulator การแยกชุดข้อมูลตามกลุ่มฉาก การจัดการสถานะไม่ทราบค่า และการประเมินความทนทาน

### วิธีการ
กำหนดตัวสร้างฉากสวนมะพร้าวสังเคราะห์และรหัสลักษณะปรากฏ เก็บเวอร์ชัน generator และกฎการติดป้ายกำกับ random seed, scene-family ID, ระยะกล้อง การบดบัง แสง พิกัด และค่า hash จากนั้นสร้างภาพ RGB และ instance masks ด้วย renderer แบบกำหนดแน่นอน ประเมิน baseline จากคุณลักษณะสี/พื้นผิวและตัวจำแนกที่ทำงานบน CPU ได้ โดยแยกชุด train/validation/test ตาม scene family และประเมินการ abstain กับกรณี stress test

### ผลการศึกษา

**ผลการทดลอง 3D สังเคราะห์รอบใหม่ (seed 20261231; ยังเป็น exploratory).** สร้าง 300 scene families รวม 1,500 ฉาก แบ่ง train/validation/test แบบแยก family เป็น 1,095/190/215 ฉาก และมี held-out test 43 families (known 172 และ unknown 43 records) ปรับ OOD threshold จาก validation ทั้ง known และ unknown โดยใช้ balanced accuracy เป็นเกณฑ์ RGB moments ให้ macro-F1 สูงสุด 0.575 (ช่วง family-cluster 95% 0.494–0.658), known coverage 0.820, accepted-known accuracy 0.638, unknown rejection 0.628 และ false acceptance 0.372 การประเมินยังใช้ simulator instance mask เป็น oracle ROI และ label เป็น appearance code จาก simulator ไม่ใช่ความสุกทางชีววิทยา

### สรุป
งานนี้อาจพัฒนาเป็น benchmark ลักษณะปรากฏภายใน simulator ที่ทำซ้ำได้ หากพัฒนา generator, renderer, การป้องกันข้อมูลรั่วไหล, baseline, การทดสอบ และการทำซ้ำได้ครบถ้วน ไม่สามารถใช้ยืนยันความแก่ทางพฤกษสรีรวิทยา คุณภาพภายใน ความพร้อมเก็บเกี่ยว หรือความแม่นยำในสวนจริงได้

**คำสำคัญ:** มะพร้าว; คอมพิวเตอร์วิทัศน์ทางการเกษตร; ข้อมูลสังเคราะห์; ข้อมูลอ้างอิงความจริงแบบกำหนดแน่นอน; domain randomization; การจำแนกลักษณะปรากฏ; abstention; การทำซ้ำผลวิจัย

## 1. บทนำ

ระบบคอมพิวเตอร์วิทัศน์ทางการเกษตรต้องทำงานภายใต้สภาพแสง มุมมอง การบดบัง โครงสร้างพืช และพื้นหลังที่เปลี่ยนแปลง การสร้างชุดข้อมูลจึงมีต้นทุนสูง โดยเฉพาะเมื่อจำเป็นต้องมีป้ายกำกับระดับพิกเซลหรือระดับวัตถุ วิธีข้อมูลสังเคราะห์ช่วยสร้างป้ายกำกับจากเรขาคณิตและสถานะการเรนเดอร์ได้โดยตรง อย่างไรก็ตาม ความแตกต่างระหว่างภาพจำลองกับภาพจริงและความถูกต้องของโดเมนจำลองยังเป็นข้อจำกัดสำคัญ

งานวิจัยด้านข้อมูลสังเคราะห์ทางการเกษตรก่อนหน้าได้แสดงการสร้างแบบจำลองพืชเชิงขั้นตอนและการสร้างป้ายกำกับอัตโนมัติ เช่น งานชุดข้อมูล Capsicum ของ Barth และคณะ และงาน image-based plant phenotyping ของ Ward และ Moghadam รวมถึงงานทบทวนอย่างเป็นระบบของ Schieber และคณะ งานทบทวนอย่างเป็นระบบระบุว่าความหลากหลายของฉาก เช่น แสงและพื้นผิว เป็นปัจจัยสำคัญในการออกแบบข้อมูลสังเคราะห์ ต่อมา Moonen และคณะ (2026) รายงาน benchmark คอมพิวเตอร์วิทัศน์ทางการเกษตรหลายภารกิจ โดยใช้ข้อมูลสังเคราะห์จากกระบวนการสร้างฉากสำหรับการตรวจจับแอปเปิล การจำแนกมันฝรั่งกับหิน และการตรวจรอยแตกของแครอต พร้อมเปรียบเทียบการฝึกแบบ synthetic-only กับข้อมูลจริงและแบบผสม ผลการศึกษาพบช่องว่างระหว่างข้อมูลสังเคราะห์กับภาพจริงเมื่อฝึกด้วยข้อมูลสังเคราะห์เพียงอย่างเดียว และข้อมูลจริงจำนวนจำกัดที่ผสมกับข้อมูลสังเคราะห์ช่วยเพิ่มผลการประเมินได้ งานดังกล่าวทำให้เกณฑ์ benchmark สูงกว่าการใช้ renderer แบบ toy ที่กำหนดสีอย่างมาก เนื่องจากโครงการนี้กำหนดให้ใช้ข้อมูลสังเคราะห์เท่านั้นและไม่ใช้ human annotations หรือป้ายกำกับจากภาพจริง ข้อกล่าวอ้างจึงต้องจำกัดอยู่ภายใน simulator และ novelty ต้องมาจาก scene contract เฉพาะมะพร้าว, deterministic truth, การแยก family ของชุดประเมิน และ stress tests ที่ควบคุมได้ ไม่ใช่การอ้าง sim-to-real transfer งานเหล่านี้ชี้ให้เห็นว่าการมีป้ายกำกับจาก simulator เพียงอย่างเดียวไม่ได้ยืนยันความสมจริงหรือความสามารถในการใช้กับโลกจริง

งานที่เผยแพร่ล่าสุดยกระดับเกณฑ์ดังกล่าวเพิ่มเติม Hueller, Vecchio และ Antonelli (2026) รายงาน pipeline สร้างภาพสังเคราะห์สำหรับตรวจจับแอปเปิลด้วย Blender/Unreal และเปรียบเทียบ synthetic-only กับข้อมูลผสม โดยเน้น photorealism และการทดสอบบนโดเมนจริง โครงการนี้ไม่สามารถใช้แนวทาง validation ด้วยภาพจริง/ป้ายกำกับจากมนุษย์ภายใต้นโยบาย synthetic-only ปัจจุบันได้ ดังนั้นความแตกต่างที่ป้องกันได้ต้องเป็น benchmark ภายใน simulator ที่มี morphology มะพร้าวไม่เป็นแบบ palette อย่างง่าย ควบคุม nuisance factors แยก scene families และตรวจสอบ semantics ของ labels ได้ โดยห้ามสื่อว่าใช้ได้ข้ามโดเมนจริง

งานนี้จึงกำหนดโจทย์อย่างจำกัด คือการจำแนก “รหัสลักษณะปรากฏที่มองเห็นได้” ของผลมะพร้าวในโดเมนสังเคราะห์ที่ประกาศไว้ กลุ่ม young_green, mature_green, yellow และ brown_aging เป็นกลุ่มลักษณะปรากฏเชิงปฏิบัติการของโครงการ ไม่ใช่ระดับความแก่ทางชีววิทยาที่ผ่านการตรวจสอบ ห้ามตีความเป็นคุณภาพภายใน ความพร้อมเก็บเกี่ยว หรือผลผลิต

### 1.1 คำถามวิจัย

กระบวนการสร้างภาพสวนมะพร้าวสังเคราะห์ร่วมกับป้ายกำกับจาก simulator ที่กำหนดแน่นอน สามารถสนับสนุน benchmark ที่ทำซ้ำได้สำหรับลักษณะปรากฏ 4 กลุ่ม พร้อมวัดความไม่แน่นอน สถานะ unknown และผลกระทบจากการเปลี่ยนแปลงฉากอย่างควบคุมได้หรือไม่

### 1.2 วัตถุประสงค์

1. กำหนด data contract สำหรับระเบียนฉากมะพร้าวสังเคราะห์
2. สร้าง scene families ที่ทำซ้ำได้ พร้อม appearance codes และข้อมูลแหล่งที่มา
3. สร้างภาพ RGB และ instance masks พร้อมหลักฐานความครบถ้วนของไฟล์
4. เปรียบเทียบ baseline ที่โปร่งใสและตัวจำแนกที่ทำงานบน CPU ได้
5. ประเมินผลกับ scene families ที่ไม่อยู่ในชุดฝึกและ stress conditions
6. รายงาน abstention, failure modes, ต้นทุนคำนวณ และข้อจำกัด โดยไม่ขยายผลไปสู่ชีววิทยาหรือภาคสนาม

### 1.3 สมมติฐานที่ทดสอบ

- H1: generator ที่กำหนด seed คงที่สามารถสร้าง metadata ที่เหมือนกันทุกไบต์ภายใต้สภาพแวดล้อมซอฟต์แวร์ที่ตรึงไว้
- H2: การแบ่งชุดข้อมูลตาม scene family ให้ค่าประเมินการ generalize ภายใน simulator ที่น่าเชื่อถือกว่าการสุ่มแบ่งรายภาพ
- H3: การเปลี่ยนแสง มุมมอง ขนาด และการบดบังอย่างควบคุมส่งผลต่อสมรรถนะ และวัดแยกเป็น stress slices ได้
- H4: การ abstain แลกเปลี่ยนระหว่าง coverage กับ selective risk ซึ่งต้องวัดจริง ไม่ใช่สมมติล่วงหน้า

### 1.4 งานวิจัยที่เกี่ยวข้องและการกำหนดขอบเขต novelty

การสร้างชุดข้อมูลเกษตรสังเคราะห์และการสร้าง ground truth อัตโนมัติเป็นแนวทางที่มีงานวิจัยรองรับแล้ว Moonen et al. (2026) เปรียบเทียบข้อมูลสังเคราะห์และข้อมูลผสมจริง/สังเคราะห์ในสามงานเกษตรและรายงานช่องว่าง synthetic-to-real ส่วน Hueller et al. (2026) พัฒนาชุดข้อมูลผลไม้ด้วย Blender/Unreal และประเมิน domain generalization ขณะที่ Ushiroji และ Fujinaga (2026) เสนอการสร้างชุดข้อมูลสังเคราะห์สำหรับระบบมองเห็นของหุ่นยนต์เก็บมะเขือเทศ ดังนั้นบทความนี้ไม่อ้าง novelty จากการสร้างข้อมูลสังเคราะห์ การสร้าง label อัตโนมัติ หรือ sim-to-real แต่ตั้งสมมติฐานที่แคบกว่า คือการใช้ appearance-code contract ของมะพร้าวแบบ deterministic ร่วมกับ family-disjoint evaluation, open-set abstention และ nuisance-stratified reporting ผลนำร่องปัจจุบันยังใช้ oracle instance-mask ROI มี unknown rejection ต่ำ และ renderer ความละเอียดต่ำ จึงยังไม่ใช่ benchmark ที่ผ่านการยืนยันหรือระบบจำแนกระยะความแก่ทางการเกษตร

## 2. วัสดุและวิธีการ

### 2.1 รูปแบบและขอบเขตการศึกษา

เป็นการศึกษา benchmark เชิงคำนวณ ground truth มาจากสถานะที่เชื่อถือได้ของ simulator ไม่ใช่การตีความภาพโดยมนุษย์และไม่ใช่การวัดทางชีววิทยา ห้ามใช้ human annotation, manual label correction หรือ pseudo-label ทุกข้อสรุปต้องระบุชัดว่าเป็นหลักฐานด้าน deterministic metadata, ความสมบูรณ์ของ renderer, สมรรถนะบนภาพสังเคราะห์ หรือความถูกต้องในโลกจริง ซึ่งเป็นหลักฐานคนละระดับ

### 2.2 Data contract และการสร้างฉาก

แต่ละระเบียนควรมี schema version, source type, generator/simulator version, seed, scene ID, scene-family ID, split, object ID, appearance code/class/status, label-rule version, ตำแหน่งสามมิติ, coordinate frame, nuisance parameters และ SHA-256 digest สถานะ unknown ต้องแสดงแยกและห้ามบังคับจัดเข้า 4 คลาส

generator ปัจจุบันใช้ pseudorandom seed คงที่ และกำหนด split จาก hash ของ scene-family ID เพื่อให้ข้อมูลที่เกี่ยวข้องอยู่ในชุดเดียวกัน split auditor ตรวจ required fields, ความสอดคล้องของ class code, finite values, รหัส scene/object ซ้ำ, family isolation, deterministic split และ record hashes ทั้งหมดนี้ยังเป็นเพียงสถานะ implementation จนกว่าจะรันทดสอบและเก็บ log

### 2.3 กระบวนการเรนเดอร์

renderer ปัจจุบันสร้างภาพ RGB แบบ ASCII PPM ขนาด 64×64, depth proxy แบบ PGM และ instance mask แบบ PGM เป็นภาพฉาย orthographic 2 มิติ ใช้สีผลอย่างง่ายและเส้นใบเพื่อแสดงบริบท depth เป็นค่าคงที่ต่อผลจาก camera range ไม่ได้จำลอง perspective, camera intrinsics/extrinsics ที่สอบเทียบแล้ว, วัสดุทางกายภาพ, การบดบังใบไม้ที่สมจริง, sensor noise หรือ depth ที่ถูกต้องทางเรขาคณิต

ดังนั้น renderer ปัจจุบันเหมาะกับการทดสอบการสร้างไฟล์แบบกำหนดแน่นอน masks, manifests และความสมบูรณ์ของ pipeline เท่านั้น ยังไม่เหมาะกับการกล่าวอ้างความสมจริงของภาพมะพร้าว การวัด RGB-D ที่สอบเทียบ หรือ sim-to-real transfer การเพิ่ม renderer ที่มีความเที่ยงตรงสูงต้องผ่านการตรวจใบอนุญาตซอฟต์แวร์ แหล่งที่มาของ assets ต้นกำเนิด/การควบคุม dependency และความเป็นไปได้ในการประมวลผลในเครื่องก่อน

### 2.4 การแบ่งข้อมูลและป้องกัน leakage

หน่วยหลักในการแบ่งข้อมูลคือ scene family ไม่ใช่ภาพเดี่ยว family หนึ่งต้องอยู่ใน train, validation หรือ test เพียงชุดเดียว ต้องตรึง split manifest ก่อนเลือกโมเดล ตรวจข้อมูลซ้ำและใกล้เคียงซ้ำจาก metadata และ hash ของภาพ พร้อมกำหนด threshold ของ perceptual similarity หากใช้ ห้ามใช้ test เพื่อเลือกโมเดล ปรับ threshold หรือปรับ renderer

### 2.5 Baseline สำหรับการจำแนก

ชุดเปรียบเทียบขั้นต่ำประกอบด้วย (1) baseline สถิติสีที่อธิบายได้ (2) คุณลักษณะสีร่วมกับพื้นผิว (3) classical classifier ที่ทำงานบน CPU ได้ และ (4) compact learning model เฉพาะเมื่อเครื่องมือฟรีและทรัพยากรในเครื่องรองรับการทำซ้ำ ต้องระบุ feature, preprocessing, hyperparameters, กฎการเลือกโมเดล เวอร์ชันซอฟต์แวร์ และ compute environment

### 2.6 การจัดการ unknown และ selective prediction

ระเบียนที่มี appearance code เป็น unknown ต้องแยกออกจากการคำนวณ supervised accuracy ของ 4 คลาส และเก็บเป็นชุดประเมิน unknown/out-of-domain ต่างหาก โมเดลอาจงดทำนายเมื่อ confidence ต่ำกว่า threshold ที่กำหนดจาก validation เท่านั้น coverage คือสัดส่วนตัวอย่างที่ได้รับการทำนาย ส่วน selective risk คืออัตราความผิดพลาดในกลุ่มที่ระบบยอมทำนาย ต้องประกาศ threshold วิธี calibration และการจัดการกรณีคะแนนเท่ากันไว้ล่วงหน้า

### 2.7 ตัวชี้วัด

รายงาน precision, recall, F1 รายคลาส, macro-F1, confusion matrix, balanced accuracy, coverage, selective risk, abstention rate, จำนวนตัวอย่างแต่ละคลาส, stress-slice metrics แยกตามแสง ระยะ การบดบัง และมุมมอง, เวลา inference บน CPU, หน่วยความจำสูงสุด และขนาดโมเดล ช่วงความเชื่อมั่นหรือความแปรปรวนจากหลาย seed ต้องใช้หน่วยสุ่มตัวอย่างที่เหมาะสมคือ scene family ไม่ถือภาพที่สัมพันธ์กันใน family เดียวเป็นตัวอย่างอิสระ

### 2.8 สถิติและการทำซ้ำ

แต่ละ run ต้องบันทึก commit SHA, environment, dependency versions, seed, hash ของ split manifest, model configuration, raw predictions และ metrics ต้องทำ clean-checkout reproduction อย่างน้อยหนึ่งครั้ง การเปรียบเทียบทางสถิติต้องระบุหน่วย resampling และการจัดการ multiple comparisons ตามความเหมาะสม ต้องรายงานข้อมูลหายและ run ที่ล้มเหลว ไม่ลบออกโดยไม่มีคำอธิบาย

### 2.9 การประเมิน calibration, selective prediction และความไม่แน่นอนระดับ family

เครื่องมือประเมินเพิ่มเติมรองรับ multiclass Brier score, fixed-bin Expected Calibration Error (ECE), reliability bins และ risk–coverage curve โดยต้องบันทึกนิยาม bin, จำนวนตัวอย่างในแต่ละ bin และตัวหารของทุก metric การเลือก confidence threshold ต้องทำจาก validation set ที่ตรึงไว้เท่านั้น ห้ามเลือก threshold จาก held-out test set การประมาณช่วงความเชื่อมั่นใช้ scene family เป็นหน่วย resampling ไม่ใช่ภาพแต่ละภาพ เพื่อหลีกเลี่ยงการนับภาพที่สัมพันธ์กันเป็นตัวอย่างอิสระ

เครื่องมือเหล่านี้เป็น evaluator สำหรับ prediction records ที่ป้อนเข้า ไม่ได้หมายความว่ามีการสร้าง prediction bundle สำหรับ confirmatory benchmark แล้ว และยังไม่มี Brier/ECE หรือ confidence interval ที่รายงานจากการทดลองเต็มรูปแบบ ผล calibration ภายใน simulator ไม่ใช่หลักฐาน calibration ในสวนจริง

## 3. ผลการศึกษา

การทดลองแบบ integrated rerun ใช้ seed 20261231 สร้าง 300 scene families รวม 1,500 ฉาก แบ่ง train 1,095, validation 190 และ held-out test 215 ฉากแบบแยก family โดยมี test อิสระ 43 families (known 172 และ unknown 43 records) ใช้ 7-nearest-neighbours และ standardization จาก train เท่านั้น สำหรับแต่ละ feature ablation เลือก open-set distance threshold จาก validation ทั้ง known และ unknown โดย maximize balanced accuracy ไม่ใช้ label ของ test ในการเลือก threshold ช่วงความเชื่อมั่นใช้ family-cluster bootstrap 500 รอบ simulator instance mask ยังเป็น oracle ROI upper bound ไม่ใช่ end-to-end detector

**ตารางที่ 1 ผลการจำแนกลักษณะปรากฏและการปฏิเสธข้อมูลนอกกลุ่มในชุดทดสอบ แยกตาม feature ablation**

| Feature ablation | Known coverage | Accuracy ของ known ที่ไม่ abstain | Macro-F1 เมื่อคิด abstention (95% family CI) | Unknown rejection | Unknown false acceptance |
|---|---:|---:|---:|---:|---:|
| RGB histogram | 0.785 | 0.578 | 0.507 (0.436–0.584) | 0.651 | 0.349 |
| RGB moments | 0.820 | 0.638 | **0.575 (0.494–0.658)** | 0.628 | 0.372 |
| Combined | 0.785 | 0.622 | 0.545 (0.461–0.621) | 0.651 | 0.349 |

baseline class-prior มี accuracy 0.25 แม้ RGB moments ให้ macro-F1 สูงสุด แต่ยังยอมรับ unknown ผิด 16 จาก 43 records (false-acceptance rate 0.372) ส่วน histogram และ combined ปฏิเสธ unknown ได้ 28 จาก 43 records (0.651) แต่ macro-F1 ต่ำกว่า การปรับ calibration จาก validation จึงทำให้วิธีเลือก threshold ถูกต้องขึ้น แต่ยังไม่ได้ทำให้ open-set recognition เชื่อถือได้

สำหรับ feature ที่มี macro-F1 สูงสุด (RGB moments) ค่า macro-F1 ใน nuisance slices เท่ากับ 0.682 เมื่อแสงต่ำ, 0.530 เมื่อแสงกลาง และ 0.492 เมื่อแสงสูง ส่วน high-occlusion และ low-occlusion เท่ากับ 0.593 และ 0.541 ตามลำดับ เป็น descriptive slices จาก test set เดียวกัน ไม่ใช่ independent cohorts renderer ยังใช้แบบจำลองแสง texture และ foreground-bar occlusion ที่เรียบง่าย ไม่ใช่ natural orchard image formation ที่สอบเทียบแล้ว

![Figure 1. Macro-F1 และช่วง family-cluster ของ Paper 1](../three-volume/figures/v1_macro_f1_ci.svg)

*ภาพที่ 1. Macro-F1 เมื่อคิด abstention พร้อมช่วง family-cluster 95% จาก test 43 families*

### 3.1 การเลือก OOD threshold จาก validation เท่านั้น

การเลือก threshold ใช้ระยะของ known และ unknown ใน validation โดย maximize balanced accuracy ระหว่าง known acceptance และ unknown rejection ผล validation ได้แก่ histogram threshold 1.331 (known acceptance 0.829, unknown rejection 0.711, balanced accuracy 0.770), moments threshold 0.619 (0.868, 0.684, 0.776) และ combined threshold 1.577 (0.816, 0.711, 0.763) ค่านี้เป็น validation calibration ไม่ใช่ผล test ส่วน unknown false-acceptance rate ใน held-out test ยังคงเป็นตัวชี้วัดการ generalize ที่สำคัญ

หลักฐานปัจจุบันรองรับเพียง synthetic appearance benchmark prototype ไม่ได้ยืนยัน botanical maturity, harvest readiness, ภาพสวนธรรมชาติ, cultivar/season transfer หรือผลภาคสนาม การใช้ oracle ROI ทำให้ยังอ้าง end-to-end detection ไม่ได้ และ unknown false acceptance รวมถึง illumination sensitivity ยังสูง จึงคงสถานะ **NO-GO สำหรับส่งวารสาร**

## 4. อภิปรายผล

การทดลอง seed 20261231 มี held-out test 43 families โดย RGB moments ให้ macro-F1 0.575 (95% family-cluster interval 0.494–0.658) แต่ unknown false acceptance ยัง 0.372 และ macro-F1 ในแสงสูงเท่ากับ 0.492 การใช้ oracle ROI และ label สังเคราะห์ยังเป็นข้อจำกัดสำคัญ จึงยังไม่ใช่ตัวจำแนกที่ผ่านการยืนยัน

ผลนำร่องแสดงว่า repository สามารถสร้างระเบียนสังเคราะห์จำนวนคงที่ รักษาป้ายกำกับจาก simulator และผ่านการตรวจความสมบูรณ์ของ manifest ได้ แต่ยังไม่แสดงว่าการกระจายภาพเป็นตัวแทนสวนมะพร้าวจริง คะแนน known-class ที่สมบูรณ์แบบจึงเป็นสัญญาณว่าโจทย์จำแนกง่ายเกินไป มากกว่าจะเป็นหลักฐานว่า classifier มีสมรรถนะสูง โดยเฉพาะ renderer ที่กำหนดสีตามคลาสอาจทำให้ label แทบเท่ากับการ threshold สี จึงไม่รองรับข้อกล่าวอ้างเรื่อง visual understanding

คุณค่าทางวิธีวิจัยที่ยังควรทดสอบคือการรวมสัญญาข้อมูลลักษณะปรากฏที่มีเวอร์ชัน การแบ่งชุดข้อมูลแบบแยก scene family การจัดการ unknown อย่างชัดเจน การรายงาน calibration และการประเมิน nuisance factors แบบควบคุม ต้องเปรียบเทียบกับ pipeline ข้อมูลสังเคราะห์ทางการเกษตรที่มีอยู่ รวมถึง benchmark หลายภารกิจที่เผยแพร่ใหม่ การเพิ่ม Brier score, ECE และ risk–coverage ช่วยให้การประเมินครบขึ้น แต่ไม่ใช่ novelty ทางวิทยาศาสตร์ด้วยตัวมันเอง

การทดลองนำร่อง 800 ฉากมี known-class test เพียง 74 ตัวอย่างและ unknown 16 ตัวอย่าง จึงเล็กและง่ายเกินกว่าจะรองรับช่วงความเชื่อมั่นที่แคบหรือข้อสรุปด้าน robustness การปฏิเสธ unknown ได้ 13/16 ยังหมายความว่ามี unknown สามตัวอย่างที่ classifier ยอมรับ ต้องตรวจสอบข้อผิดพลาดเหล่านี้และห้ามซ่อนไว้ด้วยการรายงานเฉพาะ known-class accuracy ต้องตรึง test set ไว้ระหว่างพัฒนา renderer และ baseline ที่ท้าทายขึ้น

ที่สำคัญ รหัสทั้งสี่เป็นรหัสลักษณะปรากฏเชิงปฏิบัติการ ไม่ใช่ระดับความแก่ทางชีววิทยาที่ผ่านการตรวจสอบ หากไม่มี biological reference อิสระที่ได้รับอนุญาต บทความต้องไม่อนุมานความแก่ทางสรีรวิทยา คุณภาพภายใน ความพร้อมเก็บเกี่ยว ผลผลิต หรือความแม่นยำในสวนจริง ภายใต้ข้อจำกัด synthetic-only และ no-human-annotation ข้อกล่าวอ้างที่ป้องกันได้จำกัดอยู่ที่การทำซ้ำและพฤติกรรมการทำนายภายในโดเมน simulator ที่ประกาศไว้


## 5. ข้อจำกัด

implementation ปัจจุบันยังใช้ renderer 2 มิติ orthographic ความละเอียดต่ำ ไม่มีรูปร่างผลมะพร้าวสามมิติ วัสดุเชิงกายภาพ กล้องที่สอบเทียบแล้ว การบดบังใบไม้สมจริง หรือ sensor noise ที่มีแบบจำลองครบถ้วน ยังไม่มีการยืนยันการกระจายลักษณะปรากฏจากข้อมูลเชิงประจักษ์หรือ biological reference อิสระ ชุดทดสอบนำร่องมีขนาดเล็กและคะแนนที่สมบูรณ์แบบชี้ว่าโจทย์ง่ายเกินไป เครื่องมือ calibration และ cluster bootstrap ผ่านการเพิ่มใน codebase แต่ยังไม่มีรายงาน metric จาก held-out prediction bundle เต็มรูปแบบ ไม่มี baseline comparison ที่ครบ ไม่มี stress-slice analysis และไม่มี independent clean-checkout reproduction ข้อจำกัดเหล่านี้ยังไม่อนุญาตให้ส่งบทความที่อ้าง benchmark สมบูรณ์


## 6. สรุป

หลักฐานปัจจุบันรองรับได้เพียง synthetic benchmark prototype ที่ทำซ้ำได้ ไม่ใช่ benchmark วิสัยทัศน์ทางการเกษตรที่ผ่านการยืนยัน จาก 43 held-out families RGB moments ให้ macro-F1 สูงสุด 0.575 แต่ unknown false acceptance ยัง 0.372 และ macro-F1 ในแสงสูงเท่ากับ 0.492 การใช้ oracle ROI และ renderer ที่เรียบง่ายไม่รองรับข้อกล่าวอ้าง end-to-end หรือภาคสนาม งานต่อไปต้องเพิ่ม non-oracle detection baseline ความหลากหลายด้าน morphology/texture/background ปรับ open-set rejection และทำ independent reproduction

## คำประกาศ

- **ทุนวิจัย:** ผู้เขียนต้องยืนยันตามข้อเท็จจริง ห้ามอนุมานว่ามีทุนภายนอก
- **ผลประโยชน์ทับซ้อน:** รอการยืนยันจากผู้เขียน
- **จริยธรรม:** protocol เชิงคำนวณนี้ไม่ได้วางแผนใช้มนุษย์หรือสัตว์เป็น subjects แต่คำประกาศฉบับสุดท้ายต้องตรงกับงานที่ดำเนินการจริง
- **การเข้าถึงข้อมูลและโค้ด:** ต้องตรึง branch และตรวจสอบ release artifacts ก่อนส่ง
- **บทบาทผู้เขียน:** ระบุเฉพาะผู้มีส่วนร่วมจริง ห้ามแต่งบทบาท
- **การใช้ AI:** เปิดเผยตามนโยบายการเผยแพร่และการประเมินที่เกี่ยวข้องที่เลือกและการใช้งานจริง

## ปรับปรุงการทบทวนงานที่เกี่ยวข้อง — 2026-12-29

มีงานก่อนหน้าใช้ deep learning ระบุระดับความสุกของมะพร้าวแล้ว (Mandava et al., 2024) และมีงานตรวจจับกลุ่มมะพร้าวหลายประเภทภายใต้การบัง รวมถึงการรับรู้เป้าหมายในเรือนยอดเพื่อการเก็บเกี่ยว (Fu et al., 2025; Fu et al., 2026) ดังนั้นงานนี้ไม่อ้างว่าเป็นระบบแรกในการจำแนกระดับความสุก ตรวจจับมะพร้าว หรือหาจุดเก็บเกี่ยวโดยอัตโนมัติ ป้ายกำกับทั้งสี่ประเภทของงานนี้เป็นรหัสลักษณะปรากฏที่กำหนดใน simulator ไม่ใช่สถานะความสุกทางชีววิทยา contribution ที่อาจปกป้องได้จำกัดอยู่ที่ตัวสร้างข้อมูลสังเคราะห์ 3D เฉพาะมะพร้าวแบบ deterministic และ benchmark ในโดเมนสังเคราะห์ที่แยก scene families พร้อมประเมิน OOD/selective prediction และ calibration อย่างชัดเจน การใช้ instance mask จาก simulator ใน pilot เป็น oracle upper bound ไม่ใช่ตัวตรวจจับที่ใช้งานจริง และไม่มีการอ้าง sim-to-real หรือผลภาคสนาม

## เอกสารอ้างอิง

1. Barth, R., IJsselmuiden, J., Hemming, J., & van Henten, E. J. (2018). Data synthesis methods for semantic segmentation in agriculture: A Capsicum annuum dataset. *Computers and Electronics in Agriculture, 144*, 284–296. https://doi.org/10.1016/j.compag.2017.12.001
2. Ward, D., & Moghadam, P. (2020). Scalable learning for bridging the species gap in image-based plant phenotyping. *Computer Vision and Image Understanding, 197–198*, article 103009. https://doi.org/10.1016/j.cviu.2020.103009
3. Schieber, H., Demir, K. C., Kleinbeck, C., Yang, S. H., & Roth, D. (2024). Indoor Synthetic Data Generation: A Systematic Review. *Computer Vision and Image Understanding, 240*, 103907. https://doi.org/10.1016/j.cviu.2023.103907
4. Moonen, S., Jansen, W., Liao, W., Rahmani, M. H., Ahar, A., Bey-Temsamani, A., Steckel, J., & Michiels, N. (2026). Synthetic Data for Data-Efficient Agricultural Computer Vision: Three Datasets and a Multi-Task Benchmark Across Real and Simulated Domains. *AgriEngineering, 8*(10), 414. https://doi.org/10.3390/agriengineering8100414

5. Hueller, J., Vecchio, M., & Antonelli, F. (2026). Designing effective synthetic datasets for fruit detection in agriculture. *Smart Agricultural Technology, 15*, 102605. https://doi.org/10.1016/j.atech.2026.102605

6. Mandava, R. K., Mittal, H., & Hemalatha, N. (2024). Identifying the maturity level of coconuts using deep learning algorithms. *Materials Today: Proceedings, 103*, 410–414. https://doi.org/10.1016/j.matpr.2023.09.071
7. Fu, Y., Zheng, H., Wang, Z., Huang, J., & Fu, W. (2025). Detection of multi-class coconut clusters for robotic picking under occlusion conditions. *International Journal of Agricultural and Biological Engineering, 18*(1), 267–278. https://doi.org/10.25165/j.ijabe.20251801.9031

8. Ushiroji, T., & Fujinaga, T. (2026). Automatic generation of synthetic data and object detection datasets in virtual environments based on tomato-harvesting robot vision. *Smart Agricultural Technology, 14*, article 101947. https://doi.org/10.1016/j.atech.2026.101947

**หมายเหตุการตรวจอ้างอิง:** ตรวจ metadata กับหน้าผู้จัดพิมพ์/ดัชนีระหว่างจัดทำแล้ว แต่ต้องตรวจรายชื่อผู้เขียนทั้งหมด เลขหน้า/เลขบทความ สิทธิ์การเข้าถึง และรูปแบบ citation อีกครั้งก่อนส่ง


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
การทดลอง integrated ใช้ protocol matrix และ Amendment 1.1 ซึ่งกำหนด validation-only OOD threshold ก่อน fresh-seed campaign ใช้ master seed 20261231, 300 scene families, 1,500 scenes และ family-disjoint split 1,095/190/215 scenes. Threshold เลือกจาก known/unknown validation examples ด้วย balanced accuracy; ไม่ใช้ held-out test เพื่อเลือก threshold. การทดลองนี้เป็น exploratory synthetic campaign ไม่ใช่การทดลองภาคสนามหรือการยืนยันทางชีววิทยา.

## การวิเคราะห์ข้อผิดพลาดและ robustness
ข้อผิดพลาดหลักคือ unknown false acceptance 16/43 (0.372), high-illumination macro-F1 0.492 และการพึ่ง oracle instance-mask ROI. Slice ตาม illumination/occlusion เป็นการวิเคราะห์เชิงพรรณนาจาก test set เดียวกัน ไม่ใช่ independent cohorts. ต้องรักษา unknown ที่ถูกจัดผิดและกรณี abstention ไว้ใน denominator.

## ผลงานทางวิทยาศาสตร์และนัยเชิงปฏิบัติ
ส่วนสนับสนุนที่มีหลักฐานในปัจจุบันคือ pipeline สำหรับ synthetic appearance-code benchmark, family-disjoint evaluation และ selective/unknown reporting. ยังไม่ใช่ algorithm ใหม่ที่ผ่านการเปรียบเทียบกับ field datasets. นัยเชิงปฏิบัติจำกัดอยู่ที่แนวทางเตรียม/ตรวจชุดข้อมูลจำลอง; ยังไม่มีหลักฐานใช้คัดความสุกหรือเก็บเกี่ยวในสวนจริง.

## คำแถลงความพร้อมใช้ข้อมูล
มี prediction bundle และผลทดลองใน GitHub Actions artifact 18270791114 พร้อม ZIP SHA-256 ที่ระบุใน raw-artifact reanalysis report. การเปิดเผยหรือแจกจ่ายข้อมูลดิบเพิ่มเติมขึ้นกับสิทธิและการอนุญาตที่ยังต้องตรวจสอบ. ไม่มี real orchard data ในการทดลองนี้.

## คำแถลงความพร้อมใช้รหัส
source code และ protocol อยู่ใน repository branch `promotion/coconut-three-manuscripts-20270102` และต้นทางการทดลองอยู่ใน `research/three-volume/tools/`. สถานะการเผยแพร่สาธารณะ ใบอนุญาต และสิทธิของผู้ร่วมพัฒนายังต้องยืนยันก่อน release.

## ทุนวิจัย ผลประโยชน์ทับซ้อน และผู้มีส่วนร่วม
- ทุนวิจัย: [ผู้เขียนตรวจสอบและระบุจากเอกสารจริง; ห้ามสมมติว่าไม่มีทุน]
- ผลประโยชน์ทับซ้อน: [ผู้เขียนทุกคนยืนยันตามข้อเท็จจริง]
- ผู้มีส่วนร่วม: [กรอกเฉพาะบทบาทจริง สัดส่วนที่ตกลง และหลักฐาน; ให้ผู้เกี่ยวข้องรับรอง]
- การใช้ AI: มีการใช้ generative AI ช่วยงานร่าง/เรียบเรียงและสนับสนุนการวิเคราะห์/ตรวจสอบใน workflow นี้ ผู้เขียนที่เป็นมนุษย์ต้องตรวจสอบเนื้อหา ตัวเลข แหล่งอ้างอิง และรับผิดชอบฉบับสุดท้าย พร้อมปรับ disclosure ตามกฎของหน่วยงาน/วารสารที่ใช้จริง.

## ภาคผนวกและเอกสารเสริม
A. Protocol matrix และ Amendment 1.1; B. generator/renderer/label schema และ scene-family split manifest; C. raw predictions, confusion matrices และ family-cluster interval; D. source/test/environment manifests และ SHA-256; E. figures และ nuisance-slice/error analysis; F. claim-to-evidence matrix. ภาคผนวกจะถือว่าส่งครบเมื่อไฟล์ที่ระบุอยู่ใน release package พร้อม hash และตรวจสอบย้อนกลับได้.


## การทดลองเสริม: non-oracle RGB segmentation ใน 2D renderer (แยกจากผลหลัก)
เพื่อทดสอบว่าการตรวจจับวัตถุทำได้โดยไม่ป้อน instance mask ให้ตัวทำนาย ได้ทำ exploratory audit แยกบนชุด render 2D จำนวน 800 ภาพ โดยใช้ Gaussian RGB pixel model และ connected components; ใช้ mask เฉพาะ supervised training/evaluation และ inference รับ RGB เท่านั้น. แบ่งตาม family เป็น train 635 ภาพ/127 families, validation 85/17, test 80/16. เลือก likelihood-ratio threshold 8 และ minimum component area 4 pixels จาก validation.

ผล held-out test: object detection TP/FP/FN = 80/0/0; precision/recall/F1 = 1.000/1.000/1.000; pixel IoU 0.825, pixel precision 0.825, recall 1.000, F1 0.904. ผลสมบูรณ์ระดับ object แสดงว่า 2D renderer มีสีและรูปร่างที่แยกง่ายเกินไป ไม่ใช่หลักฐานว่าตัวตรวจจับทำงานได้ในสวนจริง. ผลนี้เป็น supplementary audit ของ 2D toy renderer เท่านั้น ห้ามรวมกับผลหลัก V1 3D และไม่แก้ข้อจำกัด oracle ROI ของการทดลองหลัก. ดู `NON_ORACLE_2D_RENDER_AUDIT_20270102.md` และ script ใน `tools/`.


## ภาพประกอบเสริม (Supplementary Visual Figure)

![ภาพเสริม S1 ตัวอย่างลักษณะปรากฏมะพร้าวสังเคราะห์ การกำกับป้ายกำกับจากสถานะของตัวจำลอง และการทบทวน Input–Prediction–Ground Truth ภาพผลมะพร้าวและ annotation เป็นตัวอย่างที่สร้างด้วยกระบวนการ ไม่ใช่ภาพภาคสนามหรือข้อมูลทดลองที่เก็บใหม่](../three-volume/figures/promotion_paper1_appearance_visuals.svg)

*ภาพเสริม S1 ตัวอย่างลักษณะปรากฏมะพร้าวสังเคราะห์ การกำกับป้ายกำกับจากสถานะของตัวจำลอง และการทบทวน Input–Prediction–Ground Truth ภาพผลมะพร้าวและ annotation เป็นตัวอย่างที่สร้างด้วยกระบวนการ ไม่ใช่ภาพภาคสนามหรือข้อมูลทดลองที่เก็บใหม่*

โปรดอ่านภาพนี้เป็นภาพสังเคราะห์/จำลอง/เชิงแนวคิดเท่านั้น ไม่ใช่ภาพถ่ายภาคสนามหรือหลักฐานผลการทดลองจริง
