# การจำแนกลักษณะปรากฏของมะพร้าวจากภาพสังเคราะห์

**ชื่อเรื่อง:** การจำแนกลักษณะปรากฏของมะพร้าวจากภาพสังเคราะห์  
**ผู้เขียน:** Nuanmanee Phromnil; Olarik Surinta  
**สังกัด, ORCID และผู้ประสานงานบทความ:** [รอยืนยันจากผู้เขียน]  
**สถานะเอกสาร:** ร่างบทความ Draft C — ปรับให้ตรงกับผลนำร่องสังเคราะห์และ CI artifact ล่าสุด ผลยังเป็น exploratory; การทำซ้ำโดยอิสระและการตรวจข้อกำหนดวารสารยังไม่เสร็จ **ยังไม่อนุมัติให้ส่งวารสาร**

## บทคัดย่อ

### ที่มาและความสำคัญ
ภาพสังเคราะห์ช่วยสร้าง ground truth ที่ทำซ้ำได้ แต่คะแนนจำแนกที่ดีใน renderer อาจเกิดจาก shortcut ของสีที่ผูกกับ class แทนการเรียนรู้ลักษณะปรากฏที่ทนทาน โดยเฉพาะเมื่อ label เป็นรหัสเชิงปฏิบัติการจาก simulator ไม่ใช่สถานะทางชีววิทยาที่ตรวจสอบอิสระ

### วัตถุประสงค์
ประเมินการจำแนกแบบ family-disjoint และ open-set พร้อมทดสอบ counterfactual ที่ตัดความสัมพันธ์ระหว่าง hue กับ class

### วิธีการ
สร้างฉาก 3D point-splat ความละเอียดต่ำ 1,500 ฉากจาก 300 scene families ใน seed หลัก ประเมิน RGB histogram, RGB moments และ combined features ด้วย 7-nearest-neighbour และแบ่งข้อมูลตาม family เลือก open-set threshold จาก validation ทั้ง known และ unknown ด้วย balanced accuracy จากนั้นทำ paired label-independent palette counterfactual ด้วย seed, scene families และ split เดียวกัน และทำซ้ำอีกสอง seed โดยใช้ 180 families ต่อ seed ใช้ simulator instance mask เป็น oracle ROI จึงไม่ใช่ end-to-end detection

### ผลการศึกษา
ใน seed หลัก histogram macro-F1 เท่ากับ 0.507 เมื่อใช้ palette ที่ hue ผูกกับ class และลดเหลือ 0.140 เมื่อทำให้ hue เป็นอิสระจาก class อีกสอง paired seeds ได้ 0.619 เทียบกับ 0.209 และ 0.663 เทียบกับ 0.247 ช่วง paired family-cluster bootstrap 95% ของผลต่าง macro-F1 เป็นบวกทั้งสาม seed (0.270–0.466, 0.285–0.523 และ 0.303–0.526) RGB moments ให้ macro-F1 สูงสุด 0.575 ใน seed หลักภายใต้ palette เดิม แต่ทุก feature mode ลดลงมากเมื่อทำ counterfactual

### สรุป
ผลแสดงการพึ่งพา hue prior ที่ผูกกับ class และข้อจำกัดด้าน open-set อย่างชัดเจน ยังไม่ยืนยันการจำแนกลักษณะปรากฏที่ robust การจำแนกความสุกทางชีววิทยา หรือการใช้งานภาคสนาม

**คำสำคัญ:** มะพร้าว; computer vision เกษตร; ข้อมูลสังเคราะห์; ground truth จาก simulator; palette shortcut; open-set recognition; family-disjoint evaluation; reproducibility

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

### การทบทวนงานที่เกี่ยวข้องเพิ่มเติม

มีงานก่อนหน้าใช้ deep learning ระบุระดับความสุกของมะพร้าวแล้ว (Mandava et al., 2024) และมีงานตรวจจับกลุ่มมะพร้าวหลายประเภทภายใต้การบัง รวมถึงการรับรู้เป้าหมายในเรือนยอดเพื่อการเก็บเกี่ยว (Fu et al., 2025; Fu et al., 2026) ดังนั้นงานนี้ไม่อ้างว่าเป็นระบบแรกในการจำแนกระดับความสุก ตรวจจับมะพร้าว หรือหาจุดเก็บเกี่ยวโดยอัตโนมัติ ป้ายกำกับทั้งสี่ประเภทของงานนี้เป็นรหัสลักษณะปรากฏที่กำหนดใน simulator ไม่ใช่สถานะความสุกทางชีววิทยา contribution ที่อาจปกป้องได้จำกัดอยู่ที่ตัวสร้างข้อมูลสังเคราะห์ 3D เฉพาะมะพร้าวแบบ deterministic และ benchmark ในโดเมนสังเคราะห์ที่แยก scene families พร้อมประเมิน OOD/selective prediction และ calibration อย่างชัดเจน การใช้ instance mask จาก simulator ใน pilot เป็น oracle upper bound ไม่ใช่ตัวตรวจจับที่ใช้งานจริง และไม่มีการอ้าง sim-to-real หรือผลภาคสนาม


## 2. วัสดุและวิธีการ

### 2.1 รูปแบบการศึกษาและขอบเขตของหลักฐาน

การศึกษานี้เป็น benchmark เชิงคำนวณที่ใช้ข้อมูลสังเคราะห์เท่านั้น หน่วยที่ใช้แบ่งข้อมูลและสุ่มตัวอย่างเพื่อประเมินความไม่แน่นอนคือ scene family สถานะของ simulator เป็นแหล่งกำหนดรหัสลักษณะปรากฏอ้างอิง ไม่มีการใช้การติดป้ายกำกับโดยมนุษย์ การแก้ป้ายกำกับด้วยมือ pseudo-label การทดสอบทางชีววิทยา หรือภาพจากสวนจริง รหัสของ simulator มีห้าประเภท ได้แก่ รหัสลักษณะปรากฏเชิงปฏิบัติการที่ทราบค่า 4 ประเภท (young_green, mature_green, yellow และ brown_aging) และรหัส unknown อีก 1 ประเภท ป้ายกำกับเหล่านี้อธิบายชุดสีที่ renderer กำหนด ไม่ใช่ระดับความแก่ทางสรีรวิทยา คุณภาพภายใน หรือความพร้อมเก็บเกี่ยว

