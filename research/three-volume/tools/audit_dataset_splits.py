#!/usr/bin/env python3
"""Audit JSONL synthetic scene records for duplicate IDs, hash drift and family leakage."""
from __future__ import annotations
import argparse, hashlib, json
from collections import Counter, defaultdict
from pathlib import Path

def canonical_digest(record):
    payload = dict(record)
    claimed = payload.pop("record_sha256", None)
    return hashlib.sha256(json.dumps(payload, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()).hexdigest(), claimed

def audit(path):
    errors, ids, family_splits = [], set(), defaultdict(set)
    counts, classes = Counter(), Counter()
    with Path(path).open(encoding="utf-8") as stream:
        for line_no, line in enumerate(stream, 1):
            if not line.strip():
                continue
            try:
                record = json.loads(line)
                required = ("scene_id", "scene_family_id", "object_id", "split", "appearance_class", "record_sha256")
                missing = [key for key in required if key not in record]
                if missing:
                    errors.append(f"line {line_no}: missing {','.join(missing)}")
                    continue
                rid = (record["scene_id"], record["object_id"])
                if rid in ids:
                    errors.append(f"line {line_no}: duplicate scene/object {rid}")
                ids.add(rid)
                family_splits[record["scene_family_id"]].add(record["split"])
                counts[record["split"]] += 1
                classes[str(record["appearance_class"])] += 1
                actual, claimed = canonical_digest(record)
                if actual != claimed:
                    errors.append(f"line {line_no}: record_sha256 mismatch")
                if record["split"] not in {"train", "validation", "test"}:
                    errors.append(f"line {line_no}: invalid split")
            except (json.JSONDecodeError, TypeError, ValueError) as exc:
                errors.append(f"line {line_no}: invalid JSON/record: {exc}")
    for family, splits in family_splits.items():
        if len(splits) != 1:
            errors.append(f"family {family} crosses splits: {sorted(splits)}")
    for required in ("train", "validation", "test"):
        if counts[required] == 0:
            errors.append(f"missing split: {required}")
    return {"records": len(ids), "split_counts": dict(counts), "class_counts": dict(classes), "families": len(family_splits), "errors": errors, "passed": not errors}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("jsonl", type=Path)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    result = audit(args.jsonl)
    output = json.dumps(result, indent=2, sort_keys=True)
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(output + "\n", encoding="utf-8")
    print(output)
    return 0 if result["passed"] else 2

if __name__ == "__main__":
    raise SystemExit(main())
