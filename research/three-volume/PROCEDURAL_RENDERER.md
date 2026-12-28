# Procedural RGB / Depth / Instance-Mask Renderer

**Version:** `pui89-toy-orthographic-2d-0.1.0`  
**Runtime:** Python standard library only; CPU-only.

## Purpose

Render a deterministic, low-resolution procedural proxy from simulator metadata records into:
- ASCII PPM RGB images;
- ASCII PGM depth maps in millimetres (zero denotes background);
- ASCII PGM fruit instance masks (0 background, 1 target fruit);
- a JSON manifest with per-file SHA-256 digests.

## Run

From `research/three-volume/tools`:

```bash
python generate_scene_records.py --count 30 --seed 20261228 --output ../data/scene_records.jsonl
python render_procedural_scenes.py ../data/scene_records.jsonl --output-dir ../data/rendered
```

## Strict scientific boundary

This is a toy 2D orthographic renderer. It is **not** a photorealistic orchard renderer, calibrated camera, physically based sensor simulation, RGB-D camera model, point-cloud generator, robot kinematics model, or evidence of real-world appearance classification or harvest reachability. Its depth is a constant per-fruit proxy based on the metadata camera range; it is not a per-pixel geometric depth solution. Its labels encode the simulator's selected appearance palette and are not biological maturity, internal quality, or harvest readiness.

The renderer is useful for testing deterministic file generation, manifests, image-loading pipelines, masks, and reproducibility. It must not be used to claim visual generalization or physical robot performance.

## Known limitations / next gates

- No 3D meshes, perspective projection, camera intrinsics/extrinsics, occlusion geometry, shadows, material BRDF, sensor noise, depth dropout, or calibrated units.
- No cultivar-grounded visual variability or real-world validation.
- Before upgrading to Blender/FreeCAD-based rendering, audit exact software version, licence, asset provenance, dependency origin/control (ZCOR-6), and CPU/RAM runtime.
- Keep train/validation/test family splits frozen and render each split without moving scene families.

## Render-output audit

After rendering, validate the complete bundle and retain the JSON report:

```bash
python audit_render_manifest.py ../data/rendered/render_manifest.json --report ../data/rendered/render_audit.json
```

The auditor checks local-only paths, unique scene IDs, required RGB/depth/mask triplets, SHA-256 integrity, PPM/PGM headers and pixel counts, 64×64 dimensions, legal value ranges, non-empty target masks, and depth/mask foreground agreement. Passing this audit verifies file integrity and internal consistency only; it does not validate physical sensor accuracy or realism.
