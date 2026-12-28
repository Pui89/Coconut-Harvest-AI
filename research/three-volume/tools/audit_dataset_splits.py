#!/usr/bin/env python3
"""Audit JSONL synthetic scene records for schema contract, hashes and split leakage."""
from __future__ import annotations
import argparse, hashlib, json, math
from collections import Counter, defaultdict
from pathlib import Path

CLASSES = {"young_green", "mature_green", "yellow", "brown_aging"}

def canonical_digest(record):
    payload = dict(record)
    claimed = payload.pop("record_sha256", None)
    return hashlib.sha256(json.dumps(payload, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()).hexdigest(), claimed

def finite_number(value):
    return not isinstance(value, bool) and isinstance(value, (int, float)) and math.isfinite(value)

def audit(path):
    errors, ids, family_splits = [], set(), defaultdict(set)
    counts, classes = Counter(), Counter()
    with Path(path).open(encoding="utf-8") as stream:
        for line_no, line in enumerate(stream, 1):
            if not line.strip():
                continue
            try:
                record = json.loads(line)
                if not isinstance(record, dict):
                    errors.append(f"line {line_no}: record must be an object")
                    continue
                required = (
                    "schema_version", "source_type", "generator_version", "simulator_version",
                    "seed", "scene_id", "scene_family_id", "split", "object_id",
                    "appearance_code", "appearance_class", "appearance_status",
                    "label_rule_version", "position_3d_m", "coordinate_frame", "record_sha256",
                    "tree_height_m", "occlusion_fraction", "illumination_level", "camera_range_m"
                )
                missing = [key for key in required if key not in record]
                if missing:
                    errors.append(f"line {line_no}: missing {','.join(missing)}")
                    continue
                if record["schema_version"] != "pui89-coconut-scene-1.0" or record["source_type"] != "simulator":
                    errors.append(f"line {line_no}: unsupported schema/source_type")
                for field in ("generator_version", "simulator_version", "scene_id", "scene_family_id", "object_id", "label_rule_version", "coordinate_frame"):
                    if not isinstance(record[field], str) or not record[field].strip():
                        errors.append(f"line {line_no}: invalid {field}")
                if isinstance(record["seed"], bool) or not isinstance(record["seed"], int) or record["seed"] < 0:
                    errors.append(f"line {line_no}: invalid seed")
                code = record["appearance_code"]
                expected_label = None if code == "unknown" else code
                if code not in CLASSES | {"unknown"} or record["appearance_class"] != expected_label:
                    errors.append(f"line {line_no}: appearance label does not match simulator appearance code")
                expected_status = "UNKNOWN" if expected_label is None else "classified"
                if record["appearance_status"] != expected_status:
                    errors.append(f"line {line_no}: inconsistent appearance status")
                position = record["position_3d_m"]
                if not isinstance(position, list) or len(position) != 3 or any(not finite_number(v) for v in position):
                    errors.append(f"line {line_no}: invalid 3D position")
                for field in ("occlusion_fraction", "illumination_level"):
                    if not finite_number(record[field]) or not 0 <= record[field] <= 1:
                        errors.append(f"line {line_no}: invalid {field}")
                for field in ("tree_height_m", "camera_range_m"):
                    if not finite_number(record[field]) or record[field] <= 0:
                        errors.append(f"line {line_no}: invalid {field}")
                if record.get("seed_family", record["scene_family_id"]) != record["scene_family_id"]:
                    errors.append(f"line {line_no}: seed_family must equal scene_family_id")
                rid = (record["scene_id"], record["object_id"])
                if rid in ids:
                    errors.append(f"line {line_no}: duplicate scene/object {rid}")
                ids.add(rid)
                family_splits[record["scene_family_id"]].add(record["split"])
                bucket = int(hashlib.sha256(record["scene_family_id"].encode()).hexdigest()[:8], 16) % 100
                expected_split = "train" if bucket < 80 else ("validation" if bucket < 90 else "test")
                if record["split"] != expected_split:
                    errors.append(f"line {line_no}: split does not match deterministic family assignment")
                counts[record["split"]] += 1
                classes[str(record["appearance_class"])] += 1
                actual, claimed = canonical_digest(record)
                if actual != claimed:
                    errors.append(f"line {line_no}: record_sha256 mismatch")
                if record["split"] not in {"train", "validation", "test"}:
                    errors.append(f"line {line_no}: invalid split")
            except (json.JSONDecodeError, TypeError, ValueError, AttributeError) as exc:
                errors.append(f"line {line_no}: invalid JSON/record: {exc}")
    for family, splits in family_splits.items():
        if len(splits) != 1:
            errors.append(f"family {family} crosses splits: {sorted(splits)}")
    for required_split in ("train", "validation", "test"):
        if counts[required_split] == 0:
            errors.append(f"missing split: {required_split}")
    return {"records": len(ids), "split_counts": dict(counts), "class_counts": dict(classes),
            "families": len(family_splits), "errors": errors, "passed": not errors}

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
