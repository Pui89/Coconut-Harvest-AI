# สรุปผลการรันทดสอบร่วมของเครื่องมือวิจัยทั้งสามเรื่อง

**วันที่:** 28 ธันวาคม 2026  
**สถานะ:** ผ่านการทดสอบหน่วยร่วมใน local container  
**ขอบเขต:** utility metrics และกฎตรวจสอบระบบสนับสนุนการตัดสินใจเท่านั้น ไม่ใช่ผลฝึก AI model, ผลภาคสนาม, biological validation หรือ usability study

## ผลรวม

<badge>40 tests passed, 0 failed</badge>

| งานวิจัย | ชุดทดสอบ | ผล |
|---|---:|---|
| 1. จำแนกระดับความแก่/ลักษณะจากภาพ | 9 | ผ่าน 9/9 |
| 2. ตรวจจับและนับผลจากภาพ | 9 | ผ่าน 9/9 |
| 3. ระบบสนับสนุนการตัดสินใจ | 22 | ผ่าน 22/22 |
| **รวม** | **40** | **ผ่าน 40/40** |

## สภาพแวดล้อมและคำสั่ง

- Python 3.13.5
- Linux x86_64
- Python standard library เท่านั้น; ไม่ติดตั้ง third-party packages

```bash
python -m unittest discover -s tests -v
python -m py_compile src/*.py tests/*.py
```

## Git blob SHA ของไฟล์ source/test ที่ตรวจสอบตรงกับ GitHub

| งาน | ไฟล์ | Git blob SHA-1 |
|---|---|---|
| 1 | `src/classification_metrics.py` | `523ada286d1482ff10a0650ad92f880198dd36dc` |
| 1 | `tests/test_classification_metrics.py` | `31967d9dee5221b0e6f06eb85ce40187df7b6271` |
| 2 | `src/detection_counting_metrics.py` | `8d16697a930527338f73f03896977263f28424b5` |
| 2 | `tests/test_detection_counting_metrics.py` | `bed1c9128efe531942648f7a376b36ae75d59a47` |
| 3 | `src/decision_support.py` | `249d96d55d0019a030c5e8278b69ed3f510dc946` |
| 3 | `tests/test_decision_support.py` | `99bea3243fa18004552d807f9d0846c25991a991` |

## ขอบเขตที่ผ่านการทดสอบ

- งานที่ 1: confusion matrix, per-class precision/recall/F1, macro-F1, coverage, selective accuracy/risk, abstention และ invalid inputs
- งานที่ 2: IoU, one-to-one matching, duplicate detections, false positives/negatives, count MAE/bias, invalid boxes และ empty sets
- งานที่ 3: required fields, class validation, confidence, provenance, quality flags, stale/future timestamps, policy validation, conflicting observations และ fail-closed behavior

## ข้อจำกัดที่ยังคงเปิดอยู่

- ยังไม่มีแบบจำลองจำแนกหรือ detector ที่ฝึกจากชุดข้อมูลที่ได้รับอนุมัติ
- ยังไม่มี dataset จริงที่ตรวจสอบสิทธิ์และ reference labels ครบ
- ยังไม่มีการยืนยันระดับความแก่ทางชีววิทยาหรือจำนวนผลทั้งต้น/ทั้งสวน
- ยังไม่มีการประเมินผู้ใช้หรือภาคสนามสำหรับระบบสนับสนุนการตัดสินใจ
- ยังไม่มีหลักฐานประโยชน์ด้านผลผลิต แรงงาน เวลา หรือต้นทุน
- การทดสอบ schema JSON แบบเต็มตามมาตรฐาน Draft 2020-12 ยังไม่ทำ

ดูรายงานแยก:
- [งานที่ 1: ผลทดสอบ metrics](https://github.com/Pui89/coconut-maturity-classification-research/blob/main/reports/classification_metrics_test_run_2026-12-28.md)
- [งานที่ 2: ผลทดสอบ detection/count metrics](https://github.com/Pui89/coconut-fruit-detection-counting-research/blob/main/reports/detection_counting_metrics_test_run_2026-12-28.md)
- [งานที่ 3: ผลทดสอบ decision support](https://github.com/Pui89/coconut-harvest-decision-support-research/blob/main/reports/decision_support_test_run_2026-12-28.md)
