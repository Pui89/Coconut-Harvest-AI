# Volume 1 — ร่างบทความวิจัยฉบับเต็ม (ภาษาไทย)

**ชื่อเรื่อง:** การประเมินแบบแยกกลุ่มฉากสำหรับการรู้จำลักษณะปรากฏของผลมะพร้าวจากข้อมูลสังเคราะห์พร้อมการปฏิเสธกรณีนอกขอบเขต  
**สถานะเอกสาร:** ร่างบทความ Draft C — ปรับให้ตรงกับผลนำร่องสังเคราะห์และ CI artifact ล่าสุด ผลยังเป็น exploratory; การทำซ้ำโดยอิสระและการตรวจข้อกำหนดวารสารยังไม่เสร็จ **ยังไม่อนุมัติให้ส่งวารสาร**

## บทคัดย่อ

### ที่มาและความสำคัญ
งานด้านคอมพิวเตอร์วิทัศน์ทางการเกษตรมีข้อจำกัดจากต้นทุนการเก็บภาพและการสร้างป้ายกำกับที่สม่ำเสมอ ข้อมูลสังเคราะห์สามารถสร้างป้ายกำกับซ้ำได้จากสถานะของฉากจำลอง แต่ประโยชน์ของข้อมูลดังกล่าวขึ้นอยู่กับการกำหนดการกระจายของลักษณะภาพและการจำกัดข้อกล่าวอ้างให้อยู่ภายในขอบเขตของแบบจำลอง

### วัตถุประสงค์
งานนี้มุ่งพัฒนาชุดทดสอบที่ทำซ้ำได้สำหรับจำแนกลักษณะปรากฏของผลมะพร้าว 4 กลุ่มเชิงปฏิบัติการ จากภาพที่สร้างด้วยกระบวนการเชิงขั้นตอน โดยใช้ป้ายกำกับจาก simulator การแยกชุดข้อมูลตามกลุ่มฉาก การจัดการสถานะไม่ทราบค่า และการประเมินความทนทาน

### วิธีการ
กำหนดตัวสร้างฉากสวนมะพร้าวสังเคราะห์และรหัสลักษณะปรากฏ เก็บเวอร์ชัน generator และกฎการติดป้ายกำกับ random seed, scene-family ID, ระยะกล้อง การบดบัง แสง พิกัด และค่า hash จากนั้นสร้างภาพ RGB และ instance masks ด้วย renderer แบบกำหนดแน่นอน ประเมิน baseline จากคุณลักษณะสี/พื้นผิวและตัวจำแนกที่ทำงานบน CPU ได้ โดยแยกชุด train/validation/test ตาม scene family และประเมินการ abstain กับกรณี stress test

### ผลการศึกษา

**ผลนำร่อง 3D สังเคราะห์ (ยังไม่ใช่การทดลองยืนยันผล).** สร้าง 300 scene families รวม 1,500 ฉาก 3D แบบ point-splat แบ่ง train/validation/test แบบแยก family เป็น 1,060/215/225 ฉาก และมี test อิสระ 45 families ตัวจำแนก 7-nearest-neighbour แบบ RGB histogram ให้ macro-F1 สูงสุด 0.606 (ช่วง family-cluster bootstrap 95% เท่ากับ 0.551–0.654), known-class coverage 0.889 และ accepted-known accuracy 0.644 แต่ unknown rejection มีเพียง 0.556 (false acceptance 0.444) ส่วน RGB moments และ combined ได้ macro-F1 0.569 และ 0.562 ตามลำดับ baseline class-prior มี accuracy 0.25 ผลแยกตามแสงแสดงความไวชัดเจน (histogram macro-F1 0.748 ในแสงต่ำ เทียบกับ 0.497 ในแสงสูง) การประเมินยังใช้ simulator instance mask เป็น oracle ROI และ label จาก simulator จึงไม่ยืนยันระยะความแก่ทางพฤกษศาสตร์ สมรรถนะภาคสนาม หรือ sim-to-real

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

### 2.7 การประเมิน calibration, selective prediction และความไม่แน่นอนระดับ family