การทดลองหลักเปรียบเทียบ feature representations 3 รูปแบบภายใต้ generator seed 20261231 และการแบ่งข้อมูลแบบแยก family ส่วนการทดลอง palette-independence ใช้การทดลองแบบ paired เพิ่มอีกสอง seed คือ 20261232 และ 20261233 โดย seed หลักสร้าง 300 families และ seed เพิ่มเติมสร้าง 180 families ต่อ seed การศึกษานี้ไม่ได้ประเมินตัวตรวจจับวัตถุ โดยใช้ instance mask จาก simulator เป็น oracle fruit ROI สำหรับดึงพิกเซล ดังนั้นค่าประมาณทั้งหมดตั้งอยู่บนเงื่อนไขว่ามีการแยกบริเวณผลมะพร้าวเป้าหมายได้แล้ว มีการพัฒนา class-agnostic RGB-D proposal baseline แยกจาก classifier ที่ใช้ oracle ROI และปรับการให้คะแนน detector เป็น exact maximum-cardinality one-to-one IoU assignment โดยใช้ผลรวม IoU สูงสุดเป็นเกณฑ์ตัดสินเมื่อจำนวนคู่เท่ากัน แทน greedy highest-IoU matching เส้นทาง inference ของ detector ใช้เฉพาะ RGB และ depth ส่วน simulator boxes ใช้หลัง inference เพื่อประเมินผลเท่านั้น การแก้ไขนี้เป็นการเปลี่ยนโค้ด ยังไม่อ้างผล detector ใหม่จนกว่าจะ rerun benchmark และตรวจ raw outputs แล้ว เพิ่ม multi-seed runner สำหรับ detector-only โดยกำหนด seed ล่วงหน้า 5 ค่า (20270111–20270115), 200 scene families ต่อ seed และ family-cluster bootstrap 1,000 รอบต่อ seed โดยไม่รัน oracle-ROI classifier เก็บ locked-test metrics และ confidence intervals แยกตาม seed และรายงาน pooled counts ในเชิงพรรณนาโดยไม่สร้าง pooled confidence interval ตัว runner ถูก implement แล้วแต่ยังไม่ได้ execute จึงยังไม่อ้างผล detector ใหม่ 


งานนี้กำหนดขอบเขตเป็นการวิจัยและพัฒนาซอฟต์แวร์ ได้แก่ การสร้างภาพสังเคราะห์ การประมวลผลภาพคอมพิวเตอร์ การสกัดคุณลักษณะ การจำแนก การตัดสินใจแบบ open-set การประเมินตัวตรวจจับแบบ non-oracle การวิเคราะห์ทางสถิติ และการทำซ้ำผลการทดลอง การออกแบบผลิตภัณฑ์เชิงกล วิศวกรรมโรงงาน การเชื่อมต่อหุ่นยนต์จริง และการรับรองภาคสนามอยู่นอกขอบเขตงานวิจัยนี้ การไม่มีงานส่วนดังกล่าวจึงไม่ใช่เงื่อนไขกีดกันการศึกษาวิธีการด้านซอฟต์แวร์ โดยข้อสรุปทั้งหมดจำกัดอยู่ภายใต้ตัวสร้างข้อมูลสังเคราะห์และเงื่อนไขการประเมินที่ระบุไว้

### 2.2 การสร้าง scene family

benchmark สร้าง 300 scene families ครอบคลุม 5 scenes ต่อ family รวมทั้งสิ้น 1,500 scenes แต่ละฉากมีผลมะพร้าวที่สร้างด้วยกระบวนการเชิงขั้นตอนหนึ่งผลและบริบทสวนจำลอง รหัส scene และ family เป็นสตริง deterministic ที่คำนวณจาก master seed และ family index ตัวสร้างเลขสุ่มแบบ pseudorandom ที่กำหนดไว้ควบคุมขนาด ตำแหน่ง ทิศทาง เฉดสีประจำคลาส และ nuisance parameters ของผล

ภาพ raster มีขนาด 80 × 60 pixels โดยใช้พารามิเตอร์ pinhole projection คือ fx = fy = 72 pixels, cx = 39.5 pixels และ cy = 29.5 pixels กำหนดพิกัดกล้องเป็น x ไปทางขวา, y ลงด้านล่าง และ z ไปข้างหน้า โดยระยะทางใช้หน่วยเมตร ระยะอ้างอิงของลำต้นเท่ากับ 5.0 m จุดศูนย์กลางผลสุ่มในช่วง x ∈ [−0.22, 0.22] m, y ∈ [−0.16, 0.16] m และ z ∈ [3.2, 4.2] m รัศมีผลทั้งสามแกนสุ่มอย่างอิสระในช่วง [0.18, 0.29] m, [0.22, 0.34] m และ [0.17, 0.27] m ตามลำดับ ส่วน orientation สุ่มภายในขอบเขต Euler angles ที่กำหนด

