#!/usr/bin/env python3
"""Generate deterministic, source-linked visual evidence plates for C01-C03.

Run from repository root:
python research/three-volume/tools/generate_submission_visual_plates.py \
  --output-dir research/three-volume/submission/generated_plates \
  --source-commit "$(git rev-parse HEAD)"

This script uses the existing renderer, depth localizer, covariance propagator,
hazard schedule generator and paired planner implementations. The generated
examples are illustrative simulator outputs, not replacements for full-run
benchmark evidence or physical validation.
"""
from __future__ import annotations
import argparse, hashlib, json, math
from pathlib import Path
from xml.sax.saxutils import escape

from coconut_3d_scene import render_scene
from render_nuisance import apply_nuisance
from depth_component_localization import localize_depth_components
from pose_uncertainty import propagate_pixel_depth_covariance
from run_v3_planner_comparison import _scenario, _collides
from grid_hazard_planner import plan as static_plan
from time_expanded_hazard_planner import plan_time_expanded
from orchard_hazard_3d import generate_hazard_schedule
from run_dynamic_retreat_campaign import run_campaign as run_retreat_campaign

def write_ppm(path, pixels):
    h, w = len(pixels), len(pixels[0])
    with path.open("w", encoding="ascii", newline="\n") as f:
        f.write(f"P3\n{w} {h}\n255\n")
        for row in pixels:
            f.write(" ".join(f"{r} {g} {b}" for r, g, b in row) + "\n")

def write_pgm(path, pixels, maxval):
    h, w = len(pixels), len(pixels[0])
    with path.open("w", encoding="ascii", newline="\n") as f:
        f.write(f"P2\n{w} {h}\n{maxval}\n")
        for row in pixels:
            f.write(" ".join(str(v) for v in row) + "\n")

def rgb_svg(path, pixels, title):
    h, w = len(pixels), len(pixels[0])
    rects = []
    for y, row in enumerate(pixels):
        for x, (r, g, b) in enumerate(row):
            rects.append(f'<rect x="{x}" y="{y}" width="1" height="1" fill="rgb({r},{g},{b})"/>')
    path.write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w*4}" height="{h*4}" viewBox="0 0 {w} {h}">'
        f'<title>{escape(title)}</title>{"".join(rects)}</svg>\n', encoding="utf-8")

def scalar_svg(path, grid, title, kind):
    h, w = len(grid), len(grid[0])
    rects = []
    vals = [v for row in grid for v in row if v is not None and v > 0]
    vmax = max(vals, default=1)
    for y, row in enumerate(grid):
        for x, v in enumerate(row):
            if kind == "mask":
                if v == 0: color = "#e8e8e8"
                elif v == 950: color = "#555555"
                else: color = "#2b78b8"
            else:
                q = 0 if v is None or v <= 0 else max(0, min(255, int(255*v/vmax)))
                color = f"rgb({q},{q},{q})"
            rects.append(f'<rect x="{x}" y="{y}" width="1" height="1" fill="{color}"/>')
    path.write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w*4}" height="{h*4}" viewBox="0 0 {w} {h}">'
        f'<title>{escape(title)}</title>{"".join(rects)}</svg>\n', encoding="utf-8")

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def make_c01(root, seed):
    out = root / "C01"; out.mkdir(parents=True, exist_ok=True)
    intr = {"width": 80, "height": 60, "fx": 72.0, "fy": 72.0, "cx": 39.5, "cy": 29.5}
    cases = [
        ("baseline", 0.75, 0.00, 0.08),
        ("low_illumination", 0.20, 0.00, 0.08),
        ("high_illumination", 1.00, 0.00, 0.08),
        ("foreground_occlusion", 0.75, 0.24, 0.08),
    ]
    records = []
    for idx, (name, light, occ, texture) in enumerate(cases):
        sid = f"c01-plate-{seed}-{name}"
        cfg = {"scene_id": sid, "scene_family_id": f"c01-visual-family-{seed}",
               "seed": seed + idx, "width": 80, "height": 60, "intrinsics": intr,
               "trunk_z_m": 5.0,
               "fruits": [{"object_id": "fruit-1", "center_m": [0.0, 0.48, 3.8],
                           "radii_m": [0.22, 0.29, 0.20], "euler_xyz_rad": [0.2, -0.1, 0.3],
                           "appearance_class": "mature_green", "appearance_hue_center": 0.27}]}
        base = render_scene(cfg)
        scene = apply_nuisance(base, illumination_level=light, occlusion_fraction=occ,
                               texture_strength=texture, seed=seed + idx)
        rgb = out / f"{name}.ppm"; depth = out / f"{name}.depth.pgm"
        mask = out / f"{name}.mask.pgm"; gt = out / f"{name}.ground_truth.json"
        write_ppm(rgb, scene["rgb"])
        write_pgm(depth, [[0 if z <= 0 else min(65535, max(1, round(z*1000))) for z in row]
                          for row in scene["depth_m"]], 65535)
        write_pgm(mask, scene["instance_id"], 950)
        rgb_svg(out / f"{name}.rgb.svg", scene["rgb"], f"C01 {name} RGB, seed={seed+idx}")
        scalar_svg(out / f"{name}.mask.svg", scene["instance_id"], f"C01 {name} instance mask", "mask")
        gt.write_text(json.dumps(scene["ground_truth"], indent=2, sort_keys=True)+"\n", encoding="utf-8")
        records.append({"case": name, "seed": seed+idx, "illumination": light,
                        "occlusion_fraction": occ, "texture_strength": texture,
                        "files": {p.name: sha(p) for p in (rgb, depth, mask, gt,
                                  out/f"{name}.rgb.svg", out/f"{name}.mask.svg")}})
    return records

