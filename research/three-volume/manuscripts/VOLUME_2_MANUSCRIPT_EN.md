# Volume 2 — Full Manuscript Working Draft (English)

**Title:** Deterministic 3D Ground-Truth Generation for Coconut-Bunch Localization and Robotic Harvest Reachability Assessment  
**Document status:** Manuscript Draft A — research framing and methods drafted; 3D sensor model, robot model, experiments, results, and novelty verification remain open. **Not for journal submission.**

## Abstract

### Background
Robotic harvesting requires more than detecting a fruit in an image. Image-space detection, 3D localization, and mechanical reachability are distinct inference and feasibility problems. A visible target may still be outside a robot's collision-free workspace.

### Objective
This study proposes a reproducible synthetic benchmark that derives exact target geometry from a simulator scene graph and evaluates 3D localization separately from robot reachability.

### Methods
The planned pipeline defines world, tree, base, camera, and tool coordinate frames; SI units; transform conventions; virtual RGB-D calibration; depth validity; and deterministic scene seeds. Ground-truth target positions and geometry are derived directly from scene state. Localization estimates are compared with simulator coordinates. A named robot model is then evaluated using joint limits, inverse kinematics, collision geometry, workspace constraints, and clearance margins. Reachability labels are restricted to reachable, unreachable, or unknown.

### Results
**Partial software implementation; scientific experiment pending.** The repository now contains a deterministic pinhole depth-camera model, oracle-mask depth localization from simulator point IDs, parameterized DH forward kinematics/position-only inverse kinematics, and sphere-link collision utilities, with a small mathematical smoke fixture. These utilities are not a calibrated physical sensor, complete RGB point-cloud estimator, selected product-robot model, or full collision-checked orchard experiment. No localization accuracy or product-specific reachability performance is claimed.

### Conclusions
The intended contribution is an auditable benchmark contract that separates perception/localization from mechanical feasibility and explicitly measures false-safe reachability decisions. The contribution will require a validated 3D simulator and a documented robot model before it can support a journal submission.

**Keywords:** agricultural robotics; coconut harvesting; 3D localization; ground truth; RGB-D; inverse kinematics; reachability; collision checking; synthetic benchmark

## 1. Introduction

Agricultural harvesting robots operate in cluttered environments where fruit targets may be partially occluded by leaves, branches, and neighbouring fruit. A robust system must estimate target location in a consistent coordinate frame and determine whether a specific manipulator and mobile base can reach that target without collision. These tasks should not be collapsed into a single detection score.

Prior work has explored geometry-aware fruit grasp estimation and collision-aware workspace reasoning in orchards. Liu et al. (2024) combined RGB-D point-cloud obstacle geometry, a Denavit–Hartenberg manipulator model, Levenberg–Marquardt inverse kinematics, and Bi-RRT planning in an artificial orchard. Han et al. (2025) integrated reachability and inverse-reachability maps with camera/hand–eye calibration, ROS 2, and a simulated orchard. Zhang et al. (2024) reported a complete apple-harvesting robot with field evaluation. These results mean that a generic claim to introduce RGB-D localization, DH kinematics, collision checking, or reachability maps would not be novel. The present study therefore investigates a narrower, testable contribution: a deterministic scene-graph ground-truth contract, explicit coordinate-transform and invalid-depth semantics, held-out scene-family evaluation, and a separately auditable false-safe analysis linking localization to robot-specific feasibility. A small camera or arm smoke fixture alone does not establish that contribution.

### 1.1 Research question

Can a procedural orchard simulator generate exact, reproducible 3D target truth and robot-workspace truth so that localization error and collision-checked mechanical reachability can be evaluated independently?

### 1.2 Objectives

1. Define unambiguous coordinate frames, units, calibration, and transform metadata.
2. Generate exact target geometry from simulator state.
3. Model RGB-D sensing with declared calibration and controlled noise/dropout.
4. Evaluate 3D localization against exact simulator coordinates.
5. Evaluate robot-specific reachability using kinematics, joint limits, collision geometry, and clearance.
6. Measure unknown and false-safe decisions under occlusion, range, calibration perturbation, and invalid sensor conditions.