renderer เพิ่ม `palette_mode=label_independent` เพื่อสุ่ม hue centre แยกจาก appearance code โดยคงเส้นทาง geometry ของฉาก และเพิ่ม regression test เปรียบเทียบฉากผลเดี่ยวที่ต่าง label ภายใต้โหมดนี้ การเพิ่มดังกล่าวเป็น implementation-level counterfactual control; ผล intervention สาม seed ที่รายงานยังคงเป็นผลจาก campaign เดิม ไม่ได้อ้างย้อนหลังว่าเกิดจาก renderer option ใหม่นี้ พื้นผิวผลแต่ละผลแทนด้วยจุดตัวอย่าง Fibonacci-sphere ประมาณ 420 จุดที่กระจายค่อนข้างสม่ำเสมอ จากนั้นแปลงตาม orientation และฉายผ่าน pinhole model ใช้ z-buffer เลือกจุดที่มองเห็นได้ในแต่ละ pixel ลักษณะสีของคลาสเข้ารหัสด้วย hue centre ประจำคลาส ร่วมกับการสุ่ม hue, saturation, value และความแปรผันรายจุดภายในขอบเขตที่กำหนด ฉากมีลำต้นเชิงขั้นตอนและโครงสร้างบริบทคล้ายทางใบ 7 โครงสร้าง renderer นี้เป็น low-fidelity point-splat renderer ไม่ใช่ physically based renderer หรือแบบจำลองกล้องที่ผ่านการสอบเทียบ

### 2.3 การเรนเดอร์ nuisance

หลังการเรนเดอร์เรขาคณิต ขั้นตอน nuisance แบบ deterministic ใช้แสงที่เปลี่ยนแปลงเชิงพื้นที่ ความแปรผันของ texture แบบคูณ และแถบ foreground occlusion โดยสุ่ม illumination level ในช่วง [0.20, 1.00], requested occlusion fraction ในช่วง [0, 0.24] และ texture strength ในช่วง [0.02, 0.20] ขั้นตอน nuisance ใช้ seed แบบ deterministic เฉพาะฉาก แถบ foreground จะเปลี่ยน RGB, depth และ instance buffers จึงสามารถบังพิกเซลของผลที่มองเห็นได้จริง ไม่ใช่เพียงวางสีทับพิกเซล พารามิเตอร์เหล่านี้เป็นการรบกวนสังเคราะห์ที่ควบคุมได้ ไม่ใช่การแจกแจงที่สอบเทียบจากแสง ใบไม้ หรือ noise ของกล้องในสวนจริง

### 2.4 การแบ่งข้อมูลและการควบคุม data leakage

กำหนด scene families ด้วยฟังก์ชัน SHA-256 bucket แบบ deterministic: buckets 0–69 สำหรับ training, 70–84 สำหรับ validation และ 85–99 สำหรับ test ฉากทั้งหมดที่อยู่ใน family เดียวกันถูกเก็บไว้ใน partition เดียวกัน ผลการแบ่งข้อมูลคือ training 1,060 scenes, validation 215 scenes และ test 225 scenes โดยมี test families ที่ไม่เคยเห็น 45 families ชุด test ประกอบด้วย known records 180 รายการและ unknown records 45 รายการ ฟังก์ชันแบ่งข้อมูลถูกใช้ก่อนการ fit คุณลักษณะ การแยกในระดับ family ช่วยป้องกัน scene leakage ภายใน family แต่ไม่ได้พิสูจน์ว่าไม่มี generator shortcut ทุกชนิด

### 2.5 การสกัดคุณลักษณะและการจำแนก

สำหรับแต่ละฉาก ดึงค่า RGB เฉพาะพิกเซลที่ simulator instance identifier ตรงกับ target fruit identifier โดยใช้ oracle mask เพื่อกำหนด ROI เท่านั้น เปรียบเทียบ feature modes 3 แบบ ได้แก่

1. **RGB histogram:** 8 normalized bins ต่อ channel รวม 24 features
2. **RGB moments:** ค่าเฉลี่ยและส่วนเบี่ยงเบนมาตรฐานของแต่ละ channel รวม 6 features
3. **Combined:** นำ histogram 24 features มาต่อกับ moment 6 features

standardization ของแต่ละ feature ใช้ mean และ standard deviation จาก training set เท่านั้น แล้วใช้ transform เดียวกันกับ validation และ test การจำแนกใช้ Euclidean 7-nearest-neighbour voting กรณีคะแนนเสมอกันตัดสินแบบ deterministic ตามลำดับ known classes ที่ประกาศไว้ ค่าอ้างอิง class-prior accuracy คำนวณจากความถี่คลาสใน training set

### 2.6 การ abstain สำหรับ open-set

ใช้ 4 known classes สำหรับ nearest-neighbour voting แบบ supervised ส่วน unknown records เก็บไว้เฉพาะการประเมิน open-set และไม่ได้ใช้เป็นคลาส supervised ลำดับที่ห้า สำหรับ validation records คำนวณระยะถึง training neighbour ที่ใกล้ที่สุด โดย validation มีทั้ง known และ unknown labels ประเมิน candidate thresholds ด้วย balanced accuracy ซึ่งนิยามเป็นค่าเฉลี่ยของ known acceptance rate และ unknown rejection rate หากคะแนนเสมอกันเลือก threshold ที่ให้ known acceptance สูงกว่า และหากยังเสมอเลือก threshold ที่เล็กกว่า ตรึง threshold แยกตาม feature mode ก่อนให้คะแนน test และไม่เลือก threshold จากผล test

known coverage คือสัดส่วน known test records ที่ได้รับการทำนายเป็น known class; accepted-known accuracy คือสัดส่วนการทำนายถูกต้องในกลุ่ม known records ที่ไม่ถูก abstain; macro-F1 คำนวณจาก 4 known classes และนับการ abstain ใน known records เป็น false negatives; unknown rejection คือสัดส่วน unknown test records ที่ถูก reject ส่วน unknown false acceptance เป็นค่าตรงข้ามของ unknown rejection

### 2.7 การประเมินและการวิเคราะห์ทางสถิติ

