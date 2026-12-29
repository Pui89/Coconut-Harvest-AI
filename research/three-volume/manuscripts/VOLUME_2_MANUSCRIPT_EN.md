# Volume 2 — Full Manuscript Working Draft (English)

**Title:** Deterministic 3D Ground Truth and Uncertainty-Aware Depth Localization of Coconut Bunches in Synthetic Orchard Scenes  
**Document status:** Manuscript Draft B — now includes a depth-only multi-target noise/dropout pilot and validation-only marginal uncertainty calibration. Precision remains low, calibration samples are small, and no product-specific robot geometry exists; full 3D orchard and robot validation remain incomplete. **Not approved for journal submission.**

## Abstract

### Background
Robotic harvesting requires more than detecting a fruit in an image. Image-space detection, 3D localization, and mechanical reachability are distinct inference and feasibility problems. A visible target may still be outside a robot's collision-free workspace.

### Objective
This study proposes a reproducible synthetic benchmark that derives exact target geometry from a simulator scene graph and evaluates 3D localization separately from robot reachability.

### Methods
The planned pipeline defines world, tree, base, camera, and tool coordinate frames; SI units; transform conventions; virtual RGB-D calibration; depth validity; and deterministic scene seeds. Ground-truth target positions and geometry are derived directly from scene state. Localization estimates are compared with simulator coordinates. A named robot model is then evaluated using joint limits, inverse kinematics, collision geometry, workspace constraints, and clearance margins. Reachability labels are restricted to reachable, unreachable, or unknown.

### Results

**Exploratory depth-only stress pilot (not confirmatory).** Sixty scene families were generated with 15 held-out test families. Under nominal depth noise (σ=5 mm; 5% dropout), the non-oracle depth-component proposal pipeline achieved precision 0.320, recall 0.939, F1 0.477, and mean matched-centre error 0.146 m (p95 0.187 m). Under stress (σ=20 mm; 25% dropout), precision fell to 0.163, recall to 0.879, F1 to 0.275, and mean error rose to 0.162 m (p95 0.228 m). Raw first-order covariance gave zero marginal 95% coverage on the depth axis in both conditions. Validation-only axis-bias/scale calibration raised held-out marginal coverage, but used only 8 nominal and 11 stress validation matches per axis and is not calibrated joint 3D uncertainty. No product robot geometry was available; reachability remains UNKNOWN.

### Conclusions
The intended contribution is an auditable benchmark contract that separates perception/localization from mechanical feasibility and explicitly measures false-safe reachability decisions. The contribution will require a validated 3D simulator and a documented robot model before it can support a journal submission.

**Keywords:** agricultural robotics; coconut harvesting; 3D localization; ground truth; RGB-D; inverse kinematics; reachability; collision checking; synthetic benchmark

## 1. Introduction

Agricultural harvesting robots operate in cluttered environments where fruit targets may be partially occluded by leaves, branches, and neighbouring fruit. A robust system must estimate target location in a consistent coordinate frame and determine whether a specific manipulator and mobile base can reach that target without collision. These tasks should not be collapsed into a single detection score.

Prior work has explored geometry-aware fruit grasp estimation and collision-aware workspace reasoning in orchards. Liu et al. (2024) combined RGB-D point-cloud obstacle geometry, a Denavit–Hartenberg manipulator model, Levenberg–Marquardt inverse kinematics, and Bi-RRT planning in an artificial orchard. Han et al. (2025) integrated reachability and inverse-reachability maps with camera/hand–eye calibration, ROS 2, and a simulated orchard. Zhang et al. (2024) reported a complete apple-harvesting robot with field evaluation. These results mean that a generic claim to introduce RGB-D localization, DH kinematics, collision checking, or reachability maps would not be novel. The present study therefore investigates a narrower, testable contribution: a deterministic scene-graph ground-truth contract, explicit coordinate-transform and invalid-depth semantics, held-out scene-family evaluation, and a separately auditable false-safe analysis linking localization to robot-specific feasibility. A small camera or arm smoke fixture alone does not establish that contribution.

Directly relevant coconut work has also appeared. Fu et al. (2026) report multi-target coconut-canopy segmentation covering clusters, stalks, and leaves, together with a geometric picking-point localization method. Their study uses manually annotated canopy imagery and reports target-segmentation and picking-point results. Those data and annotations are not imported into this project because its current policy excludes human annotations and requires synthetic-only ground truth. The result nevertheless means that a generic claim to introduce coconut target recognition or picking-point localization is no longer defensible. A potential distinction must be demonstrated in deterministic 3D scene truth, explicit camera/coordinate semantics, non-oracle depth localization, and robot-specific reachability with independent false-safe accounting.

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

