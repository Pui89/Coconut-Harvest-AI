#!/usr/bin/env python3
"""Structural QA for P01 annotation CSV; does not certify rights or biological truth."""
import argparse
import csv
import math
import sys
from pathlib import Path

LABELS = {"YOUNG_GREEN", "MATURE_GREEN", "YELLOW", "BROWN", "UNSURE", "OUT_OF_SCOPE", "DISPUTED"}
SPLITS = {"TRAIN", "VALIDATION", "TEST", "HOLD"}
ADJUDICATION_STATUSES = {"PENDING", "ADJUDICATED", "UNRESOLVED"}
REQUIRED_COLUMNS = {
    "batch_id", "sample_id", "fruit_id", "view_id", "parent_asset_id",
    "orchard_id_pseudonymous", "tree_id_pseudonymous", "split_group_id",
    "annotator_id_pseudonymous", "rubric_version", "label",
    "confidence_0_to_1", "evidence_observed", "evidence_ref",
    "annotation_status", "adjudicator_id_pseudonymous",
    "adjudication_status", "final_label", "split",
}
REQUIRED_VALUES = REQUIRED_COLUMNS - {"adjudicator_id_pseudonymous", "final_label"}
KEY = ("sample_id", "view_id", "annotator_id_pseudonymous")


def validate(rows):
    errors = []
    seen = set()
    groups = {}
    views = {}

    if not rows:
        return ["batch contains no annotation rows"]

    for line, row in enumerate(rows, 2):
        tag = "line {}".format(line)
        for field in REQUIRED_VALUES:
            if not (row.get(field) or "").strip():
                errors.append("{}: missing {}".format(tag, field))

        key = tuple((row.get(k) or "").strip() for k in KEY)
        if all(key) and key in seen:
            errors.append("{}: duplicate annotation key".format(tag))
        if all(key):
            seen.add(key)

        for field in ("label", "final_label"):
            value = (row.get(field) or "").strip()
            if value and value not in LABELS:
                errors.append("{}: invalid {} {}".format(tag, field, value))

        split = (row.get("split") or "").strip()
        if split and split not in SPLITS:
            errors.append("{}: invalid split {}".format(tag, split))

        confidence = (row.get("confidence_0_to_1") or "").strip()
        if confidence:
            try:
                value = float(confidence)
                if not math.isfinite(value) or not 0 <= value <= 1:
                    raise ValueError()
            except ValueError:
                errors.append("{}: confidence must be in [0,1]".format(tag))

        group = (row.get("split_group_id") or "").strip()
        if group and split:
            previous_split = groups.setdefault(group, split)
            if previous_split != split:
                errors.append("{}: split-group leakage {}".format(tag, group))

        status = (row.get("adjudication_status") or "").strip()
        adjudicator = (row.get("adjudicator_id_pseudonymous") or "").strip()
        annotator = (row.get("annotator_id_pseudonymous") or "").strip()
        final = (row.get("final_label") or "").strip()

        if status not in ADJUDICATION_STATUSES:
            errors.append("{}: invalid adjudication_status {}".format(tag, status))
        elif status == "PENDING":
            if adjudicator:
                errors.append("{}: pending adjudication must not name an adjudicator".format(tag))
            if final:
                errors.append("{}: pending adjudication must not set final_label".format(tag))
        elif status == "ADJUDICATED":
            if not adjudicator or adjudicator == annotator:
                errors.append("{}: adjudicator must be independent".format(tag))
            if not final:
                errors.append("{}: adjudicated case requires final_label".format(tag))
        elif status == "UNRESOLVED":
            if not adjudicator or adjudicator == annotator:
                errors.append("{}: adjudicator must be independent".format(tag))
            if final not in {"UNSURE", "DISPUTED"}:
                errors.append("{}: unresolved case must remain UNSURE or DISPUTED".format(tag))

        view = (
            (row.get("sample_id") or "").strip(),
            (row.get("view_id") or "").strip(),
        )
        if all(view):
            views.setdefault(view, []).append(row)

    for (sample, view), annotations in views.items():
        reviewers = {
            (row.get("annotator_id_pseudonymous") or "").strip()
            for row in annotations
        }
        reviewers.discard("")
        if len(reviewers) < 2:
            errors.append(
                "sample/view {}/{}: fewer than two reviewers".format(sample, view)
            )

    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", type=Path)
    args = parser.parse_args()
    try:
        with args.csv_path.open(newline="", encoding="utf-8-sig") as stream:
            reader = csv.DictReader(stream)
            missing = REQUIRED_COLUMNS - set(reader.fieldnames or [])
            if missing:
                print(
                    "FAIL: missing columns " + ", ".join(sorted(missing)),
                    file=sys.stderr,
                )
                return 2
            rows = list(reader)
    except OSError as error:
        print("FAIL: {}".format(error), file=sys.stderr)
        return 2

    errors = validate(rows)
    if errors:
        for error in errors:
            print("FAIL: " + error, file=sys.stderr)
        return 1

    print(
        "PASS: {} rows passed structural QA only; human review still required.".format(
            len(rows)
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
