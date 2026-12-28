# ทะเบียนควบคุมความครบถ้วนฉบับหลัก — หนังสือรวม 3 เรื่องและบทความนานาชาติ 3 เรื่อง

**เป้าหมายตำแหน่ง:** นักวิชาการเกษตรชำนาญการพิเศษ (ระดับความรู้ความสามารถ 3) เท่านั้น  
**ขอบเขต:** หนังสือภาษาไทย 1 เล่มที่รวมผลงานเดิม 3 เรื่อง และต้นฉบับบทความวิจัยแยก 3 เรื่องสำหรับพิจารณาส่งวารสารนานาชาติ  
**สถานะเริ่มต้น:** ทะเบียนควบคุมและโครงร่างต้นฉบับ; ไม่ใช่หลักฐานว่าทดลองเสร็จ ส่งวารสาร ตีพิมพ์ หรือผ่านการประเมินตำแหน่งแล้ว

## กฎควบคุม

- ใช้ผลงานเดิม 3 เรื่องที่ผู้ใช้สร้างไว้ใน GitHub Private repositories; ห้ามสร้างหัวข้อใหม่แทนหรืออ้างว่าโครงการมะพร้าว 3 volume ปัจจุบันคือผลงานเดิมทั้งสามโดยไม่มีหลักฐาน repository/commit ยืนยัน
- ข้อมูลบริบทที่ยืนยันได้ในขณะนี้: พบงาน Coconut Harvest AI และ PUI89-MOS แต่ชื่อ/เนื้อหาของผลงานเดิมเรื่องที่สามและการจับคู่ผลงานเดิมทั้งสามยังไม่ครบ ต้องค้นคืนจากหลักฐานต้นฉบับก่อนจัดเล่มขั้นสุดท้าย
- แยกงานในหน้าที่ราชการออกจากงานอิสระ PUI89 อย่างชัดเจน; ห้ามอ้างผลงาน PUI89 เป็นผลงานราชการโดยไม่มีคำสั่ง/อนุมัติ/หลักฐานการมอบหมายและสิทธิ์ที่เกี่ยวข้อง
- AI เป็นเครื่องมือสนับสนุนความเชี่ยวชาญด้านเกษตร ไม่ใช่การอ้างว่าผู้ยื่นเป็นผู้เชี่ยวชาญ AI โดยไม่มีหลักฐาน
- ใช้ข้อมูลสังเคราะห์และค่าความจริงจากแบบจำลองได้เฉพาะการทดสอบภายในแบบจำลอง; ห้ามแทนที่หลักฐานภาคสนามหรือความจริงทางชีววิทยา
- ห้ามแต่งผล ตัวเลข ความแม่นยำ ประโยชน์ เอกสารอ้างอิง DOI ผู้แต่ง สัดส่วนผลงาน การอนุมัติ Quartile หรือสถานะตีพิมพ์
- ใช้เครื่องมือฟรีและ local-first; ไม่ใช้บริการ/API/cloud/GPU แบบชำระเงิน, Kaggle, human annotation, manual label correction หรือ pseudo-label เป็น ground truth
- ทุกแถวต้องมีผู้รับผิดชอบ สถานะ หลักฐาน วันที่ตรวจ dependency และเกณฑ์ผ่าน; สถานะไม่ทราบให้คง OPEN/BLOCKED
- ห้าม merge เข้า main โดยไม่ได้รับอนุญาต

## รหัสสถานะ

| สถานะ | ความหมาย |
|---|---|
| ยังไม่เริ่ม | ยังไม่มีงานหรือหลักฐาน |
| วางแผนแล้ว | มีแผน แต่ยังไม่มีชิ้นงานที่ผ่านเกณฑ์ |
| กำลังดำเนินการ | มีงานบางส่วน |
| สร้างร่างแล้ว | มีไฟล์ร่าง แต่ยังไม่ครบ/ไม่ผ่านการตรวจ |
| สร้างแล้ว-ยังไม่ทดสอบ | มีโค้ดหรือเอกสาร แต่ยังไม่มีผลทดสอบ |
| รันทดสอบแล้ว-ยังไม่ทำซ้ำ | มี log จริง แต่ยังไม่มี independent rerun |
| ตรวจสอบยืนยันแล้ว | มีหลักฐานผ่าน acceptance criteria |
| ทำซ้ำได้แล้ว | บุคคล/สภาพแวดล้อมสะอาดทำซ้ำจาก commit ที่ตรึงไว้ได้ |
| ติดข้อจำกัด | ต้องการข้อมูล/การอนุมัติ/การเข้าถึงที่ยังไม่มี |
| ไม่เกี่ยวข้องพร้อมเหตุผล | ใช้ได้เฉพาะเมื่ออธิบายเหตุผล |