At minimum, evaluate: (i) an ideal-depth geometric reference baseline; (ii) a depth-based centroid or surface estimator with declared masking; and (iii) a point-cloud or geometric fitting method if computationally feasible. Oracle-mask and non-oracle estimates must be reported separately; oracle masks are diagnostic upper-bound fixtures, not deployable perception. All methods must output coordinates in the same declared frame. If an estimate cannot be produced, it must abstain with a reason code. Retain raw per-target estimates and error vectors.

### 2.6 Robot-specific reachability

Reachability must be computed for one fully specified robot model. Required model evidence includes link dimensions, joint axes, joint limits, tool geometry, base pose, collision meshes, and any stabilizer or support assumptions. The solver must test inverse-kinematic feasibility and collision/clearance constraints. Tree height alone is not a reachability metric.

Labels are:
- `reachable`: a feasible configuration exists and passes all declared collision and margin checks.
- `unreachable`: the solver establishes infeasibility within the fully specified search/model envelope.
- `unknown`: model, solver, calibration, or evidence is insufficient.

An unknown result must never be counted as reachable. The false-safe rate is the fraction of truly unreachable or unknown cases that the system incorrectly declares reachable; report the two components separately.

### 2.7 Metrics, uncertainty, and reachability analysis

Localization metrics include 3D Euclidean error, signed axis-wise error, median and 95th-percentile error, valid-depth coverage, abstention rate, and error by range, occlusion, and calibration condition. The implemented first-order pose-uncertainty utility propagates declared variances in pixel coordinates, depth, and camera intrinsics through the pinhole-projection Jacobian to a 3×3 position covariance; an optional camera-to-world rotation transforms that covariance into the world frame. Its current assumptions are independent input errors and local linearity. It does not model correlated calibration errors, lens distortion, segmentation uncertainty, or non-Gaussian tails.

Reachability metrics include the confusion matrix over reachable/unreachable/unknown, precision and recall for reachable targets, false-safe rate, false-unreachable rate, unknown rate, minimum clearance, workspace margin, solver runtime, and failure reasons. The sampled workspace utility estimates voxel occupancy from a finite joint-grid sample and must be labelled an approximation, not a continuous workspace proof. Confidence intervals must resample at scene-family level. Calibration perturbations and noise settings must be declared before test evaluation.

### 2.8 Baselines and ablations

- Ideal depth versus noisy/dropout depth.
- RGB-only geometry versus RGB-D.
- Nominal versus perturbed calibration.
- Point estimate versus uncertainty-aware conservative decision.
- Workspace-only versus workspace plus collision/clearance checks.
- Reachability classification with and without explicit unknown state.

## 3. Results

The depth-only multi-target stress pilot used 60 synthetic scene families, with 15 held-out test families. At inference, proposals were generated from depth connected components; simulator geometry was used only for one-to-one scoring within a fixed 0.35 m centre tolerance. Trunk/frond clutter remained in the proposal space.

| Condition | Depth noise σ | Dropout | Precision | Recall | F1 | Mean centre error | p95 centre error |
|---|---:|---:|---:|---:|---:|---:|---:|
| Nominal | 0.005 m | 5% | 0.320 | 0.939 | 0.477 | 0.146 m | 0.187 m |
| Stress | 0.020 m | 25% | 0.163 | 0.879 | 0.275 | 0.162 m | 0.228 m |

![Figure 2. V2 localization precision, recall and F1 under nominal and stress depth conditions](../figures/v2_localization_precision_recall.svg)

*Figure 2. Depth-only multi-target proposal metrics. Precision degrades markedly under increased depth noise and dropout.*

The high recall is accompanied by many false proposals (66 nominal and 149 stress), so the F1 and precision remain inadequate for a harvesting system. The first-order pinhole covariance model initially showed raw marginal 95% coverage of [0.871, 0.968, 0.000] on x/y/z for nominal data and [0.655, 0.828, 0.000] for stress data. This exposed a large systematic depth-axis bias rather than validating the original uncertainty model.

A bias and scale correction was then fit using validation families only. Nominal validation contained 8 matched targets per axis and produced bias [0.020, −0.008, −0.130] m with scale factors [3.84, 1.38, 5.29]; held-out marginal coverage was [1.000, 0.968, 1.000]. Stress validation contained 11 matched targets per axis and produced bias [0.000, −0.003, −0.145] m with scale factors [3.82, 2.17, 1.38]; held-out coverage was [0.862, 1.000, 0.897]. These are marginal axis-wise intervals, not joint 3D coverage. Calibration sample sizes are small and the large bias/scale factors are evidence of a weak estimator and assumed covariance model, not proof of calibration quality.