ตัวชี้วัดหลักคือ four-class macro-F1 ที่ลงโทษการ abstain ตัวชี้วัดรอง ได้แก่ known coverage, accepted-known accuracy, unknown rejection และ unknown false-acceptance rate คำนวณ nuisance-slice metrics สำหรับแสงระดับต่ำ กลาง และสูง รวมถึง occlusion ระดับต่ำ/สูง โดยใช้ held-out test set เดียวกัน กลุ่มย่อยเหล่านี้เป็นข้อมูลเชิงพรรณนา ไม่ใช่ cohorts อิสระ

การวิเคราะห์ feature ablation ของ seed หลักใช้ scene-family bootstrap 500 replicates สำหรับ paired histogram palette intervention จับคู่ retained predictions จากทั้งสองเงื่อนไขด้วย scene ID และ family ID แล้ววิเคราะห์ด้วย paired family-cluster bootstrap 10,000 replicates (seed 20261236) การทดลองเพิ่มอีกสอง seed ถือเป็น paired replications แยกกัน และรายงานเชิงพรรณนา ไม่รวมเสมือนเป็น test set อิสระชุดเดียว สุ่ม family แบบ replacement ไม่ใช่สุ่ม scenes แยกกัน การวิเคราะห์ threshold sensitivity ภายหลังรายงานเป็น exploratory operating-point trade-off และไม่แทนที่ threshold ที่เลือกจาก validation ไม่มีการทดลอง confirmatory แบบหลาย seeds

### 2.8 การทำซ้ำและการนำไปใช้

การ implement ใช้ Python ที่พึ่งพา dependency น้อย พร้อม deterministic pseudorandom seeds, explicit feature extraction และ experiment outputs ที่ serialize ได้ โมดูลต้นทางที่เกี่ยวข้อง ได้แก่ 3D scene renderer, nuisance renderer, benchmark runner และ family-cluster bootstrap utility ภายใน `research/three-volume/tools/` หลักฐาน CI ของการทดลองย้อนหลังระบุไว้ในทะเบียนหลักฐานและ repository audit ส่วน hardware ของ runner, operating-system image, runtime/package versions และ provenance ต่อ run แบบครบถ้วนยังไม่ได้ตรวจยืนยันใน manuscript package และห้ามอนุมานจาก laptop ของผู้พัฒนา การทำซ้ำโดยบุคคลหรือสภาพแวดล้อมอิสระจาก clean checkout ยังอยู่ระหว่างดำเนินการ

**หลักฐานการรันที่เก็บถาวร:** [Coconut Research CI run 52487767811](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52487767811), source commit `3ef88522eac78d930a4249b40dbca12c0812e819`; evidence artifact [18129828513](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52487767811/artifacts/18129828513), SHA-256 `c4a25f6eb7a662ce8ae9bc6051acdd6584481faba34e74dbd96f1c025330d2f3` หลักฐานนี้เป็นการรัน synthetic research ในอดีตที่สำเร็จ ไม่ใช่การรันซ้ำบน documentation branch ปัจจุบัน และไม่ใช่ independent reproduction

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
| Figures 1–6 และ Figure 7 | กราฟผลเชิงปริมาณและภาพสังเคราะห์ประกอบ | กราฟ 1 มี raw-output lineage/checksum; Figure 7 มี generator/seed/hash แยกและไม่ใช่ภาพ benchmark ดิบ |
| ตารางผลทดลอง | ตัวเลขในส่วนผลการศึกษา | ตรวจทุกค่ากับ raw outputs, ตัวหาร และ analysis scripts |
| แผนภาพ workflow/architecture | แผนภาพแนวคิด หากมี | ระบุว่าเป็นแผนภาพการออกแบบ ไม่ใช่ผลทดลอง |
| Figure 7 | `v1_synthetic_scene_and_mask.svg` | SVG สังเคราะห์จาก generator v1.0.0, seed 20261231; เป็นภาพอธิบาย ไม่ใช่ผลทดลองเพิ่ม |

รูปเชิงปริมาณ Figure 1 มีทะเบียน raw-output lineage และ checksum แยกไว้แล้ว ส่วน Figure 7 เป็น SVG ภาพประกอบสังเคราะห์จาก `tools/generate_synthetic_science_figures.py` ไม่ใช่ภาพ benchmark ดิบหรือหลักฐานการทดลองเพิ่มเติม

### 2.14 เอกสารเสริมและชุดหลักฐานทำซ้ำ

เอกสารเสริมที่ต้องจัดเตรียม ได้แก่ (S1) dataset schema/data dictionary (S2) generator และ label-rule specification (S3) frozen split manifest และ hashes (S4) software/dependency พร้อม license/provenance manifest (S5) hardware/runner environment report ต่อ run (S6) commands/configurations/seeds (S7) raw predictions หรือ event logs (S8) metric/statistical analysis scripts (S9) figure-generation scripts และ checksums และ (S10) CI logs กับ artifact index รายการที่ยังไม่มีจริงต้องระบุ NOT RUN หรือ NOT VERIFIED ห้ามเขียนเสมือนแนบไว้แล้ว


## 3. ผลการศึกษา

การทดลอง paired หลักสร้าง 300 scene families รวม 1,500 ฉาก การแบ่งแบบ deterministic ได้ train 1,060, validation 215 และ test 225 ฉาก มี held-out test 43 families (known 180 และ unknown 45 records) เลือก threshold จาก validation ทั้ง known และ unknown ด้วย balanced accuracy โดยไม่ใช้ test set ระหว่างเลือกค่า simulator instance mask ยังคงเป็น oracle ROI

**ตารางที่ 1 ผลการจำแนกใน seed หลัก แยกตาม feature ablation (class-correlated palette)**

