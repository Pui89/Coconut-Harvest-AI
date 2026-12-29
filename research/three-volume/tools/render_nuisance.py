#!/usr/bin/env python3
"""Deterministic nuisance rendering for the 3D point-splat coconut scenes.

Applies image-formation effects after geometric z-buffer rendering. Occluders
are inserted into depth/instance buffers, so visibility changes are measurable.
This remains a synthetic proxy, not a calibrated or photorealistic sensor.
"""
from __future__ import annotations
import hashlib
import math
import random

def _unit(value, name):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(float(value)) or not 0 <= value <= 1:
        raise ValueError(name + " must be finite and in [0,1]")
    return float(value)

def _seed(seed, scene_id):
    raw = f"{seed}|{scene_id}|nuisance-v1".encode("utf-8")
    return int.from_bytes(hashlib.sha256(raw).digest()[:8], "big")

def apply_nuisance(scene, *, illumination_level=0.75, occlusion_fraction=0.0,
                   texture_strength=0.08, seed=0):
    """Return a copy of a rendered scene with deterministic lighting/texture/occlusion.

    illumination_level is normalized scene irradiance; texture_strength is
    per-channel multiplicative texture amplitude; occlusion_fraction controls
    the approximate fraction of image area covered by a foreground bar.
    Ground-truth object centres remain unchanged; visible masks and visibility
    fractions are recomputed from the resulting instance buffer.
    """
    light = _unit(illumination_level, "illumination_level")
    occ = _unit(occlusion_fraction, "occlusion_fraction")
    texture = _unit(texture_strength, "texture_strength")
    if isinstance(seed, bool) or not isinstance(seed, int):
        raise ValueError("seed must be an integer")
    if not isinstance(scene, dict) or not all(k in scene for k in ("rgb", "depth_m", "instance_id", "ground_truth")):
        raise ValueError("scene must contain rgb, depth_m, instance_id and ground_truth")
    import copy
    out = copy.deepcopy(scene)
    rgb, depth, mask = out["rgb"], out["depth_m"], out["instance_id"]
    if not rgb or len(rgb) != len(depth) or len(rgb) != len(mask):
        raise ValueError("RGB/depth/mask dimensions must match")
    h, w = len(rgb), len(rgb[0])
    if h < 1 or w < 1 or any(len(row) != w for grid in (rgb, depth, mask) for row in grid):
        raise ValueError("RGB/depth/mask must be non-empty rectangular images")
    sid = str(out["ground_truth"].get("scene_id", "scene"))
    rng = random.Random(_seed(seed, sid))
    # Smooth left-to-right directional illumination plus deterministic texture.
    for y in range(h):
        for x in range(w):
            directional = 0.72 + 0.28 * (x / max(1, w - 1))
            vignette = 1.0 - 0.18 * (((x-(w-1)/2)/(max(1,w/2)))**2 +
                                     ((y-(h-1)/2)/(max(1,h/2)))**2)
            grain = rng.uniform(-texture, texture)
            factor = max(0.0, min(1.6, (0.25 + 1.15 * light) * directional * vignette * (1.0 + grain)))
            rgb[y][x] = tuple(max(0, min(255, int(round(c * factor)))) for c in rgb[y][x])
    # A foreground vertical strip is a real depth/mask occluder, not just a
    # colour overlay. It occupies approximately the requested image fraction.
    if occ > 0:
        strip_w = max(1, min(w, int(round(w * occ))))
        start = int(rng.randrange(0, max(1, w-strip_w+1)))
        z_occ = min((z for row in depth for z in row if z > 0), default=1.0) * 0.45
        for y in range(h):
            for x in range(start, start + strip_w):
                if depth[y][x] == 0 or z_occ < depth[y][x]:
                    depth[y][x] = z_occ
                    rgb[y][x] = (72, 66, 58)
                    mask[y][x] = 950
    objects = out["ground_truth"].get("objects", [])
    for obj in objects:
        iid = obj["instance_id"]
        visible = sum(1 for row in mask for value in row if value == iid)
        obj["visible_mask_pixels"] = visible
        obj["visible_fraction_proxy"] = visible / max(1, obj.get("projected_surface_samples_in_frame", 0))
        coords = [(x, y) for y, row in enumerate(mask) for x, value in enumerate(row) if value == iid]
        obj["bbox_xyxy_pixels"] = ([min(x for x, _ in coords), min(y for _, y in coords),
                                    max(x for x, _ in coords), max(y for _, y in coords)] if coords else None)
    out["ground_truth"]["nuisance"] = {
        "illumination_level": light, "occlusion_fraction_requested": occ,
        "texture_strength": texture, "seed": seed,
        "occluder_instance_id": 950 if occ > 0 else None,
        "ground_truth_geometry_unchanged": True
    }
    out["ground_truth"]["limitations"].append(
        "synthetic post-render nuisance model; not calibrated illumination or natural occluder statistics")
    return out

def render_scene_with_nuisance(config):
    try:
        from .coconut_3d_scene import render_scene
    except ImportError:
        from coconut_3d_scene import render_scene
    base = render_scene(config)
    nuisance = config.get("nuisance", {})
    if not isinstance(nuisance, dict):
        raise ValueError("nuisance must be an object")
    return apply_nuisance(base,
        illumination_level=nuisance.get("illumination_level", 0.75),
        occlusion_fraction=nuisance.get("occlusion_fraction", 0.0),
        texture_strength=nuisance.get("texture_strength", 0.08),
        seed=config.get("seed", 0))