The pilot remains synthetic and uses a simple depth-component proposal method. It does not include semantic target association, real camera calibration, real sensor error distributions, or a dimensioned product robot. Product-specific reachability must remain UNKNOWN.

## 4. Discussion

The depth-only pilot reveals a material weakness: proposal precision is low and raw depth-axis uncertainty coverage is zero. Validation-only bias/scale correction improves marginal test coverage, but the calibration uses only 8–11 matched validation targets per axis and does not establish joint uncertainty calibration. The large depth-axis bias must be addressed with better depth segmentation/centroid estimation and a larger frozen validation set before confirmatory evaluation.

The camera and manipulator fixtures demonstrate that the repository contains executable mathematical paths for pinhole projection, depth-derived localization under an oracle mask, and inverse-kinematics solving for a generic two-link arm. Their exact or near-exact answers are expected because the fixtures use known geometry and, for localization, a symmetric noise-free target with simulator point-ID masking. They are software checks, not estimates of performance on unknown coconut bunches.

The added covariance propagation makes uncertainty assumptions explicit and can support sensitivity studies, but first-order covariance is only as credible as its input variances and independence assumptions. It does not automatically account for segmentation errors, correlated camera calibration, depth discontinuities, or non-Gaussian outliers. A covariance matrix computed from assumed variances must not be described as empirically calibrated uncertainty.

The sampled workspace and generic DH collision utilities are useful scaffolding for reproducible geometry experiments. They do not yet represent a named coconut-harvesting robot, its complete links/tool/base/stabilizers, structural deflection, payload, or dynamic constraints. A finite joint grid may miss narrow feasible regions; likewise, collision-free samples do not prove that the continuous path between samples is collision-free. The new sampled swept-trajectory checker must therefore be treated as a conservative screening utility only after its geometric assumptions and sampling resolution are reported.

The central scientific question remains open: whether a deterministic scene-graph and coordinate-frame contract, combined with uncertainty-aware localization and independently auditable robot reachability, adds value beyond existing orchard RGB-D and reachability methods. The current fixtures do not answer that question. A full study requires a 3D orchard scene graph, non-oracle target localization, controlled sensor perturbations, a fully specified robot model, family-held-out tests, and a false-safe analysis in which unknown cases are never counted as reachable.

## 5. Limitations

The repository's current camera model is a mathematical pinhole fixture, not a validated sensor model. The depth-localization demonstration uses an oracle mask and symmetric noise-free geometry. A full 3D orchard scene graph, non-oracle segmentation/localization, calibrated sensor-noise study, product-specific robot geometry, complete tool/base/stabilizer collision model, and independent robot validation remain absent. The two-link DH arm is generic. Sampled workspace voxels are approximate, and the swept-trajectory checker samples intermediate joint configurations using simplified capsule/sphere geometry; neither proves continuous reachability or continuous swept-volume clearance. Structural compliance, wind, vibration, crop motion, base stability, payload, and dynamic feasibility are not modelled. The current work therefore cannot support physical reach claims, including a specific maximum reach distance.

## 6. Conclusion

The current work provides a protocol and tested software fixtures for separating simulator-derived 3D truth, sensor-estimated target position, and robot-specific reachability. The depth-only pilot demonstrates high recall but poor precision (F1 0.477 nominal and 0.275 under stress), and raw depth-axis uncertainty coverage was zero before small-sample validation correction. The current estimator is not adequate for harvesting decisions. A stronger contribution requires improved multi-target segmentation/association, larger independent validation for uncertainty, empirically declared sensor perturbations, a complete product robot model, and independent held-out evaluation. Product reachability remains UNKNOWN.

## Declarations

Funding, conflicts, ethics, author contributions, AI-use disclosure, and data/code availability must be completed from actual project records and journal policies. Do not invent affiliations, ORCID identifiers, funding, or validation partners.

## Related-work update — 2026-12-29

The 2026 review by Gao et al. organizes harvesting perception into detection/segmentation, metric 3D localization, task-relevant pose/geometry, and environment reconstruction, and proposes an actionability gate involving coordinate consistency, uncertainty, information age, scene coverage and downstream consumers. Direct coconut canopy detection and picking-point localization are already reported (Fu et al., 2025; Fu et al., 2026), and a climbing coconut-picking robot has also been designed and experimentally studied (Zheng et al., 2024). Orchard RGB-D obstacle reconstruction with a 6-DoF manipulator and Bi-RRT, and reachability/inverse-reachability maps, are likewise established (Liu et al., 2024; Han et al., 2025). Accordingly, generic coconut detection, picking-point localization, RGB-D mapping, DH kinematics or reachability are not claimed as novel. A defensible contribution would require a deterministic 3D coordinate-truth contract, non-oracle localization with quantified sensor uncertainty, and robot-specific actionability/reachability with false-safe accounting. Without a dimensioned product robot and tool model, reachability remains UNKNOWN.