### 1.3 Hypotheses

- H1: Deterministic scene-graph truth provides repeatable reference coordinates for synthetic localization tests.
- H2: Range, occlusion, depth noise, and calibration perturbation produce measurable changes in localization error and valid-depth coverage.
- H3: A collision-checked robot model identifies a subset of visually detected targets that are not mechanically reachable.
- H4: An explicit unknown state reduces false-safe classification relative to a forced binary decision; the coverage trade-off must be measured.

## 2. Materials and Methods

### 2.1 Benchmark boundary

The benchmark is simulation-only. It does not establish field localization accuracy, physical robot reach, harvesting success, or safety certification. All geometric truth is exact only with respect to the declared simulator scene and its coordinate conventions.

### 2.2 Coordinate-frame contract

The implementation must declare:
- World frame and handedness.
- SI units and gravity direction.
- Tree/trunk frame, mobile-base frame, camera frame, manipulator base frame, and tool frame.
- Homogeneous-transform direction and composition convention.
- Camera intrinsic matrix, distortion model, extrinsic transform, depth scale, valid range, and calibration version.
- Robot joint order, joint types, limits, link geometry, base footprint, stabilizer geometry, and tool reference point.

Each record must retain the complete transform chain and version identifiers. Non-finite coordinates, invalid depth, stale calibration, or frame mismatch must yield `NOT_EVALUABLE`, never a fabricated zero coordinate.

### 2.3 Deterministic scene and target truth

Procedural scenes should vary palm/trunk/canopy geometry, bunch pose, fruit cluster geometry, foliage occlusion, terrain, target range, and camera pose. Exact target centre, surface geometry, bounding volume, visible mask, and scene-graph object ID are exported from the simulator. Scene-family IDs and fixed seeds support leakage-controlled splits.

### 2.4 Virtual sensor model

A calibrated virtual RGB-D model must specify projection, intrinsics/extrinsics, depth units, quantization, noise distribution, dropout, invalid-pixel codes, and range limits. Ideal-depth and perturbed-depth conditions should be retained as separate experimental arms. The current 2D renderer's constant-per-fruit depth proxy is insufficient for this stage and must not be described as RGB-D ground truth.

### 2.5 Localization methods

At minimum, evaluate:
1. An ideal-depth geometric reference baseline.
2. A depth-based centroid or surface estimator with declared masking.
3. A point-cloud or geometric fitting method if computationally feasible.

All methods must output coordinates in the same declared frame. If an estimate cannot be produced, it must abstain with a reason code. The evaluation must retain raw per-target estimates and error vectors.

### 2.6 Robot-specific reachability

Reachability must be computed for one fully specified robot model. Required model evidence includes link dimensions, joint axes, joint limits, tool geometry, base pose, collision meshes, and any stabilizer or support assumptions. The solver must test inverse-kinematic feasibility and collision/clearance constraints. Tree height alone is not a reachability metric.

Labels are:
- `reachable`: a feasible configuration exists and passes all declared collision and margin checks.
- `unreachable`: the solver establishes infeasibility within the fully specified search/model envelope.
- `unknown`: model, solver, calibration, or evidence is insufficient.

An unknown result must never be counted as reachable. The false-safe rate is the fraction of truly unreachable or unknown cases that the system incorrectly declares reachable; report the two components separately.

### 2.7 Metrics and analysis

Localization metrics: 3D Euclidean error, signed axis-wise error, median, 95th percentile, valid-depth coverage, abstention rate, and error by range/occlusion/calibration condition.

Reachability metrics: confusion matrix over reachable/unreachable/unknown, precision and recall for reachable targets, false-safe rate, false-unreachable rate, unknown rate, minimum clearance, workspace margin, solver runtime, and failure reasons.

Confidence intervals must resample at the scene-family level. Calibration perturbations and noise settings must be declared before test evaluation.

### 2.8 Baselines and ablations

- Ideal depth versus noisy/dropout depth.
- RGB-only geometry versus RGB-D.
- Nominal versus perturbed calibration.
- Point estimate versus uncertainty-aware conservative decision.
- Workspace-only versus workspace plus collision/clearance checks.
- Reachability classification with and without explicit unknown state.

