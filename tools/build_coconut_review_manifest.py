#!/usr/bin/env python3
"""Convert a ZIP audit JSON into an unapproved human-review CSV manifest.

This utility copies only inventory metadata. It never assigns labels, groups,
splits, rights declarations, reviewers, or training approval.
"""
from __future__ import annotations

import argparse
import csv
import json
import re
from pathlib import Path, PurePosixPath, PureWindowsPath

SCHEMA = "pui89-coconut-archive-intake-audit-v1"
FIELDS = [
    "relative_path", "sha256", "label", "group_id", "split",
    "visual_review", "label_review", "commercial_training_rights",
    "derivative_rights", "attribution_recorded", "source_reference",
    "reviewer", "review_date", "archive_file_size", "archive_width",
    "archive_height", "archive_issues",
]
SHA256_RE = re.compile(r"^[0-9a-fA-F]{64}$")


def safe_archive_path(value: str) -> bool:
    if not isinstance(value, str) or not value or "\\" in value:
        return False
    posix = PurePosixPath(value)
    windows = PureWindowsPath(value)
    return not (
        posix.is_absolute() or windows.is_absolute() or windows.drive
        or ".." in posix.parts or ".." in windows.parts
        or (posix.parts and ":" in posix.parts[0])
    )


def build_manifest(audit_path: Path, output_path: Path) -> dict:
    with audit_path.open("r", encoding="utf-8") as stream:
        audit = json.load(stream)
    if not isinstance(audit, dict):
        raise ValueError("audit JSON root must be an object")
    if audit.get("schema") != SCHEMA:
        raise ValueError("unsupported archive audit schema")
    files = audit.get("files")
    if not isinstance(files, list):
        raise ValueError("audit JSON must contain a files list")

    rows = []
    skipped = []
    seen_paths = set()
    for index, item in enumerate(files):
        if not isinstance(item, dict) or item.get("media_candidate") is not True:
            continue
        path = item.get("archive_path", "")
        digest = item.get("sha256", "")
        if not safe_archive_path(path):
            skipped.append({"index": index, "reason": "unsafe_or_empty_archive_path"})
            continue
        if path in seen_paths:
            skipped.append({"index": index, "reason": "duplicate_archive_path"})
            continue
        if not isinstance(digest, str) or not SHA256_RE.fullmatch(digest):
            skipped.append({"index": index, "reason": "missing_or_invalid_sha256"})
            continue
        raw_issues = item.get("issues", [])
        if not isinstance(raw_issues, list):
            raw_issues = ["invalid_issue_metadata"]
        seen_paths.add(path)
        row = {field: "" for field in FIELDS}
        row.update({
            "relative_path": path,
            "sha256": digest.lower(),
            "archive_file_size": item.get("file_size", ""),
            "archive_width": item.get("width") if item.get("width") is not None else "",
            "archive_height": item.get("height") if item.get("height") is not None else "",
            "archive_issues": ";".join(str(issue) for issue in raw_issues),
        })
        rows.append(row)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=FIELDS, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)

    return {
        "schema": "pui89-coconut-review-manifest-build-v1",
        "source_audit": audit_path.name,
        "output_manifest": output_path.name,
        "image_rows_created": len(rows),
        "records_skipped": len(skipped),
        "skipped_records": skipped,
        "review_fields_left_blank": [
            "label", "group_id", "split", "visual_review", "label_review",
            "commercial_training_rights", "derivative_rights",
            "attribution_recorded", "source_reference", "reviewer", "review_date",
        ],
        "founder_approval_recorded": False,
        "training_approved": False,
        "training_ready": False,
        "limitations": [
            "Audit metadata does not establish licence or commercial training rights.",
            "No visual labels, grouping, or train/validation/test split is inferred.",
            "Rows require human evidence review before the manifest validator can pass.",
            "This tool never authorizes or starts model training.",
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("audit_json", type=Path, help="JSON produced by inspect_coconut_archive.py")
    parser.add_argument("--output", type=Path, required=True, help="Review CSV destination")
    args = parser.parse_args()
    try:
        report = build_manifest(args.audit_json, args.output)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
