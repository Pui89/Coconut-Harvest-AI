# บทความวิจัยเรื่องที่ 1: การจำแนกระดับความแก่ของผลมะพร้าวจากภาพถ่าย

**สถานะ:** ต้นฉบับร่างตามขอบเขตผลงานเดิม; ยังไม่มีชุดข้อมูลจริงที่ตรวจสอบแล้ว ผลทดลอง หรือผลการประเมินภาคสนาม  
**คลังต้นฉบับ:** `Pui89/coconut-maturity-classification-research` (Private)

## ชื่อเรื่อง

**ภาษาไทย:** การพัฒนาแบบจำลองปัญญาประดิษฐ์เพื่อจำแนกระดับความแก่ของผลมะพร้าวจากภาพถ่าย

**English:** *Development of an Artificial Intelligence Model for Coconut Fruit Maturity Classification Using Image Analysis*

## บทคัดย่อภาษาไทย

การศึกษานี้มุ่งพัฒนาและประเมินกรอบแบบจำลองปัญญาประดิษฐ์สำหรับจำแนกลักษณะระดับความแก่ของผลมะพร้าวรายผลจากภาพถ่าย โดยกำหนดกลุ่มเริ่มต้นสี่กลุ่ม ได้แก่ เขียวอ่อน เขียวแก่ เหลือง และน้ำตาล และพิจารณาความแปรปรวนจากแสง เงา มุมมอง ระยะถ่ายภาพ การบดบัง และฉากหลัง วิธีการประกอบด้วยการกำหนดนิยามกลุ่มและขอบเขตข้อมูล การจัดเตรียมชุดภาพที่มี provenance การแบ่งชุดข้อมูลโดยแยกกลุ่มต้น/สวน/รอบถ่ายภาพ การสร้างแบบจำลองฐาน และการประเมินด้วยตัวชี้วัดรายกลุ่มและการวิเคราะห์ข้อผิดพลาด เพื่อป้องกันการกล่าวอ้างเกินจริง งานนี้แยก “ลักษณะปรากฏภายนอก” ออกจาก “ความแก่ทางสรีรวิทยา” และ “ความพร้อมเก็บเกี่ยว” อย่างชัดเจน

มีข้อจำกัดด้านระเบียบวิธีที่ต้องแก้ไขก่อนทดลอง: README ต้นฉบับระบุให้ผู้เชี่ยวชาญอนุมัตินิยามและตัวอย่างป้ายกำกับ แต่กฎการดำเนินงานปัจจุบันไม่อนุญาต human annotation หรือ manual correction เป็น ground truth ดังนั้นแผนที่ดำเนินการได้ภายใต้กฎปัจจุบันคือทดสอบตัวจำแนกบนข้อมูลสังเคราะห์ที่มี label จากสถานะจำลอง โดยตีความผลเป็นการจำแนก appearance attributes ใน simulator เท่านั้น หากต้องการกล่าวอ้างระดับความแก่ของผลมะพร้าวจริง จำเป็นต้องมีระเบียบวิธีอ้างอิงทางชีววิทยาและการอนุมัติแยกต่างหากก่อนเก็บข้อมูล ผลเชิงตัวเลขจะรายงานเมื่อมีการรันและเก็บหลักฐานจริงเท่านั้น

**คำสำคัญ:** มะพร้าว; ความแก่ของผล; การจำแนกภาพ; ปัญญาประดิษฐ์; คอมพิวเตอร์วิทัศน์

## Abstract

This study aims to develop and evaluate an artificial-intelligence framework for image-based classification of individual coconut fruits. The initial operational classes are young green, mature green, yellow, and brown. The study considers variations in illumination, shadows, viewing angle, capture distance, occlusion, and background. The proposed workflow includes class-definition and scope control, provenance-aware image preparation, tree/orchard/session-isolated data partitions, reproducible baselines, per-class evaluation, and error analysis. External appearance is explicitly distinguished from physiological maturity and harvest readiness.

A methodological conflict must be resolved before real-data experimentation. The original repository proposes expert-approved class definitions and reference examples, whereas the current project-wide constraint prohibits human annotation and manual label correction as ground truth. Under the current constraint, executable experiments are limited to simulator-generated appearance attributes with deterministic labels; such results cannot establish biological maturity on real coconuts. Any real-fruit maturity claim requires a separately approved biological reference protocol. Numerical results will only be reported after actual execution with retained evidence.

**Keywords:** coconut; fruit maturity; image classification; artificial intelligence; computer vision

## 1. บทนำ

การจำแนกระดับความแก่ของผลมะพร้าวเป็นข้อมูลที่อาจช่วยประกอบการติดตามผลผลิตและการพิจารณาเก็บเกี่ยว อย่างไรก็ตาม การประเมินจากภาพมีความท้าทายจากความแตกต่างของพันธุ์ สภาพแสง เงา มุมมอง ระยะถ่ายภาพ และการบดบัง นอกจากนี้ ลักษณะสีภายนอกไม่จำเป็นต้องสอดคล้องกับความแก่ทางสรีรวิทยาในทุกกรณี จึงต้องกำหนดขอบเขตคำกล่าวอ้างและข้อมูลอ้างอิงให้ชัดเจน

งานที่เกี่ยวข้องศึกษาการใช้สัญญาณเสียงและภาพเพื่อประเมินระดับมะพร้าว แต่ผลจากวิธีหรือชุดข้อมูลหนึ่งไม่สามารถถ่ายโอนเป็นค่าความจริงให้กับอีกชุดข้อมูลได้โดยตรง (Caladcad et al., 2020; Parvathi & Tamil Selvi, 2021) งานนี้จึงมุ่งออกแบบการจำแนกภาพที่ตรวจสอบย้อนกลับได้และระบุข้อจำกัดของ label อย่างชัดเจน