## 3. Results

**Preliminary mathematical smoke evidence (CI run 52333402010; not a benchmark result).** A 9×9 pinhole depth-camera fixture produced five valid target pixels. Using simulator point-ID oracle masking and a symmetric, noise-free target fixture, the median 3D estimate was [0, 0, 2] m against the same declared truth (0.000 m fixture error; 1.0 valid-depth coverage). A generic two-link DH fixture converged to a separate [1, 1, 0] m target with 0.0000311 m position error and passed its non-interacting sphere-obstacle check.

These exact-fixture results validate only code paths and known-answer geometry. They do not measure a learned or non-oracle localization system, real camera accuracy, coconut bunch geometry, product-robot reachability, swept-volume clearance, or field performance. Required research evidence remains: a 3D orchard scene graph, non-oracle target segmentation/localization, perturbed-depth and calibration experiments, a fully specified robot model, robot-specific collision/swept-volume analysis, family-held-out evaluation, and uncertainty/statistical analysis.

## 4. Discussion — Required analysis after execution

The final discussion must compare the proposed benchmark with existing geometry-aware grasp estimation and reachability/inverse-reachability approaches. It must demonstrate that the work contributes more than applying known methods to coconut imagery. The key question is whether deterministic simulator truth, explicit invalid-data handling, and auditable false-safe evaluation form a useful reproducible benchmark beyond existing orchard simulation studies.

The discussion must also separate exact simulator coordinates from sensor-estimated coordinates and distinguish mathematical reachability from physical feasibility under compliance, vibration, wind, base stability, and unmodelled effects. Any stated reach envelope must be derived from the validated robot model, not from a nominal tree-height requirement.

## 5. Limitations

The repository now has a simple pinhole depth model, oracle-mask depth localization utility and generic DH kinematics/collision fixtures, but still lacks a full 3D orchard renderer/scene graph, non-oracle point-cloud estimator, calibrated sensor validation, product-specific robot geometry, swept-volume collision solver and executed scientific benchmark. The existing 2D renderer cannot support 3D localization or physical reachability claims. Simulation geometry may also omit real foliage flexibility, fruit motion, wind, calibration drift, and mechanical compliance.

## 6. Conclusion

This draft establishes a research protocol for evaluating coconut-bunch localization and robot-specific reachability as separate tasks. Its scientific contribution remains unproven until the 3D sensor and robot models are implemented, tested, and evaluated on frozen held-out scenes. No 30 m physical reach claim is made.

## Declarations

Funding, conflicts, ethics, author contributions, AI-use disclosure, and data/code availability must be completed from actual project records and journal policies. Do not invent affiliations, ORCID identifiers, funding, or validation partners.

## References

1. Wang, X., Kang, H., Zhou, H., Au, W., & Chen, C. (2022). Geometry-aware fruit grasping estimation for robotic harvesting in apple orchards. *Computers and Electronics in Agriculture, 193*, 106716. https://doi.org/10.1016/j.compag.2022.106716
2. Liu, Z., Sampurno, R. M., Abeyrathna, R. M. R. D., Nakaguchi, V. M., & Ahamed, T. (2024). Development of a Collision-Free Path Planning Method for a 6-DoF Orchard Harvesting Manipulator Using RGB-D Camera and Bi-RRT Algorithm. *Sensors, 24*(24), 8113. https://doi.org/10.3390/s24248113
3. Zhang, K., Lammers, K., Chu, P., Li, Z., & Lu, R. (2024). An automated apple harvesting robot—From system design to field evaluation. *Journal of Field Robotics, 41*(7), 2384–2400. https://doi.org/10.1002/rob.22268
4. Han, J.-W., Cho, J.-H., & Kim, Y.-T. (2025). Design of Fruit Harvesting Robot System Based on a Reachability and Inverse Reachability Map. *AgriEngineering, 7*(12), 417. https://doi.org/10.3390/agriengineering7120417

**Reference verification:** Author lists, titles, publication years, volume/article numbers, and DOI identifiers were checked against publisher/index records during this revision. Recheck the journal's citation style before submission.