## A. การยืนยันผลงานเดิม 3 เรื่องและสิทธิ์

**ผลงานเดิมที่ค้นพบจาก GitHub Private repositories:**
1. `Pui89/coconut-maturity-classification-research` — การพัฒนาแบบจำลองปัญญาประดิษฐ์เพื่อจำแนกระดับความแก่ของผลมะพร้าวจากภาพถ่าย
2. `Pui89/coconut-fruit-detection-counting-research` — การพัฒนาแบบจำลองปัญญาประดิษฐ์เพื่อการตรวจจับและนับจำนวนผลมะพร้าวจากภาพถ่าย
3. `Pui89/coconut-harvest-decision-support-research` — การพัฒนาระบบสนับสนุนการตัดสินใจเก็บเกี่ยวมะพร้าวโดยใช้ปัญญาประดิษฐ์และข้อมูลระดับความแก่ของผล

ทั้งสามชื่อยืนยันจาก README ของแต่ละ repository แล้ว; ยังต้องตรวจไฟล์อื่น ประวัติ commit ผู้จัดทำ สิทธิ์ และหลักฐานผลงานฉบับเต็ม

| ID | รายการบังคับ | เกณฑ์ผ่าน/หลักฐาน | สถานะ |
|---|---|---|---|
| SRC-01 | ระบุชื่อผลงานเดิมเรื่องที่ 1 | repository URL, path, commit, title, author | ยืนยันชื่อจาก README; ตรวจประวัติและผู้จัดทำต่อ |
| SRC-02 | ระบุชื่อผลงานเดิมเรื่องที่ 2 | repository URL, path, commit, title, author | ยืนยันชื่อจาก README; ตรวจไฟล์/ผู้จัดทำต่อ |
| SRC-03 | ระบุชื่อผลงานเดิมเรื่องที่ 3 | repository URL, path, commit, title, author | ยืนยันชื่อจาก README; ตรวจไฟล์/ผู้จัดทำต่อ |
| SRC-04 | ยืนยันชื่อและขอบเขตจาก README ของผลงานเดิมทั้งสาม | README ในสาม Private repositories และ commit ของการแปลภาษาไทย | ตรวจสอบยืนยันแล้ว; ประวัติ Git และไฟล์ต้นฉบับฉบับเต็มยังต้องตรวจ |
| SRC-05 | ตรวจความซ้ำซ้อนระหว่างสามเรื่อง | ตารางวัตถุประสงค์/ข้อมูล/วิธี/ผล/ข้อค้นพบ | ยังไม่เริ่ม |
| SRC-06 | ตรวจผู้แต่งและผู้ร่วมสร้าง | commit attribution, contribution statement, consent | ยังไม่เริ่ม |
| SRC-07 | ตรวจสิทธิ์ข้อมูล ซอฟต์แวร์ ภาพ และทรัพย์สินทางปัญญา | license/permission/ownership register | ยังไม่เริ่ม |
| SRC-08 | แยกงานราชการกับงานอิสระ PUI89 | คำสั่งมอบหมาย อนุมัติ ทรัพยากรและเวลา | ยังไม่เริ่ม |
| SRC-09 | ตรวจว่าผลงานสัมพันธ์กับภารกิจนักวิชาการเกษตร | mapping กับหน้าที่และผลลัพธ์ด้านเกษตร | ยังไม่เริ่ม |
| SRC-10 | ห้ามเปลี่ยนหัวข้อเดิมโดยไม่อนุมัติ | บันทึกชื่อเดิมและการตัดสินใจ | กำลังดำเนินการ |

