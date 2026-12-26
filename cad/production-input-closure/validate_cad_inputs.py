#!/usr/bin/env python3
"""Audits whether a product CAD input-closure register is ready for engineering review.
Exit 0: no unresolved rows; exit 2: HOLD; exit 3: malformed input.
A PASS is not CAD, safety, origin, prototype or manufacturing validation.
"""
import argparse
import csv
import json
from pathlib import Path

FIELDS = {"input_id", "subsystem", "required_input", "minimum_evidence",
          "required_output", "blocking_gate", "status", "evidence_ref"}
UNKNOWN = {"", "TBD", "UNKNOWN", "NOT VERIFIED", "HOLD", "PENDING"}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("csv_file", type=Path,
                        nargs="?", default=Path(__file__).with_name("CAD_INPUT_CLOSURE_REGISTER.csv"))
    args = parser.parse_args()
    try:
        with args.csv_file.open(newline="", encoding="utf-8-sig") as stream:
            reader = csv.DictReader(stream)
            headers = reader.fieldnames or []
            missing = FIELDS - set(headers)
            duplicates = sorted({name for name in headers if headers.count(name) > 1})
            if missing:
                raise ValueError("Missing columns: " + ", ".join(sorted(missing)))
            if duplicates:
                raise ValueError("Duplicate columns: " + ", ".join(duplicates))
            rows = list(reader)
            if not rows:
                raise ValueError("No register rows")
            for line, row in enumerate(rows, 2):
                if None in row or any(value is None for value in row.values()):
                    raise ValueError(f"Malformed CSV row {line}: column count does not match header")
    except (OSError, UnicodeError, csv.Error, ValueError) as exc:
        print(json.dumps({"status": "INPUT_ERROR", "error": str(exc)}, indent=2))
        return 3

    issues = []
    ids = []
    for line, row in enumerate(rows, 2):
        values = {key: (row.get(key) or "").strip() for key in FIELDS}
        ids.append(values["input_id"])
        for key, value in values.items():
            if not value or value.upper() in UNKNOWN:
                issues.append(f"row {line}: {key} unresolved")
        if values["status"].upper() not in {"APPROVED", "CLOSED", "VERIFIED"}:
            issues.append(f"row {line}: status not closed")
    if any(not item for item in ids):
        issues.append("blank input_id")
    if len(ids) != len(set(ids)):
        issues.append("duplicate input_id")

    report = {
        "status": "HOLD" if issues else "PASS_INPUT_REGISTER_ONLY",
        "rows": len(rows),
        "blocker_count": len(issues),
        "blockers": issues,
        "limitations": [
            "Does not inspect CAD geometry or calculate loads.",
            "Does not verify evidence authenticity, origin, ownership or rights.",
            "Does not establish prototype or production readiness."
        ]
    }
    print(json.dumps(report, indent=2))
    return 2 if issues else 0

if __name__ == "__main__":
    raise SystemExit(main())