เครื่องมือประเมินเพิ่มเติมรองรับ multiclass Brier score, fixed-bin Expected Calibration Error (ECE), reliability bins และ risk–coverage curve โดยต้องบันทึกนิยาม bin, จำนวนตัวอย่างในแต่ละ bin และตัวหารของทุก metric การเลือก confidence threshold ต้องทำจาก validation set ที่ตรึงไว้เท่านั้น ห้ามเลือก threshold จาก held-out test set การประมาณช่วงความเชื่อมั่นใช้ scene family เป็นหน่วย resampling ไม่ใช่ภาพแต่ละภาพ เพื่อหลีกเลี่ยงการนับภาพที่สัมพันธ์กันเป็นตัวอย่างอิสระ

เครื่องมือเหล่านี้เป็น evaluator สำหรับ prediction records ที่ป้อนเข้า ไม่ได้หมายความว่ามีการสร้าง prediction bundle สำหรับ confirmatory benchmark แล้ว และยังไม่มี Brier/ECE หรือ confidence interval ที่รายงานจากการทดลองเต็มรูปแบบ ผล calibration ภายใน simulator ไม่ใช่หลักฐาน calibration ในสวนจริง

## 3. ผลการศึกษา

การทดลองนำร่อง 3D สร้าง 300 scene families รวม 1,500 ฉาก การแบ่งแบบ deterministic family split ได้ train 1,060, validation 215 และ test 225 ฉาก โดยมี test อิสระ 45 families (known 180 records และ unknown 45 records) ตัวจำแนก 7-nearest-neighbour ใช้การปรับมาตรฐานจาก train เท่านั้น และเลือก open-set threshold จากระยะ nearest-neighbour ของ validation-known เท่านั้น ใช้ simulator instance mask เป็น oracle ROI จึงแยกการทดลองเฉพาะ feature ของ appearance ไม่ใช่ end-to-end detection ทำ family-cluster bootstrap 500 รอบ

| Feature ablation | Known coverage | Accuracy ของ known ที่ไม่ abstain | Macro-F1 เมื่อคิด abstention | ช่วง family-cluster 95% | Unknown rejection |
|---|---:|---:|---:|---:|---:|
| RGB histogram | 0.889 | 0.644 | 0.606 | 0.551–0.654 | 0.556 |
| RGB moments | 0.956 | 0.581 | 0.569 | 0.490–0.640 | 0.556 |
| Combined | 0.894 | 0.596 | 0.562 | 0.495–0.630 | 0.556 |

baseline class-prior มี accuracy 0.25 สำหรับ feature histogram ที่มี macro-F1 สูงสุด ยังมี unknown 20 จาก 45 records ที่ถูกยอมรับผิดเป็น known (false-acceptance rate 0.444) จึงยังมีข้อจำกัดด้าน open-set rejection แม้จะดีกว่า baseline class-prior สำหรับ known appearance codes

การวิเคราะห์ nuisance slices พบความไวต่อแสง สำหรับ RGB histogram ค่า macro-F1 เท่ากับ 0.748 ในแสงต่ำ, 0.572 ในแสงกลาง และ 0.497 ในแสงสูง ส่วน high-occlusion และ low-occlusion ได้ 0.597 และ 0.616 ตามลำดับ เป็น descriptive slices ของ test set เดียวกัน ไม่ใช่ independent test cohorts renderer ใช้ hue centre รายวัตถุที่ซ้อนทับกัน สุ่มแสง multiplicative texture และ foreground-bar occluder ซึ่งยังไม่ใช่แบบจำลองภาพสวนธรรมชาติที่สอบเทียบแล้ว

![Figure 1. Macro-F1 และช่วง family-cluster ของ Paper 1](../figures/v1_macro_f1_ci.svg)

*ภาพที่ 1. Macro-F1 เมื่อคิด abstention พร้อมช่วง family-cluster 95% จาก test 45 families*

### 3.x การวิเคราะห์ภายหลังจากผลทดสอบที่เก็บไว้