## References

1. Wang, X., Kang, H., Zhou, H., Au, W., & Chen, C. (2022). Geometry-aware fruit grasping estimation for robotic harvesting in apple orchards. *Computers and Electronics in Agriculture, 193*, 106716. https://doi.org/10.1016/j.compag.2022.106716
2. Liu, Z., Sampurno, R. M., Abeyrathna, R. M. R. D., Nakaguchi, V. M., & Ahamed, T. (2024). Development of a Collision-Free Path Planning Method for a 6-DoF Orchard Harvesting Manipulator Using RGB-D Camera and Bi-RRT Algorithm. *Sensors, 24*(24), 8113. https://doi.org/10.3390/s24248113
3. Zhang, K., Lammers, K., Chu, P., Li, Z., & Lu, R. (2024). An automated apple harvesting robot—From system design to field evaluation. *Journal of Field Robotics, 41*(7), 2384–2400. https://doi.org/10.1002/rob.22268
4. Han, J.-W., Cho, J.-H., & Kim, Y.-T. (2025). Design of Fruit Harvesting Robot System Based on a Reachability and Inverse Reachability Map. *AgriEngineering, 7*(12), 417. https://doi.org/10.3390/agriengineering7120417

5. Fu, Y., Yin, X., Zheng, H., Fu, W., & Zhang, B. (2026). Multi-target recognition and picking point location for intelligent coconut picking. *Computers and Electronics in Agriculture, 243*, 111429. https://doi.org/10.1016/j.compag.2026.111429

6. Fu, Y., Zheng, H., Wang, Z., Huang, J., & Fu, W. (2025). Detection of multi-class coconut clusters for robotic picking under occlusion conditions. *International Journal of Agricultural and Biological Engineering, 18*(1), 267–278. https://doi.org/10.25165/j.ijabe.20251801.9031
7. Zheng, H., Fu, Y., Wang, Z., Yin, X., Xia, Y., & Fu, W. (2024). Design and experiment of coconut picking robot with climbing. *Smart Agricultural Technology, 9*, 100617. https://doi.org/10.1016/j.atech.2024.100617
8. Gao, L., Wang, P., Liu, L., Liu, H., Li, J., Wu, J., & Yang, X. (2026). From visual perception to actionable information for autonomous harvesting robots: A review. *Computers and Electronics in Agriculture, 254*, 112552. https://doi.org/10.1016/j.compag.2026.112552

**Reference verification:** Author lists, titles, publication years, volume/article numbers, and DOI identifiers were checked against publisher/index records during this revision. Recheck the journal's citation style before submission.


## Revision B — additional implementation and evidence boundary

This revision incorporates the CPU-first tools added to the research branch: scene-family cluster bootstrap and calibration metrics (Volume 1); sampled joint-grid workspace estimation and first-order pose covariance propagation (Volume 2); time-expanded dynamic-occupancy A* and sampled joint-trajectory collision screening (Volume 3). The focused regression tests are included in the repository's three-volume suite. On commit `7905f7a1f3d6c99b3bec1456fe980acd1e3e744b`, the automatically triggered Coconut Research CI passed 95/95 tests (24 existing tool tests plus 71 three-volume tests) on both push and pull-request events. A subsequent README-only correction is present at commit `cab4ef2e22947a47d7e2fab2d1700828256fb0b3`; its repository-wide workflow rerun must be checked separately. Passing software tests verifies tested code paths and invariants, not the scientific hypotheses or the validity of the simulator as a model of real orchards.


## Revision B2 — experiment protocol and Thai manuscript harmonization — 2026-12-29

The repository now includes the prospective [Three-Volume Experiment Preregistration and Evaluation Matrix](../EXPERIMENT_PREREGISTRATION_AND_EVALUATION_MATRIX.md). It specifies family-level split isolation, deterministic run identity, cluster-aware uncertainty analysis, raw evidence retention, volume-specific factors/baselines/metrics, negative controls and stop/go gates. It is a protocol document; no new confirmatory experiment is claimed.

The Thai companion manuscripts were harmonized to this Draft B evidence boundary in commit `e361ee66bf2ff157d7597d2a3b086cb7c03e8ed2`. All six manuscripts are working drafts. Full scientific benchmark execution, novelty validation, independent reproduction and journal approval remain open. **Submission status: NO-GO.**