| Feature ablation | Known coverage | Accuracy ของ known ที่ไม่ abstain | Macro-F1 เมื่อคิด abstention | ช่วง family-cluster 95% | Unknown rejection |
|---|---:|---:|---:|---:|---:|
| RGB histogram | 0.785 | 0.578 | 0.507 | 0.436–0.584 | 0.651 |
| RGB moments | 0.820 | 0.638 | 0.575 | 0.494–0.658 | 0.628 |
| Combined | 0.785 | 0.622 | 0.545 | 0.461–0.621 | 0.651 |

baseline class-prior มี accuracy 0.25 สำหรับ histogram มี unknown 15 จาก 43 records ที่ถูกยอมรับผิดเป็น known (false-acceptance rate 0.349) histogram macro-F1 ในกลุ่มแสงต่ำ กลาง และสูงเท่ากับ 0.626, 0.515 และ 0.305 ตามลำดับ ส่วน high-occlusion และ low-occlusion ได้ 0.533 และ 0.458 เป็น descriptive slices ของ held-out partition เดียวกัน

![Figure 1. Macro-F1 และช่วง family-cluster ของ Paper 1](../figures/v1_macro_f1_ci.svg)

*ภาพที่ 1. ผลต่าง paired histogram macro-F1 ระหว่าง palette ที่ hue ผูกกับ class และ label-independent palette ในสาม seeds พร้อมช่วง family-cluster 95%*

![Figure 7. ภาพสังเคราะห์รหัสลักษณะปรากฏของมะพร้าวและ instance mask](../figures/v1_synthetic_scene_and_mask.svg)

*ภาพที่ 7 ตัวอย่าง ellipsoid ที่สร้างจาก geometry แบบกำหนดแน่นอนสำหรับ appearance codes สี่ประเภทและแนวคิด simulator instance mask เป็นภาพประกอบสังเคราะห์ ไม่ใช่ภาพ RGB ดิบจาก benchmark และ mask เป็น oracle illustration ไม่ใช่ผลการตรวจจับ end-to-end*

### 3.1 Paired palette-independence counterfactual สาม seed

เงื่อนไข label-independent ใช้ scene family IDs, labels, split, renderer geometry และ nuisance settings เดียวกันในแต่ละ seed แต่สุ่ม hue centre โดยไม่ขึ้นกับ appearance label seed หลักใช้ 300 families ส่วนอีกสอง seed ใช้ 180 families ต่อ seed ประเมิน histogram feature บน test scene records เดียวกันในแต่ละคู่

| Seed | Generated families | Held-out test families | Macro-F1 palette ผูกกับ class | Macro-F1 label-independent | ผลต่างแบบ paired | ช่วง paired family-cluster 95% |
|---|---:|---:|---:|---:|---:|---:|
| 20261231 | 300 | 43 | 0.507 | 0.140 | 0.367 | 0.270–0.466 |
| 20261232 | 180 | 29 | 0.619 | 0.209 | 0.410 | 0.285–0.523 |
| 20261233 | 180 | 26 | 0.663 | 0.247 | 0.416 | 0.303–0.526 |

แต่ละช่วงความเชื่อมั่นคำนวณจาก paired scene-family bootstrap 10,000 รอบ (seed 20261236) median histogram macro-F1 เท่ากับ 0.619 เมื่อใช้ palette ที่ hue ผูกกับ class และ 0.209 เมื่อทำ hue ให้เป็นอิสระจาก class ค่า unknown rejection ของ palette เดิมเท่ากับ 0.651, 0.793 และ 0.577 ส่วน counterfactual เท่ากับ 0.488, 0.207 และ 0.000 ผลต่าง macro-F1 เป็นบวกทุก seed และช่วง family-cluster ไม่คร่อมศูนย์ทุก seed

ผล negative control ชี้ว่า classifier พึ่งพา hue prior ที่ผูกกับ class อย่างมาก เป็นหลักฐานวินิจฉัย shortcut ใน simulator ไม่ใช่หลักฐานว่าสีหรือ texture ทุกชนิดใช้ไม่ได้ และไม่ใช่การทดสอบภาพสวนจริง แต่ทำให้ไม่สามารถตีความ benchmark ปัจจุบันว่าเป็น visual understanding ที่ robust ได้

### 3.2 ขอบเขตของหลักฐาน

label ทั้งหมดยังคงเป็น operational appearance codes จาก simulator ไม่มี biological maturity reference, cultivar/site/season sample, real-camera dataset, non-oracle object detection หรือ field evaluation ผลจึงรองรับเพียงการศึกษาความไวต่อ shortcut ที่ทำซ้ำได้ ไม่ได้ยืนยันการจำแนกความสุกหรือการ generalize สู่สวนจริง

## 4. อภิปรายผล

ผลหลักคือการจำแนกพึ่งพา hue prior ที่ผูกกับ class อย่างชัดเจน เมื่อทำ paired palette counterfactual โดยสุ่ม hue อย่างอิสระจาก label ค่า histogram macro-F1 ลดลง 0.367–0.416 ในสาม seeds และช่วง paired family-cluster 95% ไม่คร่อมศูนย์ทุก seed median macro-F1 ลดจาก 0.619 เหลือ 0.209 จึงเป็นหลักฐานว่า feature/renderer ปัจจุบันใช้ shortcut จาก palette มากกว่าการเรียนรู้ลักษณะปรากฏที่ robust

แม้ใน palette เดิม open-set recognition ยังอ่อน unknown rejection เปลี่ยนจาก 0.577 ถึง 0.793 ระหว่าง seeds ส่วน counterfactual อยู่ระหว่าง 0 ถึง 0.488 ผล feature ablation ใน seed หลักให้ RGB moments macro-F1 0.575, histogram 0.507 และ combined 0.545 ผลเหล่านี้ไม่ชี้ว่ามี feature representation ใดพร้อมใช้งานจริง แต่แสดงว่าคะแนนขึ้นกับการออกแบบ palette และ threshold

