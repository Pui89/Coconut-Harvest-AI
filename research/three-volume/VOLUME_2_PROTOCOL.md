# Volume 2 Protocol — Canonical Topic C02

## Canonical topic title
**Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction**

## Proposed manuscript framing
**Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction from Synthetic Orchard Scenes with Deterministic Simulator Ground Truth**

## Research question and bounded contribution
Can a procedural orchard simulator and calibrated virtual sensing pipeline produce deterministic, auditable 3D ground truth for coconut bunch localization and geometric reconstruction under partial occlusion, sensor noise and viewpoint variation?

The core scientific task is 3D localization and geometric reconstruction. Image-level detection, 2D boxes, 3D localization, surface/shape reconstruction and downstream robot reachability are distinct tasks. Do not substitute one for another or claim reconstruction from a 2D proxy renderer.

## Hypotheses to test (not results)
- H1: scene-graph geometry and declared virtual sensor calibration provide exact, reproducible 3D reference coordinates and geometry for synthetic coconut bunches.
- H2: occlusion, range, depth noise/dropout and calibration perturbations measurably affect localization and reconstruction error.
- H3: uncertainty-aware estimation and explicit NOT_EVALUABLE handling reduce unsupported coordinate outputs under severe occlusion or invalid sensor data.

## Geometry and data model
Declare SI units, coordinate handedness, world origin, tree and camera frames, transform conventions, camera intrinsics/extrinsics, depth scale, surface/instance identity and reconstruction representation. Store exact target centre/surface geometry, bounding volume, visible/occluded state, masks, depth observations, point-cloud representation when implemented, sensor validity masks, camera pose, uncertainty, scene ID and object ID.

Every output includes frame ID, transform chain, calibration version, uncertainty representation, seed, scene-family ID, model/config version, provenance and SHA-256. Unknown is not zero. Invalid depth, out-of-range values, non-finite coordinates, unresolved instance identity or stale calibration yield NOT_EVALUABLE.

## Synthetic-only method
1. Generate varied synthetic coconut palms, trunk/canopy geometry, bunch positions, fruit instances, overlapping foliage, orchard layouts and backgrounds.
2. Generate controlled camera poses and virtual RGB/depth observations with declared calibration, noise, dropout, range and occlusion parameters.
3. Derive exact 3D target coordinates and geometry from the versioned simulator scene graph. Generate instance masks, projected boxes and depth/point-cloud references only where the renderer genuinely supports them.
4. Preserve scene-family, tree-family, seed, object identity, transform/calibration version, renderer version, source asset provenance and per-artifact hashes.
5. Evaluate at least a transparent geometric/depth baseline; add a CPU-feasible learned estimator only if the local free toolchain supports reproducible training.
6. Freeze family-level train/validation/test splits before model selection; keep all views and derived observations from one family in one split.
7. Evaluate on held-out scene/tree families and report performance by occlusion, distance, viewpoint, sensor noise and invalid-data regime.
8. Perform geometric reconstruction evaluation only after the output representation and alignment protocol are specified (for example, point-to-surface distance or an explicitly justified geometry metric). Do not report a reconstruction metric for data that contains only boxes or 2D masks.

## Minimum metrics
- 3D Euclidean localization error (m) and axis-wise error.
- Median, 95th-percentile and worst-case error with declared aggregation.
- Valid-depth/valid-observation coverage and NOT_EVALUABLE/abstention rate.
- Error stratified by occlusion, range, viewpoint, noise and calibration perturbation.
- Reconstruction completeness and geometry error using a declared representation and metric, only when 3D reconstruction outputs exist.
- Runtime, peak memory and model size on declared CPU hardware.
- Uncertainty calibration or interval coverage when the selected estimator supports it.

## Baselines and ablations
- Ideal simulator sensor vs noisy/dropout sensor.
- Low vs high occlusion and range.
- Nominal vs perturbed intrinsics/extrinsics.
- Geometry/depth baseline vs learned estimator, if implemented.
- Point estimate vs uncertainty-aware estimate and abstention.
- Single-view vs multi-view reconstruction, only if sequence/multi-view data are actually generated.

## Reproducibility artifacts
Scene generator, sensor model, calibration files, coordinate-frame diagram, exact simulator geometry, synthetic RGB/depth/masks and point clouds when supported, split manifests, provenance/licence/origin register, solver/training settings, raw predictions, per-target errors, reconstruction outputs, failure cases, tests, logs and SHA-256 manifest.

## Explicit non-goals and publication boundary
- This is a synthetic geometric benchmark. It does not establish real-orchard localization accuracy or biological truth.
- It does not prove physical robot reach, harvesting success, machine safety or field reliability.
- Robot kinematics/reachability may be retained as a separate engineering extension, but it is not the canonical C02 research question and must not dominate the C02 manuscript.
- No claim of photorealistic or calibrated RGB-D reconstruction is allowed while the available renderer only produces 2D proxy RGB/depth/mask outputs.
- No real images, human annotation, manual correction, expert labels or pseudo-labels are used as ground truth under the current policy.