def make_c02(root, seed):
    out = root / "C02"; out.mkdir(parents=True, exist_ok=True)
    width, height = 96, 72
    intr = {"width": width, "height": height, "fx": 85.0, "fy": 85.0, "cx": 47.5, "cy": 35.5}
    fruits = []
    for j, center in enumerate(([-0.38, -0.05, 3.7], [0.02, 0.08, 4.0], [0.40, -0.02, 4.3])):
        fruits.append({"object_id": f"fruit-{j+1}", "center_m": center,
                       "radii_m": [0.18, 0.23, 0.17], "euler_xyz_rad": [0.1*j, -0.08, 0.2*j],
                       "appearance_class": ("young_green", "mature_green", "yellow")[j]})
    scene = render_scene({"scene_id": f"c02-plate-{seed}", "scene_family_id": f"c02-visual-family-{seed}",
                          "seed": seed, "width": width, "height": height, "intrinsics": intr,
                          "trunk_z_m": 5.2, "fruits": fruits})
    scene = apply_nuisance(scene, illumination_level=0.75, occlusion_fraction=0.08,
                           texture_strength=0.05, seed=seed)
    import random
    rng = random.Random(seed)
    depth = []
    for row in scene["depth_m"]:
        drow = []
        for z in row:
            if z > 0 and rng.random() < 0.05: drow.append(0.0)
            elif z > 0: drow.append(max(0.05, z + rng.gauss(0, 0.005)))
            else: drow.append(0.0)
        depth.append(drow)
    proposals = localize_depth_components(depth, intr, depth_jump_abs_m=0.025,
        depth_jump_rel=0.02, min_component_pixels=6, max_component_pixels=1200,
        expected_depth_range_m=[2.5, 5.5])
    gt = scene["ground_truth"]
    rgb = out / "rgb.ppm"; dep = out / "depth_noisy.pgm"; mask = out / "instance_mask.pgm"
    write_ppm(rgb, scene["rgb"])
    write_pgm(dep, [[0 if z <= 0 else min(65535, max(1, round(z*1000))) for z in row]
                    for row in depth], 65535)
    write_pgm(mask, scene["instance_id"], 950)
    rgb_svg(out / "rgb.svg", scene["rgb"], f"C02 RGB, seed={seed}")
    scalar_svg(out / "depth.svg", depth, f"C02 noisy depth, seed={seed}", "depth")
    scalar_svg(out / "instance_mask.svg", scene["instance_id"], "C02 simulator instance mask", "mask")
    coords = [{"object_id": o["object_id"], "instance_id": o["instance_id"],
               "ground_truth_camera_xyz_m": o["center_camera_xyz_m"],
               "bbox_xyxy_pixels": o["bbox_xyxy_pixels"]} for o in gt["objects"]]
    uncertainty_examples = []
    for cand in proposals.get("candidates", []):
        x0, y0, x1, y1 = cand["bbox_xyxy"]
        u, v, z = (x0+x1)/2.0, (y0+y1)/2.0, cand["median_depth_m"]
        cov = propagate_pixel_depth_covariance(u, v, z, intr,
            {"u":0.25, "v":0.25, "z":0.005**2, "fx":0.04, "fy":0.04, "cx":0.04, "cy":0.04})
        uncertainty_examples.append({"bbox_xyxy":cand["bbox_xyxy"],
            "estimate_xyz_m":cov["position_m"], "standard_deviation_m":cov["standard_deviation_m"],
            "method":cov["method"], "limitations":cov["limitations"]})
    payload = {"seed": seed, "intrinsics": intr, "coordinate_frame": gt["coordinate_frame"],
               "ground_truth_objects": coords, "depth_only_proposals": proposals,
               "first_order_covariance_examples": uncertainty_examples,
               "warning": "One deterministic illustrative scene, not the held-out benchmark aggregate.",
               "limitations": ["synthetic point-splat depth", "depth noise/dropout are illustrative",
                              "proposals may include trunk/frond clutter", "no robot reachability claim"]}
    jp = out / "scene_and_proposals.json"
    jp.write_text(json.dumps(payload, indent=2, sort_keys=True)+"\n", encoding="utf-8")
    return {"seed": seed, "files": {p.name: sha(p) for p in (rgb, dep, mask, jp,
            out/"rgb.svg", out/"depth.svg", out/"instance_mask.svg")}}