การวิเคราะห์ภายหลังนี้ใช้การสุ่มซ้ำแบบ cluster ระดับ scene-family จำนวน 10,000 ครั้งจาก CI artifact เดิม ไม่ได้สร้างฉากใหม่หรือชุดทดสอบอิสระเพิ่ม ผล histogram ablation มี macro-F1 เท่ากับ 0.606 (ช่วงความเชื่อมั่น 95%: 0.551–0.654), known-class coverage 0.889, accepted-known accuracy 0.644, unknown rejection 0.556 และ unknown false acceptance 0.444 เมื่อแยกตามแสง macro-F1 เท่ากับ 0.748 (0.602–0.861) ในกลุ่มแสงต่ำ และ 0.497 (0.385–0.584) ในกลุ่มแสงสูง การลด OOD threshold ที่ได้จาก validation เหลือ 0.70 เท่าของค่าเดิมเพิ่ม unknown rejection เป็น 0.644 แต่ลด known coverage เหลือ 0.806 และ macro-F1 เหลือ 0.579 ผลนี้เป็น trade-off เชิงสำรวจ ไม่ใช่ threshold ยืนยันผลที่เลือกใหม่ และไม่ยืนยันความสุกทางชีววิทยาหรือการใช้งานในสวนจริง

## 4. อภิปรายผล

ผลนำร่อง 3D ขยายเป็น test 45 families แล้ว โดย histogram macro-F1 เท่ากับ 0.606 แต่ unknown false acceptance ยังสูง 0.444 และผลในแสงสูงลดลงเหลือ 0.497 การใช้ oracle ROI และ label สังเคราะห์ยังเป็นข้อจำกัดสำคัญ จึงยังไม่ใช่ตัวจำแนกที่ผ่านการยืนยัน

ผลนำร่องแสดงว่า repository สามารถสร้างระเบียนสังเคราะห์จำนวนคงที่ รักษาป้ายกำกับจาก simulator และผ่านการตรวจความสมบูรณ์ของ manifest ได้ แต่ยังไม่แสดงว่าการกระจายภาพเป็นตัวแทนสวนมะพร้าวจริง คะแนน known-class ที่สมบูรณ์แบบจึงเป็นสัญญาณว่าโจทย์จำแนกง่ายเกินไป มากกว่าจะเป็นหลักฐานว่า classifier มีสมรรถนะสูง โดยเฉพาะ renderer ที่กำหนดสีตามคลาสอาจทำให้ label แทบเท่ากับการ threshold สี จึงไม่รองรับข้อกล่าวอ้างเรื่อง visual understanding

คุณค่าทางวิธีวิจัยที่ยังควรทดสอบคือการรวมสัญญาข้อมูลลักษณะปรากฏที่มีเวอร์ชัน การแบ่งชุดข้อมูลแบบแยก scene family การจัดการ unknown อย่างชัดเจน การรายงาน calibration และการประเมิน nuisance factors แบบควบคุม ต้องเปรียบเทียบกับ pipeline ข้อมูลสังเคราะห์ทางการเกษตรที่มีอยู่ รวมถึง benchmark หลายภารกิจที่เผยแพร่ใหม่ การเพิ่ม Brier score, ECE และ risk–coverage ช่วยให้การประเมินครบขึ้น แต่ไม่ใช่ novelty ทางวิทยาศาสตร์ด้วยตัวมันเอง

การทดลองนำร่อง 800 ฉากมี known-class test เพียง 74 ตัวอย่างและ unknown 16 ตัวอย่าง จึงเล็กและง่ายเกินกว่าจะรองรับช่วงความเชื่อมั่นที่แคบหรือข้อสรุปด้าน robustness การปฏิเสธ unknown ได้ 13/16 ยังหมายความว่ามี unknown สามตัวอย่างที่ classifier ยอมรับ ต้องตรวจสอบข้อผิดพลาดเหล่านี้และห้ามซ่อนไว้ด้วยการรายงานเฉพาะ known-class accuracy ต้องตรึง test set ไว้ระหว่างพัฒนา renderer และ baseline ที่ท้าทายขึ้น

ที่สำคัญ รหัสทั้งสี่เป็นรหัสลักษณะปรากฏเชิงปฏิบัติการ ไม่ใช่ระดับความแก่ทางชีววิทยาที่ผ่านการตรวจสอบ หากไม่มี biological reference อิสระที่ได้รับอนุญาต บทความต้องไม่อนุมานความแก่ทางสรีรวิทยา คุณภาพภายใน ความพร้อมเก็บเกี่ยว ผลผลิต หรือความแม่นยำในสวนจริง ภายใต้ข้อจำกัด synthetic-only และ no-human-annotation ข้อกล่าวอ้างที่ป้องกันได้จำกัดอยู่ที่การทำซ้ำและพฤติกรรมการทำนายภายในโดเมน simulator ที่ประกาศไว้


