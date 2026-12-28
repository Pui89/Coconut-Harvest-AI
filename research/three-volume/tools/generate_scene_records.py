#!/usr/bin/env python3
"""Generate deterministic procedural scene metadata (not rendered images)."""
from __future__ import annotations
import argparse, hashlib, json, random
from pathlib import Path

CLASSES = ("young_green", "mature_green", "yellow", "brown_aging")
VERSION = "pui89-scene-metadata-0.1.0"
RULE_VERSION = "appearance-code-map-1.0"

def digest(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()).hexdigest()

def family_split(family_id):
    bucket = int(hashlib.sha256(family_id.encode()).hexdigest()[:8], 16) % 100
    return "train" if bucket < 80 else ("validation" if bucket < 90 else "test")

def generate(count=1000, seed=20261228):
    if count < 1 or seed < 0:
        raise ValueError("count must be positive and seed non-negative")
    rng = random.Random(seed)
    records = []
    # Families, not individual records, define the split to prevent sibling leakage.
    for index in range(count):
        family_number = index // 5
        family_id = f"family-{seed}-{family_number:06d}"
        scene_id = f"scene-{seed}-{index:08d}"
        object_id = f"bunch-{index:08d}"
        code = rng.choice(CLASSES + ("unknown",))
        label = None if code == "unknown" else code
        position = [round(rng.uniform(-15, 15), 4), round(rng.uniform(-15, 15), 4), round(rng.uniform(2, 25), 4)]
        record = {
            "schema_version": "pui89-coconut-scene-1.0",
            "source_type": "simulator",\n            "simulator_version": VERSION,
            "generator_version": VERSION,
            "seed": seed,
            "scene_id": scene_id,
            "scene_family_id": family_id,
            "split": family_split(family_id),
            "object_id": object_id,
            "appearance_code": code,
            "appearance_class": label,
            "appearance_status": "UNKNOWN" if label is None else "classified",
            "label_rule_version": RULE_VERSION,
            "position_3d_m": position,
            "coordinate_frame": "world_ENU_m",
            "tree_height_m": round(rng.uniform(5, 30), 3),
            "occlusion_fraction": round(rng.uniform(0, 1), 4),
            "illumination_level": round(rng.uniform(0, 1), 4),
            "camera_range_m": round(rng.uniform(1, 30), 3),
            "seed_family": family_id
        }
        record["record_sha256"] = digest(record)
        records.append(record)
    return records

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--count", type=int, default=1000)
    parser.add_argument("--seed", type=int, default=20261228)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    records = generate(args.count, args.seed)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8") as stream:
        for record in records:
            stream.write(json.dumps(record, sort_keys=True, separators=(",", ":")) + "\n")
    print(json.dumps({"records": len(records), "output": str(args.output), "generator_version": VERSION}, sort_keys=True))

if __name__ == "__main__":
    main()