def make_c03(root, seed):
    out = root / "C03"; out.mkdir(parents=True, exist_ok=True)
    grid, start, goal, schedule = _scenario(0, seed)
    static = static_plan(grid, start, goal)
    wait = plan_time_expanded(grid, start, goal, schedule, horizon=len(schedule)-1, allow_wait=True)
    stat_path = static.get("path", [])
    wait_path = [[p["x"], p["y"]] for p in wait.get("path", [])]
    hazard = generate_hazard_schedule(f"c03-visual-family-{seed}", seed, horizon=20, dt_s=0.25)
    retreat = run_retreat_campaign(count=1, seed=seed)
    data = {"seed": seed, "grid_start": start, "grid_goal": goal, "static_astar": static,
            "time_expanded_astar_with_wait": wait, "static_path_dynamic_collision": _collides(stat_path, schedule),
            "time_expanded_path_dynamic_collision": _collides(wait_path, schedule),
            "hazard_schedule_3d": hazard, "one_scenario_retreat_campaign": {
                k: retreat[k] for k in ("seed", "scenarios", "dense_reference_collision_scenarios",
                                        "verified_retreat_scenarios", "stop_hold_scenarios",
                                        "false_safe_count_against_dense_reference", "limitations")}}
    jp = out / "planner_hazard_evidence.json"
    jp.write_text(json.dumps(data, indent=2, sort_keys=True)+"\n", encoding="utf-8")
    # Draw the exact paired grid paths returned by the source planners.
    cell, ox, oy = 42, 30, 35
    w, h = len(grid[0]), len(grid)
    elems = [f'<rect width="{w*cell}" height="{h*cell}" fill="#fafafa"/>']
    for y,row in enumerate(grid):
        for x,blocked in enumerate(row):
            if blocked: elems.append(f'<rect x="{ox+x*cell}" y="{oy+y*cell}" width="{cell}" height="{cell}" fill="#555"/>')
    for x,y in schedule[1]:
        elems.append(f'<rect x="{ox+x*cell+8}" y="{oy+y*cell+8}" width="26" height="26" fill="#d55" opacity=".8"/>')
    def poly(path, color):
        if not path: return ""
        pts=" ".join(f"{ox+x*cell+cell/2},{oy+y*cell+cell/2}" for x,y in path)
        return f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>'
    elems += [poly(stat_path, "#245a9a"), poly(wait_path, "#23834a")]
    elems += [f'<text x="{ox+start[0]*cell}" y="{oy+h*cell+28}" font-size="13">start</text>',
              f'<text x="{ox+goal[0]*cell}" y="{oy+h*cell+28}" font-size="13">goal</text>']
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{w*cell+60}" height="{h*cell+90}" viewBox="0 0 {w*cell+60} {h*cell+90}"><title>C03 paired planner paths from source functions, seed={seed}</title>{"".join(elems)}<text x="30" y="20" font-size="14">Static A* (blue) vs time-expanded with waiting (green); red = dynamic occupancy at t=1</text></svg>\n'
    sp = out / "paired_planner_paths.svg"; sp.write_text(svg, encoding="utf-8")
    return {"seed": seed, "files": {p.name: sha(p) for p in (jp, sp)},
            "static_collision": data["static_path_dynamic_collision"],
            "time_expanded_collision": data["time_expanded_path_dynamic_collision"]}

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--output-dir", type=Path, required=True)
    ap.add_argument("--source-commit", required=True)
    ap.add_argument("--seed", type=int, default=20270101)
    a = ap.parse_args()
    a.output_dir.mkdir(parents=True, exist_ok=True)
    results = {"source_commit": a.source_commit, "master_seed": a.seed,
               "renderer": "coconut_3d_scene.render_scene + render_nuisance.apply_nuisance",
               "C01": make_c01(a.output_dir, a.seed),
               "C02": make_c02(a.output_dir, a.seed+100),
               "C03": make_c03(a.output_dir, a.seed+200)}
    manifest = a.output_dir / "visual_evidence_manifest.json"
    manifest.write_text(json.dumps(results, indent=2, sort_keys=True)+"\n", encoding="utf-8")
    print(json.dumps({"manifest": str(manifest), "results": results}, indent=2, sort_keys=True))

if __name__ == "__main__":
    main()
