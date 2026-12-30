#!/usr/bin/env python3
"""Fail-closed structural audit for all six PUI89-PSP working manuscripts."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
MANUSCRIPTS = ROOT / "manuscripts"
EXPECTED = {
    "TH": ["## บทคัดย่อ", "## 1. บทนำ", "## 2. วัสดุและวิธีการ", "## 3. ผลการศึกษา", "## 4. อภิปรายผล", "## 5. ข้อจำกัด", "## 6. สรุป", "## คำประกาศ", "## เอกสารอ้างอิง"],
    "EN": ["## Abstract", "## 1. Introduction", "## 2. Materials and Methods", "## 3. Results", "## 4. Discussion", "## 5. Limitations", "## 6. Conclusion", "## Declarations", "## References"],
}

def fail(message: str) -> None:
    print(f"FAIL: {message}", file=sys.stderr)
    raise SystemExit(1)

def check(path: Path, language: str) -> None:
    if not path.is_file():
        fail(f"missing manuscript: {path}")
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    positions = []
    for expected in EXPECTED[language]:
        try:
            positions.append(next(i for i, line in enumerate(lines) if line.strip() == expected))
        except StopIteration:
            fail(f"{path.name}: missing required heading {expected}")
    if positions != sorted(positions):
        fail(f"{path.name}: IMRaD/declarations/references order is invalid")
    methods, results, references = positions[2], positions[3], positions[-1]
    max_methods = 16 if path.name.startswith("VOLUME_3_") else 14
    method_headings = [line for line in lines if re.match(r"^### 2\.\d+(?:\s|$)", line)]
    if len(method_headings) != max_methods:
        fail(f"{path.name}: expected exactly {max_methods} Methods subsections, found {len(method_headings)}")
    for number in range(1, max_methods + 1):
        pattern = re.compile(rf"^### 2\.{number}(?:\s|$)")
        matches = [i for i, line in enumerate(lines) if pattern.match(line)]
        if len(matches) != 1:
            fail(f"{path.name}: expected exactly one Methods subsection 2.{number}, found {len(matches)}")
        if not methods < matches[0] < results:
            fail(f"{path.name}: Methods subsection 2.{number} is outside Methods")
    if len(re.findall(r"^### 3\.1(?:\s|$)", text, re.M)) != 1 or re.search(r"^### 3\.x", text, re.M):
        fail(f"{path.name}: post-hoc Results subsection must be numbered 3.1; no 3.x placeholder allowed")
    if language == "TH":
        if any("บันทึกปิดงานเอกสาร" in line or "รายการตรวจอภิปรายผล" in line for line in lines if line.startswith("#")):
            fail(f"{path.name}: editorial closure/checklist remains in article")
        appendix = [i for i, line in enumerate(lines) if line.startswith("## ภาคผนวก A:")]
        if len(appendix) != 1 or appendix[0] <= references:
            fail(f"{path.name}: scientific appendix must appear after References")
        caption = "**ตารางที่ 1"
    else:
        caption = "**Table 1."
    if caption not in text:
        fail(f"{path.name}: missing Table 1 caption")
    print(f"PASS: {path.name} ({len(lines)} lines)")

for volume in (1, 2, 3):
    for language in ("TH", "EN"):
        check(MANUSCRIPTS / f"VOLUME_{volume}_MANUSCRIPT_{language}.md", language)
print("PASS: all six manuscript structures, Methods 2.1-2.14 (Volumes 1-2), 2.1-2.16 (Volume 3), numbered post-hoc sections and Table 1 captions")