## 5. ข้อจำกัด

implementation ปัจจุบันยังใช้ renderer 2 มิติ orthographic ความละเอียดต่ำ ไม่มีรูปร่างผลมะพร้าวสามมิติ วัสดุเชิงกายภาพ กล้องที่สอบเทียบแล้ว การบดบังใบไม้สมจริง หรือ sensor noise ที่มีแบบจำลองครบถ้วน ยังไม่มีการยืนยันการกระจายลักษณะปรากฏจากข้อมูลเชิงประจักษ์หรือ biological reference อิสระ ชุดทดสอบนำร่องมีขนาดเล็กและคะแนนที่สมบูรณ์แบบชี้ว่าโจทย์ง่ายเกินไป เครื่องมือ calibration และ cluster bootstrap ผ่านการเพิ่มใน codebase แต่ยังไม่มีรายงาน metric จาก held-out prediction bundle เต็มรูปแบบ ไม่มี baseline comparison ที่ครบ ไม่มี stress-slice analysis และไม่มี independent clean-checkout reproduction ข้อจำกัดเหล่านี้ยังไม่อนุญาตให้ส่งบทความที่อ้าง benchmark สมบูรณ์


## 6. สรุป

หลักฐานปัจจุบันรองรับได้เพียง synthetic benchmark prototype ที่ทำซ้ำได้ ไม่ใช่ benchmark วิสัยทัศน์ทางการเกษตรที่ผ่านการยืนยัน จาก 45 held-out families histogram macro-F1 สูงสุด 0.606 แต่ unknown false acceptance ยัง 0.444 และแสงสูงทำให้ประสิทธิภาพลดลง การใช้ oracle ROI และ renderer ความละเอียดต่ำไม่รองรับข้อกล่าวอ้าง end-to-end หรือภาคสนาม งานต่อไปต้องเพิ่ม non-oracle detection baseline ความหลากหลายด้าน morphology/texture/background ปรับ open-set rejection และทำ independent reproduction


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


### การตีความหลักฐานเฉพาะหัวข้อ — C01

ตัวแปรเป้าหมายคือ appearance code ที่ simulator กำหนด ไม่ใช่ระยะความแก่ทางพฤกษศาสตร์ ชื่อคลาสทั้งสี่เป็นหมวดสี/ลักษณะปรากฏเชิงปฏิบัติการเท่านั้น ผลนำร่อง 1,500 ฉากและ 45 held-out families รองรับเพียงการวิเคราะห์การจำแนกภายใน renderer แบบ exploratory การใช้ instance-mask ROI จาก simulator เป็น oracle ทำให้การทดลองนี้ไม่ได้ประเมิน detection/localization อัตรา unknown false acceptance 0.444 และความไวต่อ illumination เป็นผลลบสำคัญ ต้องคงไว้ในบทคัดย่อ ผล และอภิปรายผล ไม่มีหลักฐานรองรับข้อกล่าวอ้างเรื่องระยะเก็บเกี่ยว คุณภาพผลผลิต ผลผลิตต่อไร่ หรือการใช้งานในสวนจริง


## การขยายกรอบวิทยาศาสตร์และระเบียบวิธี — C01

### 1.5 นิยามสิ่งที่ศึกษาและค่าประมาณเป้าหมาย

สิ่งที่วัดในงานนี้คือรหัสลักษณะปรากฏที่ simulator กำหนดให้ ไม่ใช่สถานะทางชีววิทยาที่วัดได้โดยอิสระ ค่าประมาณเป้าหมายคือสมรรถนะของโมเดลและกฎการตัดสินใจที่ระบุไว้ เมื่อประเมินกับ scene family ที่ไม่เคยใช้ฝึกและสุ่มจาก generator distribution ที่ประกาศไว้ ค่านี้ขึ้นกับ generator version, renderer, แบบจำลองกล้อง, palette ของคลาส, ช่วง nuisance factors, วิธีแบ่งข้อมูล และ protocol การประเมิน หากเปลี่ยนองค์ประกอบใดต้องกำหนด benchmark version ใหม่ ไม่ควรรวมผลเข้ากับ pilot เดิมโดยไม่แยกแยะ