## 2. วัตถุประสงค์และคำถามวิจัย

1. กำหนดกลุ่มลักษณะปรากฏเชิงปฏิบัติการสี่กลุ่มและสถานะงดจำแนก
2. พัฒนา pipeline การจำแนกภาพที่ทำซ้ำได้
3. ประเมินผลแยกตามกลุ่มและสภาพภาพ
4. วิเคราะห์ความผิดพลาดและความไม่แน่นอนโดยไม่ตีความเกินขอบเขต label

คำถามวิจัย: (ก) แบบจำลองจำแนก appearance classes ในชุดทดสอบที่แยกจากชุดพัฒนาได้เพียงใด (ข) สภาพแสง มุมมอง และการบดบังเปลี่ยนประสิทธิภาพอย่างไร (ค) การงดจำแนกช่วยลดความเสี่ยงจากข้อมูลนอกขอบเขตได้เพียงใด

## 3. วิธีการวิจัย

### 3.1 นิยามข้อมูลและ label
กำหนด schema สำหรับรหัสผล ภาพ/ฉาก รุ่น label rule, source, simulator version, seed, provenance และสถานะ UNKNOWN/NOT_EVALUABLE ห้ามบังคับ label เมื่อข้อมูลไม่ครบหรืออยู่นอกขอบเขต

### 3.2 การจัดเตรียมข้อมูล
ภายใต้ข้อจำกัดปัจจุบัน ใช้ภาพสังเคราะห์ที่สร้างจากพารามิเตอร์ appearance ใน simulator และสร้าง label จาก scene state โดยอัตโนมัติ เก็บ scene family/tree family เพื่อแยกชุดข้อมูล ห้ามใช้ภาพสังเคราะห์อ้างเป็น biological ground truth และห้ามใช้ human annotation/manual correction/pseudo-label เป็น ground truth

### 3.3 แบบจำลองและ baseline
เริ่มจาก baseline ที่เรียบง่ายและตรวจสอบได้ เช่น color/texture features และแบบจำลองจำแนกมาตรฐานที่ติดตั้งได้ฟรีบน CPU จากนั้นจึงพิจารณาแบบจำลองที่ซับซ้อนขึ้นเมื่อมีเหตุผลและทรัพยากรเพียงพอ บันทึก dependency, license, seed, configuration และ model hash

### 3.4 การแบ่งชุดข้อมูล
แบ่ง train/validation/test ตาม scene family หรือ tree family ก่อนเลือกแบบจำลอง ตรวจ exact/near duplicate และ leakage ห้ามใช้ภาพจาก scene family เดียวกันข้ามชุดโดยไม่มีเหตุผลรองรับ

## 4. การประเมินผล

รายงาน precision, recall, F1 รายกลุ่ม, macro-F1, balanced accuracy, confusion matrix, class support, abstention coverage/selective risk และ robustness แยกตามแสง มุมมอง ระยะ และระดับการบดบัง รวมทั้ง latency และหน่วยความจำบนฮาร์ดแวร์ที่ระบุชัดเจน ใช้ confidence interval หรือการทำซ้ำหลาย seed เมื่อเหมาะสม ต้องเก็บ raw predictions, split manifests, config, run log และ SHA-256

**สถานะผลการทดลอง:** ยังไม่มีตัวเลขผลลัพธ์ที่ยืนยันแล้ว ห้ามเติมผลสมมติลงในส่วนผลการวิจัย

## 5. ผลการวิจัยและอภิปรายผล

ส่วนนี้จะเติมเมื่อมีการรันจริง โดยต้องแสดงจำนวนภาพ จำนวนตัวอย่างรายกลุ่ม ผลตัวชี้วัด ตาราง confusion matrix การวิเคราะห์กรณีผิดพลาด และผลการทดสอบความทนทาน พร้อมระบุว่าผลเป็น synthetic benchmark เท่านั้น การอ้างถึงผลจากงานก่อนหน้าใช้เพื่อเปรียบเทียบวิธี ไม่ใช่ baseline ที่เทียบตรงกันหากข้อมูลและ protocol ต่างกัน

## 6. สรุป

กรอบนี้กำหนดวิธีประเมินการจำแนกลักษณะปรากฏของผลมะพร้าวจากภาพอย่างทำซ้ำได้ โดยเน้นการแยก label เชิงภาพออกจากความแก่ทางชีววิทยา ความพร้อมเก็บเกี่ยว และการจัดการข้อมูลไม่แน่นอน งานยังไม่อาจสรุปประสิทธิภาพกับผลมะพร้าวจริงจนกว่าจะมี reference protocol ที่ได้รับอนุมัติและหลักฐานการตรวจสอบภาคสนาม

## เอกสารอ้างอิง

1. Caladcad, J. A., Cabahug, S., Catamco, M. R., Villaceran, P. E., Cosgafa, L., Cabizares, K. N., Hermosilla, M., & Piedad, E. (2020). Determining Philippine coconut maturity level using machine learning algorithms based on acoustic signal. *Computers and Electronics in Agriculture, 172*, 105327. https://doi.org/10.1016/j.compag.2020.105327
2. Parvathi, S., & Tamil Selvi, S. (2021). Detection of maturity stages of coconuts in complex background using Faster R-CNN model. *Biosystems Engineering, 202*, 119–132. https://doi.org/10.1016/j.biosystemseng.2020.12.002

**สถานะต้นฉบับ:** ร่างระเบียบวิธีและเนื้อหา; ผลการทดลองจริง การตรวจสอบ biological reference การทบทวนวรรณกรรมฉบับสมบูรณ์ และการคัดเลือกวารสารยังไม่เสร็จ
