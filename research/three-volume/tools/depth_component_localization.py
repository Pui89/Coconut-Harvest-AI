#!/usr/bin/env python3
"""Non-oracle depth-discontinuity connected-component localization baseline.

Uses only a depth image and camera intrinsics. It does not consume simulator
instance IDs, RGB masks, object labels, or point-cloud ground truth. Ambiguous
candidate sets abstain rather than silently selecting an object.
"""
from __future__ import annotations
import math
try:
    from .rgbd_camera_model import unproject_pixel
except ImportError:
    from rgbd_camera_model import unproject_pixel


def _finite(x):
    return not isinstance(x, bool) and isinstance(x, (int, float)) and math.isfinite(float(x))


def _median(values):
    s = sorted(values)
    n = len(s)
    return float(s[n // 2]) if n % 2 else (float(s[n // 2 - 1]) + float(s[n // 2])) / 2.0


def _validate_depth(depth_m):
    if not isinstance(depth_m, list) or not depth_m or not isinstance(depth_m[0], list) or not depth_m[0]:
        raise ValueError("depth image must be a non-empty matrix")
    width = len(depth_m[0])
    if any(not isinstance(row, list) or len(row) != width for row in depth_m):
        raise ValueError("depth image must be rectangular")
    for row in depth_m:
        for z in row:
            if isinstance(z, bool) or not isinstance(z, (int, float)):
                raise ValueError("depth values must be numeric; use 0 for invalid pixels")
            if math.isinf(float(z)):
                raise ValueError("infinite depth is invalid")
    return len(depth_m), width


def localize_depth_components(
    depth_m, intrinsics, *, depth_jump_abs_m=0.025, depth_jump_rel=0.015,
    min_component_pixels=3, max_component_pixels=None,
    expected_depth_range_m=None, min_valid_points=3,
):
    """Return depth-only connected components and a conservative target estimate.

    Neighbouring valid pixels join when their depth difference is no greater
    than abs_threshold + rel_threshold * min(depth_a, depth_b). A depth prior
    may filter components. Without a prior, exactly one qualifying component
    is required; multiple candidates produce an explicit ambiguous abstention.
    """
    h, w = _validate_depth(depth_m)
    unproject_pixel(0, 0, 1.0, intrinsics)  # validate the camera calibration contract even on empty frames
    for name, value in (("depth_jump_abs_m", depth_jump_abs_m), ("depth_jump_rel", depth_jump_rel)):
        if not _finite(value) or value < 0:
            raise ValueError(name + " must be finite and non-negative")
    for name, value in (("min_component_pixels", min_component_pixels), ("min_valid_points", min_valid_points)):
        if isinstance(value, bool) or not isinstance(value, int) or value < 1:
            raise ValueError(name + " must be a positive integer")
    if max_component_pixels is not None and (
        isinstance(max_component_pixels, bool) or not isinstance(max_component_pixels, int)
        or max_component_pixels < min_component_pixels
    ):
        raise ValueError("max_component_pixels must be >= min_component_pixels")
    if expected_depth_range_m is not None:
        if (not isinstance(expected_depth_range_m, (list, tuple)) or len(expected_depth_range_m) != 2
            or not all(_finite(x) for x in expected_depth_range_m)
            or expected_depth_range_m[0] <= 0 or expected_depth_range_m[1] < expected_depth_range_m[0]):
            raise ValueError("expected_depth_range_m must be a positive [min,max] interval")

    valid = [[_finite(z) and z > 0 for z in row] for row in depth_m]
    visited = [[False] * w for _ in range(h)]
    components = []
    neighbours = ((-1,0),(1,0),(0,-1),(0,1))
    for v in range(h):
        for u in range(w):
            if not valid[v][u] or visited[v][u]:
                continue
            stack = [(v,u)]
            visited[v][u] = True
            pixels = []
            while stack:
                y,x = stack.pop()
                pixels.append((y,x))
                z0 = float(depth_m[y][x])
                for dy,dx in neighbours:
                    yy,xx = y+dy,x+dx
                    if yy < 0 or yy >= h or xx < 0 or xx >= w or visited[yy][xx] or not valid[yy][xx]:
                        continue
                    z1 = float(depth_m[yy][xx])
                    threshold = float(depth_jump_abs_m) + float(depth_jump_rel) * min(z0,z1)
                    if abs(z0-z1) <= threshold:
                        visited[yy][xx] = True
                        stack.append((yy,xx))
            if len(pixels) < min_component_pixels:
                continue
            if max_component_pixels is not None and len(pixels) > max_component_pixels:
                continue
            zs = [float(depth_m[y][x]) for y,x in pixels]
            median_z = _median(zs)
            if expected_depth_range_m is not None and not (expected_depth_range_m[0] <= median_z <= expected_depth_range_m[1]):
                continue
            xyz = [unproject_pixel(x,y,float(depth_m[y][x]),intrinsics) for y,x in pixels]
            centre = [_median([p[i] for p in xyz]) for i in range(3)]
            components.append({
                "pixel_count": len(pixels), "median_depth_m": median_z,
                "bbox_xyxy": [min(x for y,x in pixels), min(y for y,x in pixels),
                              max(x for y,x in pixels), max(y for y,x in pixels)],
                "estimate_camera_xyz_m": centre,
            })

    components.sort(key=lambda c: (-c["pixel_count"], c["median_depth_m"], c["bbox_xyxy"]))
    if not components:
        return {"status":"abstain","reason":"no_qualifying_depth_component","candidate_count":0,"candidates":[],"estimate_camera_xyz_m":None}
    if len(components) != 1:
        return {"status":"abstain","reason":"ambiguous_multiple_depth_components","candidate_count":len(components),"candidates":components,"estimate_camera_xyz_m":None}
    chosen = components[0]
    if chosen["pixel_count"] < min_valid_points:
        return {"status":"abstain","reason":"insufficient_valid_depth","candidate_count":1,"candidates":components,"estimate_camera_xyz_m":None}
    return {"status":"estimated","reason":"single_depth_component","candidate_count":1,"candidates":components,"estimate_camera_xyz_m":chosen["estimate_camera_xyz_m"]}