## B. หนังสือวิชาการภาษาไทย 1 เล่ม

| ID | รายการบังคับ | เกณฑ์ผ่าน/หลักฐาน | สถานะ |
|---|---|---|---|
| BOOK-01 | ชื่อหนังสือภาษาไทยและอังกฤษตรงกันทุกไฟล์ | title control sheet | สร้างร่างแล้ว |
| BOOK-02 | ปกและหน้าชื่อเรื่อง | ชื่อ ผู้แต่ง หน่วยงาน ปี ตามหลักฐานจริง | ยังไม่เริ่ม |
| BOOK-03 | คำนำและคำชี้แจงขอบเขต | ไม่อ้างผลที่ยังไม่มี | ยังไม่เริ่ม |
| BOOK-04 | บทคัดย่อภาษาไทย | วัตถุประสงค์ วิธี ผลจริง ข้อสรุป | สร้างร่างแล้ว; ผลจริงยังขาด |
| BOOK-05 | บทคัดย่อภาษาอังกฤษ | ความหมายตรงกับฉบับไทย | สร้างร่างแล้ว; ผลจริงยังขาด |
| BOOK-06 | คำสำคัญไทย/อังกฤษ | 3–8 คำ สอดคล้องเนื้อหา | ยังไม่เริ่ม |
| BOOK-07 | สารบัญและสารบัญภาพ/ตาราง | เลขหน้าและชื่อถูกต้อง | ยังไม่เริ่ม |
| BOOK-08 | บทนำและความสำคัญของปัญหา | หลักฐานสถานการณ์/ปัญหามะพร้าว | สร้างร่างแล้ว |
| BOOK-09 | วัตถุประสงค์และคำถามวิจัยรวม | เชื่อมโยงผลงานเดิมทั้งสาม | ยังไม่เริ่ม |
| BOOK-10 | ขอบเขตและนิยามศัพท์ | ไม่ขยายข้อสรุปเกินหลักฐาน | สร้างร่างแล้ว |
| BOOK-11 | การทบทวนวรรณกรรม | แหล่งปฐมภูมิและอ้างอิงตรวจได้ | ยังไม่เริ่ม |
| BOOK-12 | กรอบแนวคิดรวม | แผนภาพและคำอธิบาย | ยังไม่เริ่ม |
| BOOK-13 | เนื้อหาผลงานเดิมเรื่องที่ 1 | ยึดต้นฉบับและหลักฐานเดิม | กำลังดำเนินการ: ยืนยันชื่อแล้ว; ต้องตรวจต้นฉบับ/ประวัติ |
| BOOK-14 | เนื้อหาผลงานเดิมเรื่องที่ 2 | ยึดต้นฉบับและหลักฐานเดิม | ติดข้อจำกัด: รอการยืนยันชุดผลงาน |
| BOOK-15 | เนื้อหาผลงานเดิมเรื่องที่ 3 | ยึดต้นฉบับและหลักฐานเดิม | ติดข้อจำกัด: รอการยืนยันชุดผลงาน |
| BOOK-16 | วิธีดำเนินการวิจัย | ประชากร/ข้อมูล/เครื่องมือ/ขั้นตอน/สถิติ | ยังไม่เริ่ม |
| BOOK-17 | ผลการวิจัย | ตาราง/รูปและ raw evidence จริง | ยังไม่เริ่ม |
| BOOK-18 | อภิปรายผล | เทียบงานเดิมและอธิบายข้อจำกัด | ยังไม่เริ่ม |
| BOOK-19 | สังเคราะห์องค์ความรู้และการใช้ประโยชน์ | มีหลักฐานการใช้จริง/ถ่ายทอด | ยังไม่เริ่ม |
| BOOK-20 | สรุปและข้อเสนอแนะ | ตอบวัตถุประสงค์ ไม่กล่าวเกินข้อมูล | ยังไม่เริ่ม |
| BOOK-21 | ข้อจำกัดและงานต่อยอด | ระบุ synthetic/field gap | สร้างร่างแล้ว |
| BOOK-22 | เอกสารอ้างอิง | ตรวจผู้แต่ง ปี ชื่อ DOI/URL ทีละรายการ | ยังไม่เริ่ม |
| BOOK-23 | ภาคผนวก | แบบฟอร์ม โค้ด ตารางข้อมูลและหลักฐาน | ยังไม่เริ่ม |
| BOOK-24 | ตรวจภาษาไทยและรูปแบบราชการ/วิชาการ | บรรณาธิการและ checklist | ยังไม่เริ่ม |
| BOOK-25 | ตรวจการคัดลอกและการอ้างอิง | รายงาน similarity และ citation audit | ยังไม่เริ่ม |
| BOOK-26 | ตรวจชื่อ/คำศัพท์/ตัวเลข/หน่วยให้ตรงกัน | cross-document consistency report | ยังไม่เริ่ม |