คลาสที่ทราบทั้งสี่เป็นหมวดปฏิบัติการที่ไม่ซ้อนกัน ส่วน unknown หมายถึงข้อมูลที่อยู่นอกชุดคลาสที่รองรับ ไม่ใช่คลาสที่ห้าที่มีลักษณะภาพแน่นอน ระเบียนจะอยู่ในตัวหาร known-class ได้ต่อเมื่อ simulator ระบุรหัสหนึ่งในสี่คลาสอย่างชัดเจน การประเมิน unknown ต้องรายงานแยกตามชุด unknown จริง

### 1.6 ขอบเขตการวัดและความเสี่ยงจาก shortcut

Simulator ควบคุมคลาสและ nuisance variables ส่วนพิกเซลเป็นผลลัพธ์จาก renderer โมเดลอาจใช้ shortcut ที่สัมพันธ์กับ label เช่น palette, ขนาดวัตถุ รูปร่าง mask หรือ artifact ของ renderer ดังนั้นคะแนนสูงไม่ได้พิสูจน์ว่าโมเดลเรียนรู้แนวคิดทางชีววิทยา ควรมี ablation ที่แยกสีออกจาก texture เปลี่ยน texture โดยไม่เปลี่ยนคลาส และสลับ mapping ระหว่างคลาสกับ palette เพื่อวินิจฉัยการพึ่งพาสี การทดสอบเหล่านี้ใช้ตรวจ shortcut เท่านั้น ไม่ได้สร้าง biological validity

### 2.15 นิยามข้อมูลและการแบ่งชุดประเมิน

กำหนดระเบียนฉากเป็น r=(f,s,o,y,u,v) โดย f คือ scene-family ID, s คือ scene ID, o คือ object ID, y คือรหัสคลาสจาก simulator, u คือเวกเตอร์ nuisance variables และ v คือ generator/label-rule version ฟังก์ชันแบ่งข้อมูลต้องกำหนดให้ทุกระเบียนที่มี f เดียวกันอยู่ใน partition เดียวเท่านั้น ต้องตรึง family mapping ก่อนฝึก ตรวจ duplicate ทั้งระดับ metadata และไฟล์ภาพ และบันทึกเกณฑ์ near-duplicate โดยไม่ใช้ผล test ในการเลือก threshold ระเบียนที่ตัดออกต้องอยู่ใน exclusion ledger พร้อมเหตุผลและ source hash

### 2.16 การฝึกโมเดลและกฎการตัดสินใจ

ค่าการ preprocess ทั้งหมดต้อง fit จาก training เท่านั้น การเลือก hyperparameters และ abstention threshold ใช้ validation เท่านั้น ส่วน test ใช้สำหรับการเปรียบเทียบตามแผนที่กำหนดไว้ ต้องระบุ feature vector, distance metric, จำนวนเพื่อนบ้าน, scaling, tie-breaking, การจัดการ missing values และวิธีเลือก threshold ของแต่ละ baseline ผล 7-nearest-neighbour เป็นผล pilot เชิงสำรวจ ไม่ใช่โมเดลที่ดีที่สุดในทุกบริบท หากเปรียบเทียบหลายโมเดล ต้องกำหนด primary model และ primary metric ก่อนการประเมินแบบ confirmatory

### 2.17 การทดลอง robustness และการวินิจฉัยที่ต้องทำต่อ

ชุดทดลองถัดไปควรประกอบด้วย (1) feature สีอย่างเดียว, texture อย่างเดียว และแบบผสม (2) การสลับ palette ระหว่างคลาสเพื่อเปิดเผย shortcut (3) ช่วง illumination และ camera range ที่กันไว้ทดสอบ (4) การควบคุม occlusion และ scale (5) การทำซ้ำด้วย renderer seeds และ scene families (6) unknown ที่สร้างจากการผสม appearance ซึ่งไม่รองรับ และ (7) การเปรียบเทียบ oracle mask กับ ROI ที่ตรวจจับได้จริง หากมี detector การทดลองเหล่านี้เป็นเกณฑ์ที่เสนอ ยังไม่ใช่ผลที่ทำเสร็จ แต่ละรายการต้องกำหนด outcome หลักและเหตุผลด้านจำนวนตัวอย่างก่อนรัน test