family-disjoint split ช่วยป้องกันฉากที่เกี่ยวข้องกันข้าม partition แต่ไม่แก้ construct validity หรือ domain gap renderer ยังเป็น point-splat ความละเอียดต่ำ มี morphology, foliage, lighting และ texture แบบง่าย อีกทั้งใช้ oracle instance mask จึงไม่ได้ทดสอบ detection และ localization

คุณค่าของงานจำกัดอยู่ที่ deterministic family-disjoint benchmark ที่จัดการ unknown, nuisance slices และ paired palette-independence counterfactual สำหรับ operational appearance codes จาก simulator ไม่ใช่การสร้าง synthetic agricultural data ใหม่ ไม่ใช่การจำแนก maturity ทางชีววิทยา และไม่ใช่ visual understanding ในสวนจริง ขั้นต่อไปควรออกแบบ generator ให้ label, hue, morphology และ texture แปรอย่างอิสระ เพิ่ม non-oracle target proposals และ unknown families ที่หลากหลาย พร้อมตรึง protocol ก่อนสร้าง test set ใหม่

## 5. ข้อจำกัด

renderer เป็น point-splat ความละเอียดต่ำ มีผลหนึ่งผลต่อฉาก trunk/frond context และ physical material/lighting effects แบบง่าย label เป็น operational appearance codes จาก simulator ไม่ใช่ botanical maturity classes ที่วัดอิสระ classifier ได้ oracle instance-mask ROI จึงไม่ได้ประเมิน detection, segmentation หรือ end-to-end perception palette intervention ตรวจ shortcut ได้เพียงหนึ่งชนิดและไม่ได้กำจัด shortcut อื่นทั้งหมด

seed หลักมี held-out 43 families ส่วนอีกสอง seeds มี 29 และ 26 families แม้เพิ่มการทำซ้ำ แต่ยังเป็นประชากร synthetic ขนาดเล็ก nuisance slices ไม่ใช่ independent cohorts และ unknown rejection แปรผันระหว่าง seeds ไม่มี real camera, biological reference, cultivar/site/season sample, field test หรือ sim-to-real validation

fresh-runner clean-checkout replay เป็น software reproducibility check ไม่ใช่ independent third-party reproduction ส่วน raw-output-to-figure generation/checksum chain, final dependency/licence/provenance audit, author declarations และ journal-specific submission package ยังไม่ครบ

## 6. สรุป

งานนี้ประเมิน synthetic benchmark แบบ deterministic และ family-disjoint สำหรับ operational coconut appearance codes และ unknown state paired palette-independence counterfactual สาม seeds ทำให้ histogram macro-F1 ลดลง 0.367–0.416 และทุก paired family-cluster interval ไม่คร่อมศูนย์ ผลแสดง class-correlated hue shortcut และ open-set robustness ที่ยังอ่อน label จาก simulator และ oracle ROI จำกัดข้อสรุปอยู่ใน synthetic domain เท่านั้น งานนี้ไม่ยืนยัน botanical maturity, harvest readiness, fruit quality, yield หรือ orchard deployment

## คำประกาศ

- **ทุนวิจัย:** ผู้เขียนต้องยืนยันตามข้อเท็จจริง ห้ามอนุมานว่ามีทุนภายนอก
- **ผลประโยชน์ทับซ้อน:** รอการยืนยันจากผู้เขียน
- **จริยธรรม:** protocol เชิงคำนวณนี้ไม่ได้วางแผนใช้มนุษย์หรือสัตว์เป็น subjects แต่คำประกาศฉบับสุดท้ายต้องตรงกับงานที่ดำเนินการจริง
- **การเข้าถึงข้อมูลและโค้ด:** ต้องตรึง branch และตรวจสอบ release artifacts ก่อนส่ง
- **บทบาทผู้เขียน:** ระบุเฉพาะผู้มีส่วนร่วมจริง ห้ามแต่งบทบาท
- **การใช้ AI:** เปิดเผยตามนโยบายวารสารที่เลือกและการใช้งานจริง


## ชุดภาพสังเคราะห์เพื่อการทำซ้ำและขอบเขตของข้อมูล

สามารถสร้างชุดภาพสาธิตที่ทำซ้ำได้ใน `synthetic_benchmark_assets/C01/` ด้วย generator ที่เพิ่มใน repository และกำหนด `--seed 20270101 --per-paper 6` (ภาพ SVG จำนวน 6 ภาพ) โดยเปลี่ยนรหัสลักษณะปรากฏใน simulator, palette, พื้นหลัง, มุมมอง, แสง และการบดบัง และสุ่ม palette โดยอิสระจาก label ของ appearance code พร้อมเก็บ label และปัจจัยระดับฉากไว้ใน `ground_truth.jsonl`, `index.csv` และ `SHA256SUMS.json` ชุดนี้เป็น supplementary material สำหรับแสดงการสร้างข้อมูลและทดสอบ pipeline เท่านั้น **ไม่ใช่ raw scenes ที่ใช้คำนวณผล benchmark ในบทความ** ไม่แทน frozen confirmatory split และไม่ยืนยันความสุกทางชีววิทยาหรือการใช้งานภาคสนาม label เป็นรหัสลักษณะปรากฏของ simulator ไม่ใช่ชั้นความสุกทางพฤกษศาสตร์ ไฟล์ทุกชิ้นระบุว่าเป็นข้อมูลสังเคราะห์

## เอกสารอ้างอิง