## C. บทความวิจัยนานาชาติ 3 เรื่อง

ใช้รายการเดียวกันแยกตรวจในแต่ละบทความ: (1) ชื่อและ scope (2) abstract/keywords (3) novelty map (4) related work (5) research question/hypothesis (6) methods (7) dataset/provenance (8) baseline/ablation (9) metrics/statistics (10) results/raw logs (11) figures/tables (12) discussion/limitations (13) references/DOI (14) ethics/data availability/AI disclosure (15) journal formatting (16) cover letter (17) submission receipt/decision/DOI.

| ID | บทความ | เกณฑ์ผ่าน | สถานะ |
|---|---|---|---|
| PAPER-01 | เรื่องที่ 1: จำแนกลักษณะปรากฏภายนอกของมะพร้าว | คำถามและผลเฉพาะ; ไม่เรียก appearance ว่าความแก่ชีวภาพ | สร้างร่างแล้ว |
| PAPER-02 | เรื่องที่ 2: การตรวจจับและนับจำนวนผลมะพร้าวจากภาพถ่าย | แยก localization จาก reachability; ต้องมี robot model ก่อนอ้างผล | สร้างร่างแล้ว |
| PAPER-03 | เรื่องที่ 3: ระบบสนับสนุนการตัดสินใจเก็บเกี่ยวมะพร้าว | มี planner/fault simulation และผลทดสอบก่อนสรุป | สร้างร่างแล้ว |
| PAPER-04 | ตรวจไม่แบ่งผลเดียวเป็นสามบทความ | independent novelty/claims/evidence matrix | ยังไม่เริ่ม |
| PAPER-05 | ตรวจความสอดคล้องหนังสือกับบทความ | title, methods, data, numbers, citations ตรงกัน | ยังไม่เริ่ม |

**ความคืบหน้าการ implement งานที่ 3:** มีโมดูลกฎสนับสนุนการตัดสินใจแบบ fail-closed ใน `Pui89/coconut-harvest-decision-support-research/src/decision_support.py` และชุดทดสอบ 22 รายการรันผ่าน 22/22 ใน Python 3.13.5 โดยตรวจสอบ Git blob SHA ของ source/test ตรงกับไฟล์ใน repository แล้ว หลักฐาน: `reports/decision_support_test_run_2026-12-28.md` ใน repository งานที่ 3 ทั้งนี้ priority policy ใน test เป็น fixture เท่านั้น ไม่ใช่เกณฑ์เกษตรที่อนุมัติ และยังไม่มี usability/field validation.

**ความคืบหน้าการ implement ที่ 1:** มีตัวคำนวณ classification metrics รองรับ per-class precision/recall/F1, macro-F1, confusion matrix, coverage, selective accuracy/risk และ abstention พร้อมชุดทดสอบ 9/9 ผ่าน; หลักฐานอยู่ใน `Pui89/coconut-maturity-classification-research` และ Git blob SHA ตรวจสอบตรงกับไฟล์ที่รันใน local container แล้ว อย่างไรก็ตาม ยังไม่มี classifier model หรือผลทดลองกับภาพมะพร้าวจริง

