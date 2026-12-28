# 3D Coconut/Orchard Simulator — Engineering Implementation Note

**Status:** initial deterministic low-fidelity implementation; not a completed scientific benchmark.
**Implementation revision:** 0.1.0 (CPU / Python standard library only).

## Scope and separation across papers

- **Volume 1:** coconut-shaped ellipsoids with independent pose/size variation and class-conditioned but jittered procedural surface colour. The current appearance model is deliberately simple; class semantics remain operational visible-appearance codes, not botanical maturity.
- **Volume 2:** pinhole projection, z-buffer depth, per-instance masks, camera-frame object centres, dimensions, pose, bounding boxes and visibility proxies. The renderer's point-splat depth is a synthetic geometric observation, not a calibrated physical depth camera. Product-robot reachability is explicitly `UNKNOWN` until a named, dimensioned robot/tool/base model is supplied.
- **Volume 3:** deterministic 3D hazard schedules for person-exclusion, falling-coconut, moving-branch, terrain and electrical-exclusion spheres. A separate Cartesian segment-to-moving-sphere retreat screen fails closed. It is not a robot-link verifier, dynamics simulator or safety controller.

## Coordinate and rendering contract

Renderer frame: right-handed pinhole camera coordinates, x right, y down, z forward, metres. Intrinsics are explicit (`fx, fy, cx, cy, width, height`). The output depth image is ASCII PGM in millimetres, with zero as invalid/background. Instance ID zero is background; fruit IDs are 1..N; trunk/fronds use 900..906. Ground-truth JSON retains scene/family IDs, seed, coordinate frame, intrinsics, object IDs/classes/centres/radii/Euler angles, visible masks, bounding boxes and known limitations.

The renderer uses deterministic SHA-256 seed derivation, Fibonacci-sphere surface samples, ellipsoid geometry, simple HSV colour variation, point splatting and a nearest-depth z-buffer. This is an inspectable geometric prototype, not a mesh renderer or photorealistic orchard.

## Commands

Run from repository root:

```bash
python research/three-volume/tools/coconut_3d_scene.py scenes.jsonl --output-dir build/3d-scenes
python -m unittest discover -s research/three-volume/tests -p "test_*.py" -v
```

Each scene writes RGB PPM, depth PGM, instance-mask PGM and ground-truth JSON. A manifest contains SHA-256 for every output.

## Current verification

Five renderer tests and six 3D hazard/recovery tests were run in the ChatGPT-side Python environment (11/11 passed). This is a local focused regression result, not a clean-checkout independent reproduction, not repository-wide CI, and not a scientific performance benchmark. GitHub Actions was not manually dispatched or rerun.

## Blocking work before scientific claims

1. Replace point-splat proxy with a validated triangle/mesh rasterizer or independent renderer; test projection, occlusion and depth against analytic scenes.
2. Add measured coconut morphology distributions and rights-cleared evidence for parameter ranges; until then all geometry ranges are synthetic assumptions.
3. Generate family-balanced train/validation/test datasets and run predeclared V1 baselines, nuisance stress, OOD and calibration with raw logs and cluster-bootstrap intervals.
4. Build a non-oracle V2 instance/localization estimator and characterize sensor noise. Supply a real robot model (links, joints, base, tool, stabilizers, payload and collision geometry) before any reachability classification.
5. Integrate V3 time-varying hazards with a robot-link swept-volume checker; independently verify retreat using a second geometry implementation; test faults, blocked retreat, missed hazards and timing boundaries.
6. Run independent clean-checkout reproduction, provenance/licence/origin audit, complete literature review and journal-specific checks.

**No result in this note establishes biological maturity, real-orchard accuracy, robot reachability, safe harvesting, standards compliance or publication readiness.**


## Dynamic robot-link retreat verifier — 2026-12-29

Added `tools/dynamic_robot_retreat.py` and eight fail-closed regression tests. Unlike the earlier Cartesian screen, this checker uses the supplied DH joint model and capsule/sphere collision routine, aligns joint waypoints to the hazard time grid, and conservatively inflates moving hazards by a per-substep robot/hazard motion bound plus uncertainty margin. It remains a generic simulation fixture and does not replace the product robot model, perception, dynamics, or physical safety validation.

The GPT-side Python pilot ran 500 deterministic scenarios (seed 901), 10 hazard intervals per scenario, with a 50-subdivision-per-interval dense reference sampler. It reported 166 dense-reference collision scenarios, 248 sampled-verified retreats, 252 STOP_HOLD decisions, zero false-safe decisions against that sampled reference, and 86 conservative stops where the dense reference found no collision. The robot was a generic 0.60 m + 0.40 m two-link DH fixture, not the coconut-harvester robot. The pilot used the new module source with a local copy of the repository kinematics dependency; it is not yet a clean-checkout independent reproduction or confirmatory paper result.