1. Barth, R., IJsselmuiden, J., Hemming, J., & van Henten, E. J. (2018). Data synthesis methods for semantic segmentation in agriculture: A Capsicum annuum dataset. *Computers and Electronics in Agriculture, 144*, 284–296. https://doi.org/10.1016/j.compag.2017.12.001
2. Ward, D., & Moghadam, P. (2020). Scalable learning for bridging the species gap in image-based plant phenotyping. *Computer Vision and Image Understanding, 197–198*, 103009. https://doi.org/10.1016/j.cviu.2020.103009
3. Schieber, H., Demir, K. C., Kleinbeck, C., Yang, S. H., & Roth, D. (2024). Indoor Synthetic Data Generation: A Systematic Review. *Computer Vision and Image Understanding, 240*, 103907. https://doi.org/10.1016/j.cviu.2023.103907
4. Moonen, S., Jansen, W., Liao, W., Rahmani, M. H., Ahar, A., Bey-Temsamani, A., Steckel, J., & Michiels, N. (2026). Synthetic Data for Data-Efficient Agricultural Computer Vision: Three Datasets and a Multi-Task Benchmark Across Real and Simulated Domains. *AgriEngineering, 8*(10), 414. https://doi.org/10.3390/agriengineering8100414

5. Hueller, J., Vecchio, M., & Antonelli, F. (2026). Designing effective synthetic datasets for fruit detection in agriculture. *Smart Agricultural Technology, 15*, 102605. https://doi.org/10.1016/j.atech.2026.102605

6. Mandava, R. K., Mittal, H., & Hemalatha, N. (2024). Identifying the maturity level of coconuts using deep learning algorithms. *Materials Today: Proceedings, 103*, 410–414. https://doi.org/10.1016/j.matpr.2023.09.071
7. Fu, Y., Zheng, H., Wang, Z., Huang, J., & Fu, W. (2025). Detection of multi-class coconut clusters for robotic picking under occlusion conditions. *International Journal of Agricultural and Biological Engineering, 18*(1), 267–278. https://doi.org/10.25165/j.ijabe.20251801.9031

8. Ushiroji, T., & Fujinaga, T. (2026). Automatic generation of synthetic data and object detection datasets in virtual environments based on tomato-harvesting robot vision. *Smart Agricultural Technology, 14*, article 101947. https://doi.org/10.1016/j.atech.2026.101947

**หมายเหตุการตรวจอ้างอิง:** ตรวจ metadata กับหน้าผู้จัดพิมพ์/ดัชนีระหว่างจัดทำแล้ว แต่ต้องตรวจรายชื่อผู้เขียนทั้งหมด เลขหน้า/เลขบทความ สิทธิ์การเข้าถึง และรูปแบบ citation อีกครั้งก่อนส่ง

## ภาคผนวก A: รายละเอียดเพิ่มเติมด้านวิทยาศาสตร์และระเบียบวิธี — C01

### นิยามสิ่งที่ศึกษาและค่าประมาณเป้าหมาย

สิ่งที่วัดในงานนี้คือรหัสลักษณะปรากฏที่ simulator กำหนดให้ ไม่ใช่สถานะทางชีววิทยาที่วัดได้โดยอิสระ ค่าประมาณเป้าหมายคือสมรรถนะของโมเดลและกฎการตัดสินใจที่ระบุไว้ เมื่อประเมินกับ scene family ที่ไม่เคยใช้ฝึกและสุ่มจาก generator distribution ที่ประกาศไว้ ค่านี้ขึ้นกับ generator version, renderer, แบบจำลองกล้อง, palette ของคลาส, ช่วง nuisance factors, วิธีแบ่งข้อมูล และ protocol การประเมิน หากเปลี่ยนองค์ประกอบใดต้องกำหนด benchmark version ใหม่ ไม่ควรรวมผลเข้ากับ pilot เดิมโดยไม่แยกแยะ

คลาสที่ทราบทั้งสี่เป็นหมวดปฏิบัติการที่ไม่ซ้อนกัน ส่วน unknown หมายถึงข้อมูลที่อยู่นอกชุดคลาสที่รองรับ ไม่ใช่คลาสที่ห้าที่มีลักษณะภาพแน่นอน ระเบียนจะอยู่ในตัวหาร known-class ได้ต่อเมื่อ simulator ระบุรหัสหนึ่งในสี่คลาสอย่างชัดเจน การประเมิน unknown ต้องรายงานแยกตามชุด unknown จริง

### ขอบเขตการวัดและความเสี่ยงจาก shortcut

Simulator ควบคุมคลาสและ nuisance variables ส่วนพิกเซลเป็นผลลัพธ์จาก renderer โมเดลอาจใช้ shortcut ที่สัมพันธ์กับ label เช่น palette, ขนาดวัตถุ รูปร่าง mask หรือ artifact ของ renderer ดังนั้นคะแนนสูงไม่ได้พิสูจน์ว่าโมเดลเรียนรู้แนวคิดทางชีววิทยา ควรมี ablation ที่แยกสีออกจาก texture เปลี่ยน texture โดยไม่เปลี่ยนคลาส และสลับ mapping ระหว่างคลาสกับ palette เพื่อวินิจฉัยการพึ่งพาสี การทดสอบเหล่านี้ใช้ตรวจ shortcut เท่านั้น ไม่ได้สร้าง biological validity

### นิยามข้อมูลและการแบ่งชุดประเมิน

กำหนดระเบียนฉากเป็น r=(f,s,o,y,u,v) โดย f คือ scene-family ID, s คือ scene ID, o คือ object ID, y คือรหัสคลาสจาก simulator, u คือเวกเตอร์ nuisance variables และ v คือ generator/label-rule version ฟังก์ชันแบ่งข้อมูลต้องกำหนดให้ทุกระเบียนที่มี f เดียวกันอยู่ใน partition เดียวเท่านั้น ต้องตรึง family mapping ก่อนฝึก ตรวจ duplicate ทั้งระดับ metadata และไฟล์ภาพ และบันทึกเกณฑ์ near-duplicate โดยไม่ใช้ผล test ในการเลือก threshold ระเบียนที่ตัดออกต้องอยู่ใน exclusion ledger พร้อมเหตุผลและ source hash

### การฝึกโมเดลและกฎการตัดสินใจ

