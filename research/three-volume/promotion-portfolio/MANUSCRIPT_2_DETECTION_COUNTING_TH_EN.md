# บทความวิจัยเรื่องที่ 2: การตรวจจับและนับจำนวนผลมะพร้าวจากภาพถ่าย

**สถานะ:** ต้นฉบับร่างตามขอบเขตผลงานเดิม; ยังไม่มีชุดข้อมูลจริง แบบจำลองที่ฝึกเสร็จ หรือผลทดลอง  
**คลังต้นฉบับ:** `Pui89/coconut-fruit-detection-counting-research` (Private)

## ชื่อเรื่อง

**ภาษาไทย:** การพัฒนาแบบจำลองปัญญาประดิษฐ์เพื่อการตรวจจับและนับจำนวนผลมะพร้าวจากภาพถ่าย

**English:** *Development of an Artificial Intelligence Model for Coconut Fruit Detection and Counting Using Image Analysis*

## บทคัดย่อภาษาไทย

งานวิจัยนี้มุ่งพัฒนาและประเมินแบบจำลองปัญญาประดิษฐ์สำหรับตรวจจับผลมะพร้าวรายผลที่มองเห็นได้ในภาพและประมาณจำนวนผลที่ตรวจจับได้ โดยกำหนดหน่วยวิเคราะห์เป็นผลมะพร้าวที่สามารถระบุได้ในภาพ ไม่รวมผลที่ถูกบดบังทั้งหมด และไม่อนุมานจำนวนผลทั้งต้นหรือทั้งสวนจากภาพเดียว วิธีวิจัยประกอบด้วยการกำหนดนิยาม visible-fruit instance การสร้างชุดข้อมูลที่มี provenance การแบ่งชุดตามต้น/สวน/รอบถ่ายภาพ การพัฒนาแบบจำลองตรวจจับฐาน การกำหนดกฎจับคู่ผลตรวจจับกับ instance อ้างอิง และการประเมินทั้ง detection metrics และ counting error

การประเมินผลจะพิจารณา precision, recall, F1 ที่เกณฑ์ IoU ซึ่งระบุชัดเจน ตลอดจน mean absolute error, count bias, duplicate detections, missed fruits และผลแยกตามระดับการบดบังและสภาพแสง ภายใต้ข้อจำกัดปัจจุบันที่ไม่อนุญาต human annotation/manual correction เป็น ground truth การสร้างค่าจำนวนที่แน่นอนทำได้ในฉากสังเคราะห์จาก scene graph เท่านั้น ผลดังกล่าวไม่ใช่หลักฐานว่าระบบนับผลจริงในสวนได้ และการใช้ human-verified visible-fruit counts ต้องได้รับการอนุมัติเป็นข้อยกเว้นก่อนดำเนินการ ไม่มีการรายงานตัวเลขผลทดลองจนกว่าจะมีบันทึกการรันจริง

**คำสำคัญ:** มะพร้าว; การตรวจจับวัตถุ; การนับผล; คอมพิวเตอร์วิทัศน์; ปัญญาประดิษฐ์

## Abstract

This study develops and evaluates an artificial-intelligence model for detecting individual coconut fruits visible in images and estimating their visible count. The unit of analysis is an identifiable fruit instance in an image. Fully occluded fruits are excluded, and a single image is not used to infer whole-tree or orchard totals. The proposed workflow defines visible-fruit instances, prepares provenance-aware datasets, partitions data by tree/orchard/capture session, develops reproducible detection baselines, specifies detection-to-reference matching rules, and evaluates both object detection and counting errors.

Evaluation will include precision, recall, and F1 at a declared IoU threshold, together with mean absolute counting error, count bias, duplicate detections, missed fruits, and condition-specific results for occlusion and illumination. Under the current constraint prohibiting human annotation and manual label correction as ground truth, exact counts can be generated from simulator scene graphs only. Such results do not establish field counting performance. Human-verified visible-fruit counts require a separately approved exception before use. No experimental values are reported without execution records.

**Keywords:** coconut; object detection; fruit counting; computer vision; artificial intelligence

## 1. บทนำ

การทราบตำแหน่งและจำนวนผลมะพร้าวที่มองเห็นได้จากภาพอาจสนับสนุนการสำรวจและจัดทำข้อมูลผลผลิต อย่างไรก็ตาม การตรวจจับในสวนมีความท้าทายจากใบและกิ่งที่บดบัง ผลที่ซ้อนทับกัน ความแตกต่างของขนาดและมุมมอง รวมถึงสภาพแสงที่เปลี่ยนแปลง การนับจากภาพเดียวจึงต้องจำกัดข้อสรุปไว้เฉพาะผลที่มองเห็นได้และระบุได้ ไม่ใช่จำนวนทั้งหมดบนต้น

งานทบทวนด้าน machine vision สำหรับหุ่นยนต์เก็บเกี่ยวสรุปบทบาทและข้อจำกัดของกล้องและอัลกอริทึมหลายประเภท รวมถึงการตรวจจับและการระบุตำแหน่ง (Hou et al., 2023) งานด้านการประมาณตำแหน่ง/ท่าจับผลไม้ยังชี้ให้เห็นความสำคัญของข้อมูลสีและเรขาคณิตในสภาพแวดล้อมสวน (Wang et al., 2022) อย่างไรก็ดีผลของพืชชนิดอื่นไม่ใช่หลักฐานประสิทธิภาพกับมะพร้าวโดยตรง

