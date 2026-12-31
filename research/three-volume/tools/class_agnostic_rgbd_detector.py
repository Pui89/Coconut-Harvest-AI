#!/usr/bin/env python3
"""Class-agnostic RGB-D fruit proposal baseline.

Inference consumes RGB and depth only. It never reads simulator instance masks,
object IDs, labels, or ground-truth geometry. The depth interval is a declared
synthetic-scene prior, not a real orchard operating range.
"""
from __future__ import annotations
import math


def _valid_rgbd(rgb, depth_m):
    if not isinstance(rgb, list) or not rgb or not isinstance(rgb[0], list) or not rgb[0]:
        raise ValueError("rgb must be a non-empty image")
    h, w = len(rgb), len(rgb[0])
    if not isinstance(depth_m, list) or len(depth_m) != h:
        raise ValueError("RGB and depth dimensions must match")
    if any(not isinstance(row, list) or len(row) != w for row in rgb + depth_m):
        raise ValueError("RGB and depth images must be rectangular and equal-sized")
    for row in rgb:
        for pixel in row:
            if (not isinstance(pixel, (list, tuple)) or len(pixel) != 3 or
                any(isinstance(v, bool) or not isinstance(v, int) or not 0 <= v <= 255 for v in pixel)):
                raise ValueError("RGB pixels must be integer triples in [0,255]")
    for row in depth_m:
        for z in row:
            if isinstance(z, bool) or not isinstance(z, (int, float)) or not math.isfinite(float(z)) or z < 0:
                raise ValueError("depth must be finite and non-negative; zero means invalid")
    return h, w


def detect_fruit_candidates(rgb, depth_m, *, min_depth_m=2.5, max_depth_m=4.7,
                            min_saturation=0.16, min_pixels=8, max_pixels=1200,
                            max_neighbor_depth_jump_m=0.12):
    """Return sorted RGB-D connected-component proposals without truth masks."""
    h, w = _valid_rgbd(rgb, depth_m)
    for name, value in (("min_depth_m", min_depth_m), ("max_depth_m", max_depth_m),
                        ("min_saturation", min_saturation),
                        ("max_neighbor_depth_jump_m", max_neighbor_depth_jump_m)):
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(float(value)):
            raise ValueError(name + " must be finite numeric")
    if min_depth_m <= 0 or max_depth_m <= min_depth_m:
        raise ValueError("depth interval must satisfy 0 < min < max")
    if not 0 <= min_saturation <= 1 or max_neighbor_depth_jump_m < 0:
        raise ValueError("invalid saturation or depth-jump threshold")
    if any(isinstance(v, bool) or not isinstance(v, int) or v < 1 for v in (min_pixels, max_pixels)) or max_pixels < min_pixels:
        raise ValueError("pixel limits must be positive integers with max >= min")

    active = [[False] * w for _ in range(h)]
    for y in range(h):
        for x in range(w):
            z = float(depth_m[y][x])
            if not min_depth_m <= z <= max_depth_m:
                continue
            r, g, b = (v / 255.0 for v in rgb[y][x])
            hi, lo = max(r, g, b), min(r, g, b)
            saturation = 0.0 if hi <= 1e-12 else (hi - lo) / hi
            active[y][x] = saturation >= min_saturation

    visited = [[False] * w for _ in range(h)]
    proposals = []
    for y0 in range(h):
        for x0 in range(w):
            if not active[y0][x0] or visited[y0][x0]:
                continue
            stack = [(y0, x0)]
            visited[y0][x0] = True
            pixels = []
            while stack:
                y, x = stack.pop()
                pixels.append((y, x))
                z0 = float(depth_m[y][x])
                for dy in (-1, 0, 1):
                    for dx in (-1, 0, 1):
                        if dx == 0 and dy == 0:
                            continue
                        yy, xx = y + dy, x + dx
                        if not (0 <= yy < h and 0 <= xx < w) or visited[yy][xx] or not active[yy][xx]:
                            continue
                        if abs(float(depth_m[yy][xx]) - z0) <= max_neighbor_depth_jump_m:
                            visited[yy][xx] = True
                            stack.append((yy, xx))
            if not min_pixels <= len(pixels) <= max_pixels:
                continue
            xs = [x for _, x in pixels]
            ys = [y for y, _ in pixels]
            x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
            bw, bh = x1 - x0 + 1, y1 - y0 + 1
            aspect = bw / bh
            if not 0.45 <= aspect <= 2.2:
                continue
            fill_ratio = len(pixels) / max(1, bw * bh)
            if fill_ratio < 0.08:
                continue
            zs = sorted(float(depth_m[y][x]) for y, x in pixels)
            proposals.append({
                "bbox_xyxy": [x0, y0, x1, y1],
                "pixel_count": len(pixels),
                "median_depth_m": zs[len(zs) // 2],
                "aspect_ratio": aspect,
                "fill_ratio": fill_ratio,
                "score": fill_ratio,
            })
    proposals.sort(key=lambda p: (-p["pixel_count"], p["median_depth_m"], p["bbox_xyxy"]))
    return {"status": "proposals" if proposals else "no_proposals",
            "candidate_count": len(proposals), "candidates": proposals,
            "inference_inputs": ["rgb", "depth_m"],
            "forbidden_inputs_used": []}
