#!/usr/bin/env python3
"""Fail-closed review-manifest checker for Coconut Harvest AI.

This validates human-entered evidence fields and split hygiene. It does not
inspect pixels, verify licences, certify reviewers, or approve model training.
"""
from __future__ import annotations

import argparse
import csv
import json
import re
from collections import defaultdict
from datetime import date
from pathlib import Path, PurePosixPath, PureWindowsPath

REQUIRED_FIELDS = (
    "relative_path", "sha256", "label", "group_id", "split",
    "visual_review", "label_review", "commercial_training_rights",
    "derivative_rights", "attribution_recorded", "source_reference",
    "reviewer", "review_date",
)
LABELS = {"Young Green", "Mature Green", "Yellow", "Brown"}
SPLITS = {"train", "validation", "test"}
YES_FIELDS = {
    "visual_review", "label_review", "commercial_training_rights",
    "derivative_rights", "attribution_recorded",
}
SHA256_RE = re.compile(r"^[0-9a-fA-F]{64}$")


def validate_manifest(path: Path) -> dict:
    issues = []
    rows = []
    try:
        with path.open("r", encoding="utf-8-sig", newline="") as stream:
            reader = csv.DictReader(stream)
            headers = reader.fieldnames or []
            if len(headers) != len(set(headers)):
                raise ValueError("duplicate CSV column names are not allowed")
            missing = [field for field in REQUIRED_FIELDS if field not in headers]
            if missing:
                raise ValueError("missing required columns: " + ", ".join(missing))
            for line_number, raw in enumerate(reader, start=2):
                row = {key: (value or "").strip() for key, value in raw.items() if key}
                row["_line"] = line_number
                rows.append(row)
    except (OSError, csv.Error) as exc:
        raise ValueError(f"cannot read CSV manifest: {exc}") from exc

    if not rows:
        issues.append("manifest_has_no_reviewed_records")

    groups = defaultdict(set)
    hashes = defaultdict(list)
    seen_paths = set()

    for row in rows:
        line = row["_line"]
        def fail(code: str) -> None:
            issues.append(f"line_{line}:{code}")

        for field in REQUIRED_FIELDS:
            if not row.get(field):
                fail(f"missing_{field}")

        relative_path = row.get("relative_path", "")
        posix_path = PurePosixPath(relative_path)
        windows_path = PureWindowsPath(relative_path)
        if (relative_path and (posix_path.is_absolute() or windows_path.is_absolute()
                               or windows_path.drive or ".." in posix_path.parts
                               or ".." in windows_path.parts or "\\" in relative_path)):
            fail("unsafe_relative_path")
        if relative_path in seen_paths and relative_path:
            fail("duplicate_relative_path")
        seen_paths.add(relative_path)

        digest = row.get("sha256", "")
        if digest and not SHA256_RE.fullmatch(digest):
            fail("invalid_sha256")
        elif digest:
            hashes[digest.lower()].append(line)

        label = row.get("label", "")
        if label and label not in LABELS:
            fail("unknown_label")

        group_id = row.get("group_id", "")
        split = row.get("split", "")
        if split and split not in SPLITS:
            fail("invalid_split")
        if group_id and split in SPLITS:
            groups[group_id].add(split)

        for field in YES_FIELDS:
            if row.get(field) != "YES":
                fail(f"{field}_not_affirmed")

        review_date = row.get("review_date", "")
        if review_date:
            try:
                date.fromisoformat(review_date)
            except ValueError:
                fail("review_date_not_iso")

    for group_id, assigned_splits in groups.items():
        if len(assigned_splits) > 1:
            issues.append("group_leakage:" + group_id)

    for digest, line_numbers in hashes.items():
        if len(line_numbers) > 1:
            issues.append("duplicate_sha256:" + digest + ":lines_" +
                          ",".join(str(number) for number in line_numbers))

    passed = not issues and bool(rows)
    return {
        "schema": "pui89-coconut-review-manifest-gate-v1",
        "manifest": path.name,
        "record_count": len(rows),
        "issue_count": len(issues),
        "issues": issues,
        "human_evidence_fields_complete": passed,
        "candidate_ready_for_founder_approval": passed,
        "founder_approval_recorded": False,
        "training_approved": False,
        "training_ready": False,
        "limitations": [
            "YES values are declarations requiring independent evidence review.",
            "This checker does not verify source licences, image contents, labels, or reviewer identity.",
            "Group IDs must represent the strongest available orchard/tree/capture-session grouping.",
            "A clean result is only a candidate for Founder review; it never authorizes training."
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path, help="Human-reviewed CSV manifest")
    parser.add_argument("--output", type=Path, help="Optional JSON report path")
    args = parser.parse_args()
    try:
        report = validate_manifest(args.manifest)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    rendered = json.dumps(report, indent=2, ensure_ascii=False) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered, end="")
    return 0 if report["candidate_ready_for_founder_approval"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
