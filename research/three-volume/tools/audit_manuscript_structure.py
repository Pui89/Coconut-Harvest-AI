#!/usr/bin/env python3
"""Fail-closed structural audit for the six PUI89-PSP working manuscripts."""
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
    lines = path.read_text(encoding="utf-8").splitlines()
    positions = []
    for expected in EXPECTED[language]:
        try:
            positions.append(next(i for i, line in enumerate(lines) if line.strip() == expected))
        except StopIteration:
            fail(f"{path.name}: missing required heading {expected}")
    if positions != sorted(positions):
        fail(f"{path.name}: IMRaD/declarations/references order is invalid")
    refs = positions[-1]
    if language == "TH":
        methods, results = positions[2], positions[3]
        for number in range(1, 15):
            pattern = re.compile(rf"^### 2\.{number}\b")
            matches = [i for i, line in enumerate(lines) if pattern.match(line)]
            if len(matches) != 1:
                fail(f"{path.name}: expected exactly one Methods subsection 2.{number}, found {len(matches)}")
            if not methods < matches[0] < results:
                fail(f"{path.name}: Methods subsection 2.{number} is outside Methods")
        if len(re.findall(r"^### 2\.7\b", "\n".join(lines), re.M)) != 1:
            fail(f"{path.name}: duplicate Methods subsection 2.7 remains")
        headings = [line for line in lines if line.startswith("#")]
        if any("บันทึกปิดงานเอกสาร" in line or "รายการตรวจอภิปรายผล" in line for line in headings):
            fail(f"{path.name}: editorial closure/checklist remains in article")
        appendix = [i for i, line in enumerate(lines) if line.startswith("## ภาคผนวก A:")]
        if len(appendix) != 1 or appendix[0] <= refs:
            fail(f"{path.name}: scientific appendix must appear after References")
    print(f"PASS: {path.name} ({len(lines)} lines)")

for volume in (1, 2, 3):
    for language in ("TH", "EN"):
        check(MANUSCRIPTS / f"VOLUME_{volume}_MANUSCRIPT_{language}.md", language)
print("PASS: all six manuscript structures; Thai Methods 2.1-2.14; appendix placement; no editorial residue")
