# Volume 2 Protocol

## Proposed title

*Deterministic 3D Ground-Truth Generation for Coconut-Bunch Localization and Robotic Harvest Reachability Assessment*

## Research question and bounded contribution
Can a procedural orchard simulator generate exact, reproducible 3D target coordinates and robot-workspace truth, enabling separate evaluation of perception/localization error and mechanical reachability?

Seeing a bunch, estimating its image location, estimating its 3D location and proving that a particular robot can safely reach it are separate tasks.

## Hypotheses to test (not results)
- H1: simulator geometry and calibrated camera/depth models provide deterministic 3D reference coordinates for localization benchmarking.
- H2: depth noise, range, occlusion and calibration perturbations have measurable effects on localization error and abstention.
- H3: explicit workspace and collision analysis rejects targets that appear visible but are mechanically unreachable.

## Geometry and data model
Declare SI units, coordinate handedness, world origin, tree/base/camera/tool frames, transform conventions, camera intrinsics/extrinsics, depth scale, robot configuration, joint limits, collision meshes, base footprint, stabilizer geometry and safety margins. Store exact target centre/surface geometry, bounding volume, visible mask, depth map, point cloud, sensor validity masks, camera pose, robot state, workspace result, nearest obstacle and clearance.

Every output includes frame ID, transform chain, calibration version, uncertainty representation, seed, scene ID, model/config version and SHA-256. Unknown is not zero. Invalid depth, out-of-range values, non-finite coordinates or stale calibration yield `NOT_EVALUABLE`.

## Method
1. Generate varied synthetic palms, trunk/canopy geometry, bunch positions, overlapping foliage, orchard layouts and ground conditions.
2. Create calibrated virtual RGB/depth sensors with controllable noise, dropout, multipath-like artifacts and occlusion.
3. Derive exact 3D target truth from simulator scene graph; export RGB, depth, masks, point cloud and metadata.
4. Estimate 3D position using at least a declared depth-based baseline and a geometry/point-cloud baseline if CPU-feasible.
5. Model a specific robot's kinematics and conservative collision geometry. Do not infer reachability from tree height alone.
6. Compute reachability by inverse-kinematics/workspace feasibility plus collision and clearance checks; classify `reachable`, `unreachable`, or `unknown`.
7. Evaluate on unseen tree/scene families, distances, camera poses and occlusion regimes.

## Minimum metrics
3D Euclidean position error (m), axis-wise error, median/95th percentile error, error by range/occlusion, valid-depth coverage, abstention rate, reachable/unreachable/unknown confusion matrix, reachability precision/recall, false-safe rate, minimum clearance, workspace margin and runtime. Report coordinate-frame and calibration errors separately.

## Baselines and ablations
- Ideal simulator depth vs noisy depth.
- RGB-only image geometry vs RGB-D.
- Calibrated vs perturbed intrinsics/extrinsics.
- Point estimate vs uncertainty-aware conservative decision.
- Reachability without vs with collision checking.
- Workspace-only vs workspace plus stability/clearance margins.

## Reproducibility artifacts
Scene generator, sensor model, calibration files, coordinate-frame diagram, exact simulator truth, point clouds, robot URDF/CAD provenance, kinematic/collision model, split manifest, solver settings, raw predictions, per-target errors, reachability logs, tests and SHA-256 manifest.

## Publication boundary
This is a synthetic geometric benchmark unless a separately documented physical reference study exists. It cannot prove real-world localization accuracy or physical reach at 30 m. A tree-height design envelope is not the same as the verified workspace of a built robot. No physical motion or actuator commands are in scope.


## First-order pose-uncertainty propagation

For each depth-derived pixel estimate, propagate declared variances in pixel coordinates, depth and camera intrinsics through the pinhole projection Jacobian to a 3×3 position covariance. If a camera-to-world rotation is supplied, rotate the covariance into the declared world frame. Report the input variance assumptions and resulting covariance/standard deviations with every estimate. The current implementation assumes independent input errors and local linearity; it does not model correlated calibration errors, distortion, segmentation uncertainty or non-Gaussian tails. It is a sensitivity/uncertainty tool, not a calibrated physical sensor claim. See `tools/pose_uncertainty.py` and `tests/test_pose_uncertainty.py`.


## 3D geometry implementation status (2026-12-29)

The shared prototype `tools/coconut_3d_scene.py` now emits pinhole depth, per-instance masks and object-level 3D simulator truth. This is an initial point-splat renderer, not a validated calibrated sensor. The separate `tools/rgbd_camera_model.py` remains the point-cloud pinhole fixture; an end-to-end non-oracle estimator and actual dimensioned product robot/tool/base model are still missing. Therefore product reachability must remain UNKNOWN.
