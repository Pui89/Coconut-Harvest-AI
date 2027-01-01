#!/usr/bin/env python3
"""Dependency-free deterministic toy renderer for synthetic coconut appearance.

Outputs ASCII PPM RGB, PGM depth (millimetres; zero=background), and PGM
instance mask. This is a 2D orthographic/procedural proxy, NOT a physical
camera renderer, photorealistic orchard, calibrated sensor, or robot simulator.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import math
import random
from pathlib import Path

WIDTH = HEIGHT = 64
PALETTES = {
    "young_green": (65, 180, 75),
    "mature_green": (30, 125, 55),
    "yellow": (225, 190, 45),
    "brown_aging": (125, 75, 38),
    "unknown": (130, 130, 130),
}

def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()

def line(points, x0, y0, x1, y1, color, mask_value=0):
    dx, dy = abs(x1-x0), abs(y1-y0)
    sx, sy = (1 if x0 < x1 else -1), (1 if y0 < y1 else -1)
    err = dx-dy
    while True:
        if 0 <= x0 < WIDTH and 0 <= y0 < HEIGHT:
            points[y0][x0] = color
        if x0 == x1 and y0 == y1:
            break
        e2 = 2*err
        if e2 > -dy:
            err -= dy
            x0 += sx
        if e2 < dx:
            err += dx
            y0 += sy

def render(record):
    rng = random.Random(int(record["seed"]) ^ int(hashlib.sha256(record["scene_id"].encode()).hexdigest()[:8], 16))
    sky = [[(int(150 + y*0.55), int(190 + y*0.35), int(210 + y*0.25)) for _ in range(WIDTH)] for y in range(HEIGHT)]
    depth = [[0 for _ in range(WIDTH)] for _ in range(HEIGHT)]
    mask = [[0 for _ in range(WIDTH)] for _ in range(HEIGHT)]
    fruit = record.get("appearance_code", "unknown")
    base = PALETTES.get(fruit, PALETTES["unknown"])
    x = max(17, min(47, 32 + int(record["position_3d_m"][0] * 0.55)))
    y = max(18, min(48, 34 - int(record["position_3d_m"][1] * 0.35)))
    rx, ry = rng.randint(7, 10), rng.randint(9, 12)
    range_mm = max(1, min(65535, int(float(record["camera_range_m"]) * 1000)))
    # Frond-like lines are context only; the instance mask labels the fruit.
    for k in range(5):
        ex = max(0, min(63, x + (k-2)*rng.randint(7, 12)))
        ey = max(0, y - rng.randint(14, 24))
        line(sky, x, y-ry+2, ex, ey, (35, 105+rng.randint(0,45), 45))
    for py in range(max(0,y-ry), min(HEIGHT,y+ry+1)):
        for px in range(max(0,x-rx), min(WIDTH,x+rx+1)):
            nx, ny = (px-x)/rx, (py-y)/ry
            r2 = nx*nx + ny*ny
            if r2 <= 1:
                shade = max(0.55, 1.0 - 0.22*r2 - 0.12*nx)
                sky[py][px] = tuple(max(0,min(255,int(c*shade))) for c in base)
                depth[py][px] = range_mm
                mask[py][px] = 1
    return sky, depth, mask

def write_ppm(path, pixels):
    with path.open("w", encoding="ascii", newline="\n") as f:
        f.write(f"P3\n{WIDTH} {HEIGHT}\n255\n")
        for row in pixels:
            f.write(" ".join(f"{r} {g} {b}" for r,g,b in row) + "\n")

def write_pgm(path, pixels, maxval):
    with path.open("w", encoding="ascii", newline="\n") as f:
        f.write(f"P2\n{WIDTH} {HEIGHT}\n{maxval}\n")
        for row in pixels:
            f.write(" ".join(str(v) for v in row) + "\n")

def render_jsonl(source: Path, output: Path):
    output.mkdir(parents=True, exist_ok=True)
    manifest = []
    for line_no, line_text in enumerate(source.read_text(encoding="utf-8").splitlines(), 1):
        if not line_text.strip():
            continue
        record = json.loads(line_text)
        for key in ("scene_id", "seed", "position_3d_m", "camera_range_m", "appearance_code"):
            if key not in record:
                raise ValueError(f"line {line_no}: missing {key}")
        scene_id = str(record["scene_id"])
        if not scene_id or Path(scene_id).name != scene_id or scene_id in {".", ".."}:
            raise ValueError(f"line {line_no}: unsafe scene_id")
        rgb, depth, mask = render(record)
        paths = {
            "rgb": output / f"{scene_id}.ppm",
            "depth": output / f"{scene_id}.depth.pgm",
            "instance_mask": output / f"{scene_id}.mask.pgm",
        }
        write_ppm(paths["rgb"], rgb)
        write_pgm(paths["depth"], depth, 65535)
        write_pgm(paths["instance_mask"], mask, 1)
        manifest.append({
            "scene_id": scene_id,
            "appearance_code": record["appearance_code"],
            "renderer": "pui89-toy-orthographic-2d-0.1.0",
            "limitations": ["2D procedural proxy", "not calibrated RGB-D", "not photorealistic", "not physical reachability evidence"],
            "files": {name: {"path": path.name, "sha256": sha256(path)} for name,path in paths.items()},
        })
    manifest_path = output / "render_manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return {"scenes_rendered": len(manifest), "manifest": str(manifest_path), "renderer": "pui89-toy-orthographic-2d-0.1.0"}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("jsonl", type=Path)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    print(json.dumps(render_jsonl(args.jsonl, args.output_dir), sort_keys=True))

if __name__ == "__main__":
    main()