### 3.1 การอ่านผล pilot และการใช้ตัวหาร

ชุด test pilot มี 225 scenes แบ่งเป็น known 180 และ unknown 45 ค่า known-class coverage, accepted-known accuracy และ unknown rejection มีตัวหารต่างกัน จึงต้องรายงานทั้ง numerator และ denominator เสมอ Macro-F1 ที่มี abstention penalty เป็น aggregate ที่โครงการกำหนดเอง ต้องแสดงสูตรคำนวณ การ bootstrap ต้องสุ่มระดับ scene family ไม่ใช่ภาพรายภาพ และระบุจำนวน resamples กับ seed ให้สอดคล้องกัน การเปลี่ยน threshold ภายหลังเป็น sensitivity analysis ไม่ใช่การแทนที่ operating point ที่รายงานครั้งแรก

### 4.1 ข้อสรุปที่หลักฐานรองรับ

ผลปัจจุบันแสดงเพียงว่า feature สีแบบง่ายสามารถแยก palette classes ที่ simulator กำหนดได้บางส่วน ภายใต้ renderer สังเคราะห์ความละเอียดต่ำและการใช้ instance-mask ROI แบบ oracle ค่า unknown rejection ที่อ่อนและความไวต่อ illumination เป็นผลสำคัญ ไม่ใช่ข้อสังเกตประกอบ งานต่อไปต้องแสดงว่า benchmark ยังมีความหมายเมื่อ shortcut จาก palette ลดลง และ morphology, occlusion และ illumination มีความท้าทายมากขึ้น ผลปัจจุบันไม่รองรับข้อกล่าวอ้างเรื่องระยะสุก เวลาเก็บเกี่ยว คุณภาพ หรือการใช้ในสวนจริง

### 5.1 ภัยคุกคามต่อความเที่ยงตรงของงาน

ความเที่ยงตรงเชิง construct จำกัดเพราะรหัส appearance ไม่ใช่สถานะพฤกษศาสตร์ที่วัดอิสระ ความเที่ยงตรงภายในขึ้นกับการแยก family, ขอบเขตการ fit preprocessing และ lineage ของ artifact ความเที่ยงตรงทางสถิติจำกัดจากจำนวน test families อิสระที่ยังน้อยและ scenes ที่สัมพันธ์กัน ส่วน external validity ยังไม่ได้ทดสอบเพราะไม่ใช้ภาพจริงหรือ field validation การทำซ้ำยังไม่สมบูรณ์จนกว่าจะเชื่อม environment, dependency versions, raw predictions, figure scripts และ checksums ของแต่ละ run

### 6.1 เกณฑ์ก่อนยกระดับเป็น confirmatory

ฉบับ confirmatory ต้องมี generator และ split manifest ที่ตรึงแล้ว การทดลองแทรกแซง class/palette การประเมิน unknown ที่เข้มขึ้น การทำซ้ำจาก clean checkout โดยอิสระ บันทึก environment และ provenance ครบถ้วน รูปที่สร้างใหม่จาก raw predictions และ analysis plan ที่กำหนดล่วงหน้า จนกว่าจะครบให้คงสถานะ exploratory working manuscript และ journal submission NO-GO


## คำประกาศ

- **ทุนวิจัย:** ผู้เขียนต้องยืนยันตามข้อเท็จจริง ห้ามอนุมานว่ามีทุนภายนอก
- **ผลประโยชน์ทับซ้อน:** รอการยืนยันจากผู้เขียน
- **จริยธรรม:** protocol เชิงคำนวณนี้ไม่ได้วางแผนใช้มนุษย์หรือสัตว์เป็น subjects แต่คำประกาศฉบับสุดท้ายต้องตรงกับงานที่ดำเนินการจริง
- **การเข้าถึงข้อมูลและโค้ด:** ต้องตรึง branch และตรวจสอบ release artifacts ก่อนส่ง
- **บทบาทผู้เขียน:** ระบุเฉพาะผู้มีส่วนร่วมจริง ห้ามแต่งบทบาท
- **การใช้ AI:** เปิดเผยตามนโยบายวารสารที่เลือกและการใช้งานจริง

## ปรับปรุงการทบทวนงานที่เกี่ยวข้อง — 2026-12-29