**ความคืบหน้าการ implement ที่ 2:** มีตัวคำนวณ IoU, greedy one-to-one detection matching, precision/recall/F1, count MAE และ count bias พร้อมชุดทดสอบ 9/9 ผ่าน; หลักฐานอยู่ใน `Pui89/coconut-fruit-detection-counting-research` และ Git blob SHA ตรวจสอบตรงกับไฟล์ที่รันใน local container แล้ว อย่างไรก็ตาม ยังไม่มี detector model หรือผลนับในสวนจริง

## D. การทดลอง ข้อมูล โค้ด และการทำซ้ำ

**หลักฐานการทดสอบรวม:** [สรุปการรันทดสอบ 40 รายการ: ผ่าน 40/40](TEST_EXECUTION_SUMMARY_2026-12-28_TH.md) โดยตรวจ Git blob SHA ของ source/test ทั้งหกไฟล์ตรงกับไฟล์ที่รันใน local container แล้ว

| ID | รายการ | เกณฑ์ผ่าน/หลักฐาน | สถานะ |
|---|---|---|---|
| EXP-01 | ตรึง protocol, hypotheses, baselines ก่อนทดลอง | versioned protocol | วางแผนแล้ว |
| EXP-02 | สร้าง dataset manifest | schema-valid records + hashes | สร้างแล้ว-ยังไม่ทดสอบ |
| EXP-03 | ตรวจ license/provenance ของทุก asset/dependency | URL, license, origin, hash | ยังไม่เริ่ม |
| EXP-04 | ตรวจ ZCOR-6 | ไม่มี China-origin/control dependency ที่ตรวจไม่ผ่าน | ยังไม่เริ่ม |
| EXP-05 | ตรวจ split leakage และ near duplicates | audit report | สร้างแล้ว-ยังไม่ทดสอบ |
| EXP-06 | สร้างภาพ RGB/depth/mask | renderer output + determinism evidence | สร้างแล้ว-ยังไม่ทดสอบ |
| EXP-07 | ตรวจภาพและ depth/mask integrity | auditor pass report | สร้างแล้ว-ยังไม่ทดสอบ |
| EXP-08 | สร้าง baseline เรื่องที่ 1 | training logs, configs, checkpoints, predictions | ยังไม่เริ่ม |
| EXP-09 | ประเมิน classification | per-class metrics, confusion matrix, CI | สร้างแล้ว-ยังไม่ทดสอบ |
| EXP-10 | พัฒนา robot kinematics | specified model, joint limits, solver tests | ยังไม่เริ่ม |
| EXP-11 | ตรวจ collision/reachability | known-answer tests, false-safe report | ยังไม่เริ่ม |
| EXP-12 | ประเมิน 3D localization | held-out error distributions | สร้างแล้ว-ยังไม่ทดสอบ |
| EXP-13 | พัฒนา path planner | reproducible planning scenarios | ยังไม่เริ่ม |
| EXP-14 | พัฒนา fault injection/recovery | scenario logs and state transitions | ยังไม่เริ่ม |
| EXP-15 | ประเมิน safety/recovery | false-safe, collision, safe-stop, recovery metrics | สร้างแล้ว-ยังไม่ทดสอบ |
| EXP-16 | สถิติและช่วงความเชื่อมั่น | scripts, assumptions, outputs | ยังไม่เริ่ม |
| EXP-17 | วิเคราะห์ failure/adversarial | linked cases and logs | ยังไม่เริ่ม |
| EXP-18 | รันชุดทดสอบทั้งหมด | captured test output; all pass or documented failures | สร้างแล้ว-ยังไม่ทดสอบ |
| EXP-19 | clean-checkout rerun | independent reproducibility log | ยังไม่เริ่ม |
| EXP-20 | เก็บ raw outputs และ SHA-256 | immutable evidence bundle | ยังไม่เริ่ม |

## E. วารสารนานาชาติ Q1–Q3 และค่าใช้จ่าย