ค่าการ preprocess ทั้งหมดต้อง fit จาก training เท่านั้น การเลือก hyperparameters และ abstention threshold ใช้ validation เท่านั้น ส่วน test ใช้สำหรับการเปรียบเทียบตามแผนที่กำหนดไว้ ต้องระบุ feature vector, distance metric, จำนวนเพื่อนบ้าน, scaling, tie-breaking, การจัดการ missing values และวิธีเลือก threshold ของแต่ละ baseline ผล 7-nearest-neighbour เป็นผล pilot เชิงสำรวจ ไม่ใช่โมเดลที่ดีที่สุดในทุกบริบท หากเปรียบเทียบหลายโมเดล ต้องกำหนด primary model และ primary metric ก่อนการประเมินแบบ confirmatory

### การทดลอง robustness และการวินิจฉัยที่ต้องทำต่อ

ชุดทดลองถัดไปควรประกอบด้วย (1) feature สีอย่างเดียว, texture อย่างเดียว และแบบผสม (2) การสลับ palette ระหว่างคลาสเพื่อเปิดเผย shortcut (3) ช่วง illumination และ camera range ที่กันไว้ทดสอบ (4) การควบคุม occlusion และ scale (5) การทำซ้ำด้วย renderer seeds และ scene families (6) unknown ที่สร้างจากการผสม appearance ซึ่งไม่รองรับ และ (7) การเปรียบเทียบ oracle mask กับ ROI ที่ตรวจจับได้จริง หากมี detector การทดลองเหล่านี้เป็นเกณฑ์ที่เสนอ ยังไม่ใช่ผลที่ทำเสร็จ แต่ละรายการต้องกำหนด outcome หลักและเหตุผลด้านจำนวนตัวอย่างก่อนรัน test

### การอ่านผล pilot และการใช้ตัวหาร

ชุด test pilot มี 225 scenes แบ่งเป็น known 180 และ unknown 45 ค่า known-class coverage, accepted-known accuracy และ unknown rejection มีตัวหารต่างกัน จึงต้องรายงานทั้ง numerator และ denominator เสมอ Macro-F1 ที่มี abstention penalty เป็น aggregate ที่โครงการกำหนดเอง ต้องแสดงสูตรคำนวณ การ bootstrap ต้องสุ่มระดับ scene family ไม่ใช่ภาพรายภาพ และระบุจำนวน resamples กับ seed ให้สอดคล้องกัน การเปลี่ยน threshold ภายหลังเป็น sensitivity analysis ไม่ใช่การแทนที่ operating point ที่รายงานครั้งแรก

### ข้อสรุปที่หลักฐานรองรับ

ผลปัจจุบันแสดงเพียงว่า feature สีแบบง่ายสามารถแยก palette classes ที่ simulator กำหนดได้บางส่วน ภายใต้ renderer สังเคราะห์ความละเอียดต่ำและการใช้ instance-mask ROI แบบ oracle ค่า unknown rejection ที่อ่อนและความไวต่อ illumination เป็นผลสำคัญ ไม่ใช่ข้อสังเกตประกอบ งานต่อไปต้องแสดงว่า benchmark ยังมีความหมายเมื่อ shortcut จาก palette ลดลง และ morphology, occlusion และ illumination มีความท้าทายมากขึ้น ผลปัจจุบันไม่รองรับข้อกล่าวอ้างเรื่องระยะสุก เวลาเก็บเกี่ยว คุณภาพ หรือการใช้ในสวนจริง

### ภัยคุกคามต่อความเที่ยงตรงของงาน

ความเที่ยงตรงเชิง construct จำกัดเพราะรหัส appearance ไม่ใช่สถานะพฤกษศาสตร์ที่วัดอิสระ ความเที่ยงตรงภายในขึ้นกับการแยก family, ขอบเขตการ fit preprocessing และ lineage ของ artifact ความเที่ยงตรงทางสถิติจำกัดจากจำนวน test families อิสระที่ยังน้อยและ scenes ที่สัมพันธ์กัน ส่วน external validity ยังไม่ได้ทดสอบเพราะไม่ใช้ภาพจริงหรือ field validation การทำซ้ำยังไม่สมบูรณ์จนกว่าจะเชื่อม environment, dependency versions, raw predictions, figure scripts และ checksums ของแต่ละ run

### เกณฑ์ก่อนยกระดับเป็น confirmatory

ฉบับ confirmatory ต้องมี generator และ split manifest ที่ตรึงแล้ว การทดลองแทรกแซง class/palette การประเมิน unknown ที่เข้มขึ้น การทำซ้ำจาก clean checkout โดยอิสระ บันทึก environment และ provenance ครบถ้วน รูปที่สร้างใหม่จาก raw predictions และ analysis plan ที่กำหนดล่วงหน้า จนกว่าจะครบให้คงสถานะ exploratory working manuscript และ journal submission NO-GO


## การเพิ่มชุดทดลองยืนยันผล Detector แบบขนาน
เพิ่ม runner สำหรับ detector-only แบบ 5 seeds โดยกำหนดค่าเริ่มต้น 200 synthetic scene families ต่อ seed, seeds 20270111–20270115 และ family-cluster bootstrap 1,000 รอบต่อ seed ระบบข้าม oracle-ROI appearance classifier เลือก score threshold จาก validation families เท่านั้น และประเมิน locked test families เพียงครั้งเดียว เก็บผลและช่วงความเชื่อมั่นแยกตาม seed ส่วน pooled counts ใช้เพื่อพรรณนาเท่านั้นและไม่มี pooled confidence interval ขณะนี้เพิ่ม runner และ tests แล้ว แต่ยังไม่มีผล execution บน target commit จึงยังไม่รายงานประสิทธิภาพ detector ใหม่ และยังคงข้อจำกัดว่าเป็นข้อมูลสังเคราะห์กับ baseline detector เท่านั้น