มีงานก่อนหน้าใช้ deep learning ระบุระดับความสุกของมะพร้าวแล้ว (Mandava et al., 2024) และมีงานตรวจจับกลุ่มมะพร้าวหลายประเภทภายใต้การบัง รวมถึงการรับรู้เป้าหมายในเรือนยอดเพื่อการเก็บเกี่ยว (Fu et al., 2025; Fu et al., 2026) ดังนั้นงานนี้ไม่อ้างว่าเป็นระบบแรกในการจำแนกระดับความสุก ตรวจจับมะพร้าว หรือหาจุดเก็บเกี่ยวโดยอัตโนมัติ ป้ายกำกับทั้งสี่ประเภทของงานนี้เป็นรหัสลักษณะปรากฏที่กำหนดใน simulator ไม่ใช่สถานะความสุกทางชีววิทยา contribution ที่อาจปกป้องได้จำกัดอยู่ที่ตัวสร้างข้อมูลสังเคราะห์ 3D เฉพาะมะพร้าวแบบ deterministic และ benchmark ในโดเมนสังเคราะห์ที่แยก scene families พร้อมประเมิน OOD/selective prediction และ calibration อย่างชัดเจน การใช้ instance mask จาก simulator ใน pilot เป็น oracle upper bound ไม่ใช่ตัวตรวจจับที่ใช้งานจริง และไม่มีการอ้าง sim-to-real หรือผลภาคสนาม

## เอกสารอ้างอิง

1. Barth, R., IJsselmuiden, J., Hemming, J., & van Henten, E. J. (2018). Data synthesis methods for semantic segmentation in agriculture: A Capsicum annuum dataset. *Computers and Electronics in Agriculture, 144*, 284–296. https://doi.org/10.1016/j.compag.2017.12.001
2. Ward, D., & Moghadam, P. (2020). Scalable learning for bridging the species gap in image-based plant phenotyping. *Computer Vision and Image Understanding*. https://doi.org/10.1016/j.cviu.2020.103009
3. Schieber, H., Demir, K. C., Kleinbeck, C., Yang, S. H., & Roth, D. (2024). Indoor Synthetic Data Generation: A Systematic Review. *Computer Vision and Image Understanding, 240*, 103907. https://doi.org/10.1016/j.cviu.2023.103907
4. Moonen, S., Jansen, W., Liao, W., Rahmani, M. H., Ahar, A., Bey-Temsamani, A., Steckel, J., & Michiels, N. (2026). Synthetic Data for Data-Efficient Agricultural Computer Vision: Three Datasets and a Multi-Task Benchmark Across Real and Simulated Domains. *AgriEngineering, 8*(10), 414. https://doi.org/10.3390/agriengineering8100414

5. Hueller, J., Vecchio, M., & Antonelli, F. (2026). Designing effective synthetic datasets for fruit detection in agriculture. *Smart Agricultural Technology, 15*, 102605. https://doi.org/10.1016/j.atech.2026.102605

6. Mandava, R. K., Mittal, H., & Hemalatha, N. (2024). Identifying the maturity level of coconuts using deep learning algorithms. *Materials Today: Proceedings, 103*, 410–414. https://doi.org/10.1016/j.matpr.2023.09.071
7. Fu, Y., Zheng, H., Wang, Z., Huang, J., & Fu, W. (2025). Detection of multi-class coconut clusters for robotic picking under occlusion conditions. *International Journal of Agricultural and Biological Engineering, 18*(1), 267–278. https://doi.org/10.25165/j.ijabe.20251801.9031

8. Ushiroji, T., & Fujinaga, T. (2026). Automatic generation of synthetic data and object detection datasets in virtual environments based on tomato-harvesting robot vision. *Smart Agricultural Technology, 14*, article 101947. https://doi.org/10.1016/j.atech.2026.101947

**หมายเหตุการตรวจอ้างอิง:** ตรวจ metadata กับหน้าผู้จัดพิมพ์/ดัชนีระหว่างจัดทำแล้ว แต่ต้องตรวจรายชื่อผู้เขียนทั้งหมด เลขหน้า/เลขบทความ สิทธิ์การเข้าถึง และรูปแบบ citation อีกครั้งก่อนส่ง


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