**ผลคัดกรองเบื้องต้น 28 ธ.ค. 2026:** พบ Computers and Electronics in Agriculture และ Biosystems Engineering เป็น lead ที่ SJR 2025 แสดง Q1 ในหมวดที่เกี่ยวข้อง แต่ยังไม่ผ่านการยืนยันเส้นทางตีพิมพ์ฟรี/ค่าธรรมเนียมทั้งหมดและความเหมาะสมกับ novelty ของแต่ละบทความ; Computers and Electronics in Agriculture ระบุข้อกำหนด novelty และข้อมูลทดลองที่เข้มงวด จึงยังไม่พร้อมส่ง ส่วน Information Processing in Agriculture มีข้อมูล APC ขัดแย้งกันระหว่างผู้จัดพิมพ์กับ SCImago และผู้จัดพิมพ์เป็น China Agricultural University จึงพัก/ไม่เลือกในตอนนี้ รายละเอียดและลิงก์อยู่ใน `../JOURNAL_SCREENING_ZERO_COST_POLICY.md`

ทำซ้ำรายการนี้แยกสำหรับวารสารที่เลือกแต่ละบทความ

| ID | รายการ | เกณฑ์ผ่าน/หลักฐาน | สถานะ |
|---|---|---|---|
| JOUR-01 | ชื่อวารสาร ISSN สำนักพิมพ์ เว็บไซต์ทางการ | official journal page | ยังไม่เริ่ม |
| JOUR-02 | ขอบเขตและประเภทบทความ | official aims/scope | ยังไม่เริ่ม |
| JOUR-03 | ตรวจ Scopus/SJR หรือ JCR | quartile, category, year, coverage date | ยังไม่เริ่ม |
| JOUR-04 | ตรวจ APC และ submission fee | publisher fee policy | ยังไม่เริ่ม |
| JOUR-05 | ตรวจ page/colour/overlength/mandatory charges | fee schedule ครบทุกประเภท | ยังไม่เริ่ม |
| JOUR-06 | ตรวจ subscription route แบบไม่มีค่าใช้จ่าย | official author instructions | ยังไม่เริ่ม |
| JOUR-07 | ตรวจเวลาพิจารณา | publisher-reported data, dated; no promise | ยังไม่เริ่ม |
| JOUR-08 | ตรวจ peer review/editorial board/ethics | official policy and due diligence | ยังไม่เริ่ม |
| JOUR-09 | ตรวจ preprint/copyright/self-archiving | publisher policy | ยังไม่เริ่ม |
| JOUR-10 | ตรวจ template/word/figure limits | author instructions | ยังไม่เริ่ม |
| JOUR-11 | เลือกวารสารและอนุมัติก่อนส่ง | go/no-go memo per paper | ยังไม่เริ่ม |
| JOUR-12 | เก็บ submission receipt/decision/DOI | official submission record | ยังไม่เริ่ม |

**หลักการ:** Q1–Q3 ต้องตรวจฐานข้อมูล สาขา และปีที่จัดอันดับจริง ไม่มีการรับประกันว่าจะได้ Q1–Q3 ทั้งสามเรื่อง การตีพิมพ์ฟรีต้องตรวจค่าใช้จ่ายบังคับทั้งหมดและเส้นทางตีพิมพ์จริง ความเร็วไม่ใช่สิ่งที่รับประกันได้

## F. หลักฐานประกอบการประเมินตำแหน่ง