## 2. วัตถุประสงค์และคำถามวิจัย

1. กำหนดวิธีระบุผลมะพร้าวรายผลที่มองเห็นได้ในภาพ
2. พัฒนาแบบจำลองตรวจจับผลมะพร้าวและประมาณจำนวนผลที่ตรวจพบ
3. ประเมินผลกระทบของการซ้อนทับ การบดบัง แสง มุมมอง และคุณภาพภาพ
4. กำหนดการรายงานความไม่แน่นอนและป้องกันการนับซ้ำ

คำถามวิจัย: (ก) แบบจำลองตรวจจับผลที่มองเห็นได้แม่นยำเพียงใด (ข) ค่าจำนวนที่ประมาณได้คลาดเคลื่อนจากจำนวน instance อ้างอิงใน benchmark เท่าใด (ค) สภาพการบดบังและแสงมีผลอย่างไร

## 3. วิธีการวิจัย

### 3.1 นิยามหน่วยวิเคราะห์
กำหนด visible fruit instance เป็นผลที่ปรากฏและสามารถแยกเป็นวัตถุรายผลตามกฎในภาพ ระบุกรณี partially occluded, fully occluded, ambiguous และ out-of-frame แยกจากกัน

### 3.2 ชุดข้อมูลและค่าความจริง
ใช้ข้อมูลสังเคราะห์ที่มี instance identity และ geometry จาก scene graph เพื่อสร้าง bounding boxes/masks/counts อย่างกำหนดแน่นอน พร้อมบันทึก scene family, tree family, seed, camera parameters, occlusion state และ SHA-256 ห้ามใช้ค่าจำนวนในฉากจำลองอ้างเป็นจำนวนจริงในสวน และห้ามใช้ human annotation/manual correction/pseudo-label เป็น ground truth ภายใต้กฎปัจจุบัน

### 3.3 การพัฒนาแบบจำลอง
กำหนด baseline object detector ที่ติดตั้งและฝึกได้บนเครื่องโดยไม่ใช้บริการเสียเงิน บันทึกเวอร์ชัน dependency, model config, seed, training schedule และ model hash กำหนด confidence threshold และ matching rule ก่อนเปิดชุดทดสอบ

### 3.4 การแบ่งชุดข้อมูล
แบ่ง train/validation/test ตาม tree/orchard/scene family หรือ capture session เพื่อป้องกันข้อมูลคล้ายกันรั่วไหลข้ามชุด ตรวจ duplicate และ near-duplicate ก่อนทดลอง

## 4. การประเมินผล

รายงาน precision, recall, F1 และ average precision เมื่อเหมาะสม โดยระบุ IoU threshold และ matching protocol ชัดเจน สำหรับการนับให้รายงาน MAE, count bias, exact-count rate, duplicate count, missed-instance count และการวิเคราะห์แยกตามระดับการบดบัง/แสง/ระยะ/มุมกล้อง เก็บ per-image predictions, reference instances, split manifest, configs, logs และ hashes

หากจะประเมินผลในสวนจริง ต้องมีชุดข้อมูลที่ได้รับอนุญาตและค่าจำนวนอ้างอิงที่ผ่านระเบียบวิธีที่อนุมัติ ซึ่งยังไม่อยู่ในหลักฐานปัจจุบัน

## 5. ผลการวิจัยและอภิปรายผล

ส่วนผลจะเติมหลังการรันจริงเท่านั้น ต้องแสดงจำนวนภาพและ instance ในแต่ละ split การกระจายจำนวนผลต่อภาพ ผล detection และ counting metrics ตารางข้อผิดพลาด และตัวอย่าง false positives/duplicates/missed detections ห้ามสรุปจำนวนทั้งต้นหรือทั้งสวนจากการนับในภาพเดี่ยว

## 6. สรุป

งานนี้กำหนดกรอบตรวจจับและนับเฉพาะผลมะพร้าวที่มองเห็นได้ในภาพ โดยแยกการตรวจจับรายผลออกจากการประมาณจำนวนทั้งต้นและการวางแผนเก็บเกี่ยว การประเมินด้วยฉากสังเคราะห์ช่วยตรวจสอบ pipeline และอัลกอริทึมได้ แต่ไม่สามารถใช้ยืนยันประสิทธิภาพในสวนจริงโดยลำพัง

## เอกสารอ้างอิง

1. Hou, G., Chen, H., Jiang, M., & Niu, R. (2023). An overview of the application of machine vision in recognition and localization of fruit and vegetable harvesting robots. *Agriculture, 13*(9), 1814. https://doi.org/10.3390/agriculture13091814
2. Wang, X., Kang, H., Zhou, H., Au, W., & Chen, C. (2022). Geometry-aware fruit grasping estimation for robotic harvesting in apple orchards. *Computers and Electronics in Agriculture, 193*, 106716. https://doi.org/10.1016/j.compag.2022.106716
3. Zhang, K., Lammers, K., Chu, P., Li, Z., & Lu, R. (2024). An automated apple harvesting robot—from system design to field evaluation. *Journal of Field Robotics, 41*(7), 2384–2400. https://doi.org/10.1002/rob.22268

**สถานะต้นฉบับ:** ร่างระเบียบวิธี; การสร้าง dataset จริง การฝึกแบบจำลอง การประเมินเชิงปริมาณ และการตรวจสอบภาคสนามยังไม่เสร็จ