| ID | รายการ | เกณฑ์ผ่าน/หลักฐาน | สถานะ |
|---|---|---|---|
| PROM-01 | หลักเกณฑ์และแบบประเมินฉบับปัจจุบัน | หนังสือ/แบบฟอร์มทางการและวันที่ | ยังไม่เริ่ม |
| PROM-02 | ยืนยันกลุ่มตำแหน่งและประเภทผลงาน | HR confirmation | ยังไม่เริ่ม |
| PROM-03 | ยืนยันจำนวน/ชนิดผลงานและช่วงเวลา | written HR guidance | ยังไม่เริ่ม |
| PROM-04 | แผนผังผลงานกับหน้าที่ราชการ | duty-to-output matrix | ยังไม่เริ่ม |
| PROM-05 | คำสั่งมอบหมาย/อนุมัติ/จริยธรรม/สิทธิ์ | official records | ยังไม่เริ่ม |
| PROM-06 | บทบาทผู้จัดทำและสัดส่วนผลงาน | signed contribution evidence | ยังไม่เริ่ม |
| PROM-07 | การแก้ปัญหาที่เชื่อมโยงองค์ความรู้ระดับ 3 | case analysis and documented decisions | ยังไม่เริ่ม |
| PROM-08 | การให้คำปรึกษา/ถ่ายทอดความรู้ | training/advisory records | ยังไม่เริ่ม |
| PROM-09 | ประโยชน์ต่อภารกิจและผู้รับบริการ | utilization and outcome evidence | ยังไม่เริ่ม |
| PROM-10 | ผลงานอิสระ PUI89 แยกจากงานราชการ | ownership/funding/time/resource declarations | ยังไม่เริ่ม |
| PROM-11 | ข้อเสนอแนวคิดพัฒนางานในอนาคต | current official form | ยังไม่เริ่ม |
| PROM-12 | ตรวจคุณสมบัติและช่วงเวลาการยื่น | HR confirmation | ยังไม่เริ่ม |

## G. การจัดทำฉบับสุดท้ายและการเผยแพร่

| ID | รายการ | เกณฑ์ผ่าน/หลักฐาน | สถานะ |
|---|---|---|---|
| REL-01 | ตรวจชื่อ/เลขรุ่น/วันที่/ผู้แต่งทุกไฟล์ | release manifest | ยังไม่เริ่ม |
| REL-02 | ตรวจลิงก์ภายในและสารบัญ | link checker report | ยังไม่เริ่ม |
| REL-03 | ตรวจ citation และ DOI | reference audit | ยังไม่เริ่ม |
| REL-04 | ตรวจภาษา/รูป/ตาราง/หน่วย | editorial checklist | ยังไม่เริ่ม |
| REL-05 | ตรวจความครบถ้วนข้ามทั้งสามเรื่อง | signed final audit | ยังไม่เริ่ม |
| REL-06 | สร้าง PDF/เอกสารฉบับพิมพ์เมื่อครบ | final artifact hash | ยังไม่เริ่ม |
| REL-07 | จัดเก็บหลักฐาน raw/code/data/manifest | archive with SHA-256 | ยังไม่เริ่ม |
| REL-08 | แยก draft/submitted/accepted/published | status evidence | ยังไม่เริ่ม |
| REL-09 | เผยแพร่หรือ merge เฉพาะเมื่อได้รับอนุญาต | explicit approval | ยังไม่เริ่ม |

## เอกสารและแหล่งข้อมูลที่เกี่ยวข้อง

- README โครงการภาษาไทย: ../README.md
- README แฟ้มผลงาน: README.md
- หนังสือรวมสามเรื่อง: BOOK_TH_EN_MASTER_DRAFT.md
- บทความทั้งสาม: MANUSCRIPT_1_APPEARANCE_CLASSIFICATION_TH_EN.md, MANUSCRIPT_2_DETECTION_COUNTING_TH_EN.md, MANUSCRIPT_3_HARVEST_DECISION_SUPPORT_TH_EN.md
- ทะเบียนตรวจสอบทางเทคนิค: ../MASTER_COMPLETENESS_AUDIT.md
- นโยบายวารสาร: ../JOURNAL_SCREENING_ZERO_COST_POLICY.md
- กรมวิชาการเกษตร: https://www.doa.go.th/human/?page_id=28646
- หลักเกณฑ์ ก.พ.: https://www.ocsc.go.th/?p=42871&post_type=laws

## เกณฑ์ปิดงาน

ไม่มีรายการใดปิดได้จากการมีไฟล์เพียงอย่างเดียว ต้องมีหลักฐานตามเกณฑ์ผ่านทุกแถว รายการที่ติดข้อจำกัดต้องแสดงสิ่งที่ขาดและเจ้าของการตัดสินใจ ห้ามเปลี่ยนสถานะเป็นตรวจสอบยืนยันแล้วโดยไม่มีหลักฐานจริง หนังสือฉบับสมบูรณ์และบทความพร้อมส่งต้องผ่านการตรวจทุกส่วนที่เกี่ยวข้องก่อนเท่านั้น
