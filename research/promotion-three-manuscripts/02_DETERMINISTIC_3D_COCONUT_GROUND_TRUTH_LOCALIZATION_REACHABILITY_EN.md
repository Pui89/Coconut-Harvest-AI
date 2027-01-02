# COCONUT-PROMOTION-02
## Deterministic 3D Ground-Truth Generation for Coconut-Bunch Localization and Robotic Harvest Reachability Assessment

**English manuscript — translated working draft 0.1**  
**Thai source:** `02_DETERMINISTIC_3D_COCONUT_GROUND_TRUTH_LOCALIZATION_REACHABILITY_TH.md`  
**Status:** Technical working draft; not submission-ready. Requires technical review, reference verification, author confirmation, and completion of the missing robot-specific evidence.

> **Promotion-track separation.** This manuscript belongs to the three-work promotion dossier. It is separate from PSP-C01/PSP-C02/PSP-C03 journal planning and does not alter those tracks. This draft does not establish that the applicant performed every research task or that the work is an official Department of Agriculture output.
>
> **Evidence boundary.** Numerical results are synthetic/simulation results only. They are not field localization, physical robot reachability, harvest-success, or safety-certification evidence.

## Abstract

### Background
Robotic harvesting requires more than detecting fruit in an image. Image detection, three-dimensional localization, and mechanical reachability are separate problems. A visible target may lie outside a robot's collision-free workspace.

### Objective
This study proposes a synthetic benchmark that generates deterministic target geometry from a simulator scene graph and evaluates 3D localization separately from robot reachability.

### Methods
World, tree, base, camera, and tool coordinate frames, SI units, transform conventions, RGB-D calibration, and invalid-depth states are specified. Deterministic scene seeds generate target coordinates and geometry directly from simulator state. Estimated positions are compared with simulator coordinates. A named robot model would then be evaluated using joint limits, inverse kinematics, collision geometry, workspace constraints, and clearance margins. Reachability labels are restricted to reachable, unreachable, or unknown.

### Results
A depth-only stress experiment (seed 20261231; exploratory) used 180 synthetic scene families and 29 held-out test families per condition. After source-level matching was changed from candidate-order greedy matching to exact maximum-cardinality one-to-one assignment, nominal results were precision 0.266 (family-cluster 95% interval 0.235–0.299), recall 0.875 (0.800–0.944), F1 0.408 (0.370–0.448), and mean matched-centre error 0.152 m (0.143–0.161), with 135 false proposals. Stress results were precision 0.152 (0.128–0.173), recall 0.893 (0.810–0.965), F1 0.259 (0.223–0.291), and mean error 0.152 m (0.139–0.167), with 280 false proposals. Raw depth-axis marginal coverage was 0.020 nominal and 0.000 stress. Product-specific robot reachability remains UNKNOWN.

### Conclusion
The intended contribution is an auditable benchmark that separates perception/localization from mechanical feasibility. A validated 3D simulator and a complete robot model are required before product-specific reachability can be assessed.

**Keywords:** agricultural robotics; coconut harvesting; 3D localization; ground truth; RGB-D; inverse kinematics; reachability; collision checking; synthetic benchmark.

## 1. Introduction

Agricultural harvesting robots operate in complex environments. Targets may be occluded by leaves, branches, and other fruit. A reliable system must estimate target position in a consistent coordinate frame and determine whether a specified mobile base and manipulator can reach the target without collision. These functions should not be collapsed into a single object-detection score.

Prior work has studied geometry-aware grasp-pose estimation and orchard workspaces. Liu et al. (2024) used RGB-D point-cloud obstacle geometry, a Denavit–Hartenberg arm model, Levenberg–Marquardt inverse kinematics, and Bi-RRT in a simulated orchard. Han et al. (2025) combined reachability/inverse-reachability maps with camera and hand–eye calibration, ROS 2, and a simulated orchard. Zhang et al. (2024) reported an apple-harvesting robot with field evaluation. Therefore, RGB-D localization, DH kinematics, collision checking, and reachability maps are not novel by themselves. The present work tests a narrower contribution: a deterministic scene-graph ground-truth contract, explicit coordinate-transform and invalid-depth semantics, evaluation on scene families held out from development, and false-safe analysis linking localization to robot-specific feasibility. A small camera or arm smoke fixture alone cannot establish this contribution.

Coconut-specific work has also been published. Fu et al. (2026) reported multi-target recognition and picking-point localization in coconut canopies, including bunches, stalks, leaves, and geometric picking-point estimation. Their work uses human-annotated canopy imagery. The present project does not use those data or annotations under its current synthetic-only constraint. Nevertheless, this work means that broad claims of being the first to recognize coconut targets or localize picking points are no longer defensible. Any distinct contribution must concern deterministic 3D scene truth, explicit camera/coordinate semantics, non-oracle depth localization, and robot-specific reachability with independent false-safe accounting.

### 1.1 Research question
Can a procedural synthetic coconut-orchard simulator produce deterministic 3D target ground truth and robot workspace information for separate evaluation of localization error and collision-checked mechanical reachability?

### 1.2 Objectives
1. Define a deterministic 3D ground-truth and coordinate-frame contract.
2. Generate synthetic coconut bunches, scene families, and target geometry with fixed seeds.
3. Specify virtual RGB-D projection, calibration, noise, dropout, and invalid-depth behaviour.
4. Evaluate non-oracle depth-based localization against simulator truth.
5. Specify robot-specific reachability and collision-checking requirements.
6. Report uncertainty, false proposals, abstention, and unknown reachability without claiming product performance.

### 1.3 Hypotheses
- H1: A fixed-seed procedural simulator can produce repeatable target geometry and metadata.
- H2: Explicit coordinate-frame contracts and family-disjoint evaluation reduce ambiguity and leakage in localization benchmarks.
- H3: Depth noise, missing pixels, occlusion, and outliers reduce proposal quality and localization accuracy.
- H4: Uncertainty-aware actionability decisions must preserve an unknown state and avoid declaring unknown targets reachable.

### 1.4 Related work and novelty boundary
High-performance RGB-D fruit localization is established. Bhattacharya et al. (2025) combined vision-language detection, instance segmentation, and DBSCAN and reported a 7.7 mm mean absolute localization error on 219 apples with field-harvester evaluation. Hossain et al. (2026) combined YOLOv8, Mask R-CNN, and depth-aware back-projection and reported F1 93.3% and 86.42 FPS. Hu et al. (2026) reported 6.3 mm 3D localization using calibrated multi-view RGB-D under occlusion. These tasks, sensors, and datasets differ and are not head-to-head comparisons, but they demonstrate that the current depth-only baseline is far from mature localization performance. The current paper is positioned as a family-disjoint stress audit of depth-only proposal failure and pinhole-uncertainty miscalibration, not as a state-of-the-art localization method.

A 2026 review by Gao et al. frames harvesting-robot perception as detection/segmentation, metric 3D localization, task-relevant pose/geometry, and environment reconstruction, followed by an actionability gate that checks coordinate consistency, uncertainty, data age, scene coverage, and downstream robot constraints. Coconut detection and picking-point localization (Fu et al., 2025; Fu et al., 2026), climbing coconut-harvesting robots (Zheng et al., 2024), RGB-D obstacle reconstruction with 6-DoF arms/Bi-RRT, and reachability maps have all been studied. The manuscript therefore does not claim novelty for coconut detection, picking-point localization, RGB-D mapping, DH kinematics, or generic reachability. A defensible contribution would require deterministic 3D coordinate truth, non-oracle localization with sensor uncertainty, and robot-specific actionability/reachability with false-safe accounting. If the actual robot and tool dimensions are unavailable, reachability must remain UNKNOWN.

## 2. Materials and Methods

### 2.1 Benchmark scope
The benchmark is simulation-only. It does not validate field localization accuracy, physical reach, harvest success, or machinery safety. Geometric ground truth is valid only within the declared simulator and coordinate conventions.

### 2.2 Coordinate-frame contract
The implementation must declare the world-frame handedness, SI units, gravity direction, tree/trunk frame, mobile-base frame, camera frame, manipulator-base frame, and tool reference frame. It must also declare homogeneous-transform conventions and composition order, camera intrinsic matrix, distortion model, extrinsic transform, depth scale, valid range, calibration version, joint order and limits, link geometry, base footprint, stabilizers, and tool reference point.

Every record must retain the complete transform chain and version identifiers. Non-finite coordinates, invalid depth, stale calibration, or frame mismatch must result in NOT_EVALUABLE. They must not be silently replaced with fabricated zero coordinates.

### 2.3 Deterministic scenes and ground truth
Procedural scenes should vary palm/trunk morphology, canopy structure, bunch location, fruit-cluster geometry, leaf occlusion, terrain, target distance, and camera pose. The simulator should export exact target centre, surface geometry, bounding volume, visible mask, and scene-graph object ID, together with scene-family identifiers and fixed seeds for leakage-resistant splitting.

### 2.4 Virtual sensor model
A calibrated RGB-D model must declare projection, intrinsics/extrinsics, depth units, quantization, noise distribution, dropout, invalid-pixel codes, and range limits. Ideal-depth and perturbed-depth experiments must be reported separately. The current 2D renderer with constant per-fruit depth is insufficient for this purpose and must not be described as calibrated RGB-D ground truth.

### 2.5 Localization methods
At minimum, evaluate (1) an ideal-depth geometric reference baseline, (2) a depth-based centroid or surface estimator with explicit masking, and (3) point-cloud or geometric fitting if feasible on CPU. All methods must output positions in the same frame. If a position cannot be estimated, the method must abstain with a reason code and preserve raw estimates and per-target error vectors.

### 2.6 Robot-specific reachability
Reachability must be computed for one fully specified robot model. Required evidence includes link dimensions, joint axes and limits, tool geometry, base pose, collision meshes, and stabilizer/load-bearing assumptions. The solver must check inverse-kinematic feasibility, collision, and clearance constraints. Tree height is not a substitute for reachability.

Labels are:
- **Reachable:** a feasible configuration is found and passes all collision and margin checks.
- **Unreachable:** the solver establishes infeasibility within a fully declared model/search envelope.
- **Unknown:** the model, solver, calibration, or evidence is insufficient.

Unknown must never be counted as reachable. The false-safe rate is the proportion of unreachable or unknown cases incorrectly declared reachable; the two components must also be reported separately.

### 2.7 Metrics and analysis
Localization metrics include 3D Euclidean error, signed axis-wise error, median, 95th percentile, valid-depth coverage, abstention rate, and error by range/occlusion/calibration condition.

Reachability metrics include the reachable/unreachable/unknown confusion matrix, precision and recall for reachable targets, false-safe rate, false-unreachable rate, unknown rate, minimum clearance, workspace margin, solver runtime, and failure reasons. Confidence intervals must resample scene families. Calibration perturbations and noise settings must be declared before test evaluation.

### 2.8 Baselines and ablations
Comparisons should include ideal versus noisy/dropout depth; RGB-only versus RGB-D; nominal versus perturbed calibration; point estimates versus uncertainty-aware conservative decisions; workspace-only versus collision/clearance-constrained workspace; and reachability models with versus without an explicit unknown state.

### 2.9 Uncertainty propagation and workspace evaluation
The pose-uncertainty tool uses a pinhole projection/unprojection Jacobian to propagate specified pixel, depth, and intrinsic-parameter variances into a 3D position covariance, optionally rotating it from camera to world coordinates. This is a first-order approximation based on specified input variances and implementation assumptions, including independence of errors. It does not automatically account for segmentation uncertainty, correlated calibration errors, or non-Gaussian outliers. It must not be described as empirically calibrated uncertainty.

The sampled workspace tool voxelizes configurations from a DH model and filters samples colliding with spherical obstacles. This is a finite-sample approximation, not a complete workspace boundary; narrow feasible regions may be missed. The trajectory verifier checks sampled intermediate configurations, approximating links as capsules and obstacles as spheres with a declared inflation margin. A sampled-clear result does not prove that every point on a continuous trajectory is collision-free. Sampling resolution and geometry assumptions must be reported.

## 3. Results

The new depth-only experiment used seed 20261231 and 180 synthetic scene families, with 29 held-out test families per condition. Candidates were generated from depth connected components only. Simulator geometry was used only for scoring, using one-to-one centre matching within a 0.35 m tolerance. The source runner implements exact maximum-cardinality assignment followed by minimum total distance. Family-cluster bootstrap intervals used 500 replicates.

**Table 1. Depth-only localization under nominal and stress conditions**

| Condition | Precision (95% CI) | Recall (95% CI) | F1 (95% CI) | Mean centre error (95% CI) | p95 centre error | False proposals |
|---|---:|---:|---:|---:|---:|---:|
| Nominal, σ=5 mm, dropout 5% | 0.266 (0.235–0.299) | 0.875 (0.800–0.944) | 0.408 (0.370–0.448) | 0.152 m (0.143–0.161) | 0.241 m | 135 |
| Stress, σ=20 mm, dropout 25% | 0.152 (0.128–0.173) | 0.893 (0.810–0.965) | 0.259 (0.223–0.291) | 0.152 m (0.139–0.167) | 0.241 m | 280 |

Despite high recall, the large number of false proposals yields inadequate precision and F1 for a harvesting system. Raw first-order pinhole covariance produced marginal 95% axis coverage of [0.816, 0.980, 0.020] for nominal conditions and [0.740, 0.880, 0.000] for stress conditions on x/y/z. This shows severe under-coverage on the depth axis before calibration.

Bias and scale were adjusted using validation families only. Nominal validation included 63 matched targets per axis, with bias [0.007, 0.003, −0.140] m and scale [4.37, 1.00, 3.74], producing held-out validation-calibrated marginal coverage [0.918, 0.980, 0.898]. Stress validation included 61 matched targets per axis, with bias [0.007, −0.001, −0.129] m and scale [4.76, 1.73, 2.24], producing calibrated coverage [0.980, 0.940, 1.000]. These are marginal axis-wise intervals, not joint 3D coverage. The large bias/scale corrections indicate that the raw covariance model is inadequate.

The preliminary base-envelope reference lacks boom sections/joints/tool/actuators, load-bearing stabilizer geometry, mass, centre of gravity, payload, and soil-bearing model. Reachability computation is therefore not permitted and product-specific reachability remains **UNKNOWN**.

![Figure 2. Localization precision, recall and F1 under nominal and stress depth noise](../three-volume/figures/v2_localization_precision_recall.svg)

![Figure 3. Marginal uncertainty coverage before and after validation-only correction](../three-volume/figures/v2_uncertainty_coverage.svg)

*Figures 2–3. Marginal coverage is not joint 3D coverage; calibration uses validation families only.*

### 3.1 Evaluation and calibration boundary
The global one-to-one assignment changed the matching contract; metrics from the earlier greedy matcher are historical and must not be combined with the current run. The source runner at integrated source commit `567a4e1b8f269dfa977e555997c99b4413ae85e1` implements exact maximum-cardinality assignment followed by minimum total distance, and the regression suite includes a case in which the greedy matcher would fail. **Metadata caveat:** the V2 JSON output generated in the run still contains the old hard-coded description “greedy one-to-one”, although the source code used by the run implements exact matching. The descriptor is stale; the Thai manuscript records this discrepancy. The held-out results still show high false-proposal counts and low precision. Validation-only calibration improves marginal coverage but requires large axis-specific scaling and does not establish joint 3D uncertainty calibration. Product reachability remains UNKNOWN.

## 4. Discussion

The seed-20261231 experiment used 29 held-out families per condition and the updated global one-to-one matcher. Precision remained low (0.266 nominal; 0.152 stress), with 135 and 280 false proposals. Raw depth-axis coverage was 0.020 nominal and 0.000 stress. Validation-only calibration used 63 and 61 matched targets per axis, but the depth bias and scale remained large. The preliminary base envelope is insufficient for reachability analysis.

Camera and manipulator fixtures show that the repository contains runnable calculation paths for pinhole projection, depth-derived localization under an oracle mask, and inverse kinematics for a generic two-joint arm. Exact or near-exact results are expected in fixtures with known geometry. The localization fixture uses symmetric targets, no noise, and masks that rely on simulator point IDs. These are software checks, not measurements on coconut bunches with unknown positions.

Covariance propagation makes uncertainty assumptions explicit and enables sensitivity studies. However, first-order covariance is only as credible as its input variances and independence assumptions. It does not automatically include segmentation errors, correlated camera calibration, depth discontinuities, or non-Gaussian outliers. Covariance derived from assumed variances must not be described as empirically calibrated uncertainty.

## 5. Limitations

The current benchmark uses synthetic pinhole point-splat depth and component proposals that may include trunk/frond clutter. There is no semantic target association or real sensor calibration. The matching description in the raw JSON is stale relative to the source runner and must remain disclosed. Product geometry is incomplete, so reachability is unknown. Marginal calibration does not establish joint 3D coverage. No physical RGB-D sensor, robot, or orchard validation has been performed.

## 6. Conclusion

The retained evidence supports a synthetic depth-only localization stress benchmark, not a validated coconut-harvesting localization system. Nominal precision/F1 were 0.266/0.408; stress precision/F1 were 0.152/0.259, with 135/280 false proposals. Raw depth-axis uncertainty was severely under-covered. Validation-only marginal correction improves axis-wise coverage but does not establish joint 3D calibration. Product-specific reachability remains UNKNOWN until a complete robot/tool/stabilizer/mass/CoG/soil model and collision-checked IK evidence are available.

## Declarations

- **Funding:** To be confirmed from actual records.
- **Conflict of interest:** Pending author confirmation.
- **Ethics:** This is a computational study; the final statement must reflect actual procedures and applicable requirements.
- **Data and code availability:** Pin the branch, source commit, raw artifact, and hashes before any release.
- **Author contributions:** Record only actual, evidenced contributions.
- **AI-use disclosure:** Follow the applicable publication/assessment policy and describe actual use.

## Literature-review update (29 December 2026)

Gao et al. (2026) frame harvesting-robot perception as detection/segmentation, metric 3D localization, task-relevant pose/geometry, and environment reconstruction with an actionability gate checking coordinate consistency, uncertainty, data age, scene coverage, and downstream constraints. Coconut detection and picking-point localization have been reported (Fu et al., 2025; Fu et al., 2026), as have climbing coconut-harvesting robots (Zheng et al., 2024), RGB-D obstacle reconstruction with 6-DoF arms/Bi-RRT, and reachability/inverse-reachability maps (Liu et al., 2024; Han et al., 2025). The manuscript therefore does not claim novelty for coconut detection, picking-point localization, RGB-D mapping, DH kinematics, or generic reachability. A defensible contribution requires deterministic 3D coordinate truth, non-oracle localization with sensor uncertainty, and robot-specific actionability/reachability with false-safe accounting. Without actual robot and tool dimensions, reachability must remain UNKNOWN.

## References

1. Wang, X., Kang, H., Zhou, H., Au, W., & Chen, C. (2022). Geometry-aware fruit grasping estimation for robotic harvesting in apple orchards. *Computers and Electronics in Agriculture, 193*, 106716. https://doi.org/10.1016/j.compag.2022.106716
2. Liu, Z., Sampurno, R. M., Abeyrathna, R. M. R. D., Nakaguchi, V. M., & Ahamed, T. (2024). Development of a Collision-Free Path Planning Method for a 6-DoF Orchard Harvesting Manipulator Using RGB-D Camera and Bi-RRT Algorithm. *Sensors, 24*(24), 8113. https://doi.org/10.3390/s24248113
3. Zhang, K., Lammers, K., Chu, P., Li, Z., & Lu, R. (2024). An automated apple harvesting robot—From system design to field evaluation. *Journal of Field Robotics, 41*(7), 2384–2400. https://doi.org/10.1002/rob.22268
4. Han, J.-W., Cho, J.-H., & Kim, Y.-T. (2025). Design of Fruit Harvesting Robot System Based on a Reachability and Inverse Reachability Map. *AgriEngineering, 7*(12), 417. https://doi.org/10.3390/agriengineering7120417
5. Fu, Y., Yin, X., Zheng, H., Fu, W., & Zhang, B. (2026). Multi-target recognition and picking point location for intelligent coconut picking. *Computers and Electronics in Agriculture, 243*, 111429. https://doi.org/10.1016/j.compag.2026.111429
6. Fu, Y., Zheng, H., Wang, Z., Huang, J., & Fu, W. (2025). Detection of multi-class coconut clusters for robotic picking under occlusion conditions. *International Journal of Agricultural and Biological Engineering, 18*(1), 267–278. https://doi.org/10.25165/j.ijabe.20251801.9031
7. Zheng, H., Fu, Y., Wang, Z., Yin, X., Xia, Y., & Fu, W. (2024). Design and experiment of coconut picking robot with climbing. *Smart Agricultural Technology, 9*, 100617. https://doi.org/10.1016/j.atech.2024.100617
8. Gao, L., Wang, P., Liu, L., Liu, H., Li, J., Wu, J., & Yang, X. (2026). From visual perception to actionable information for autonomous harvesting robots: A review. *Computers and Electronics in Agriculture, 254*, 112552. https://doi.org/10.1016/j.compag.2026.112552
9. Bhattacharya, S., Arunachalam, C., Zhang, K., Li, J., Lu, R., & Li, Z. (2025). Detect, segment, cluster: Apple localization for robotic harvesting in complex orchards. *Smart Agricultural Technology, 12*, 101642. https://doi.org/10.1016/j.atech.2025.101642
10. Hossain, T., Shi, P., & Kovacs, L. (2026). Dual-detector vision and depth-aware back-projection for accurate apple detection and 3D localisation for robotic harvesting. *Robotics, 15*(2), 47. https://doi.org/10.3390/robotics15020047
11. Hu, S., Sun, M., Zhao, C., & Xiong, Y. (2026). Calibration-enhanced multi-view RGB-D vision for robust recognition and 3D localization of strawberries under occlusions. *Computers and Electronics in Agriculture, 241*, 111221. https://doi.org/10.1016/j.compag.2025.111221

**Reference note:** All DOI and bibliographic fields require independent item-by-item publisher/registry verification before submission. This English translation preserves the Thai source list and does not certify the metadata.

## Promotion-track record — 2 January 2027

This English document is a translation working draft based on the separate Thai promotion manuscript. Translation does not create new experimental evidence.

**Actions required before submission:** verify raw logs, source commit, artifact hashes, and denominators; conduct an independent clean-checkout reproduction; audit each DOI and bibliographic field; complete claim-to-evidence mapping; confirm author roles, rights, and resource permissions; and verify the current official promotion rules and work relevance.

**Status: ENGLISH TRANSLATION DRAFT 0.1 / HOLD FOR FINAL PROMOTION USE.**


## 7. Experimental design, preregistration, and protocol status
The experiment followed the existing protocol matrix and Amendment 1.1, which specified exact maximum-cardinality one-to-one assignment within a 0.35 m tolerance, coordinate-frame integrity, and family-cluster bootstrap before the fresh-seed campaign. The run used seed 20261231, 180 scene families, and 29 held-out test families per condition. Nominal depth sigma/dropout were 0.005 m/0.05; stress values were 0.020 m/0.25. This is an exploratory synthetic benchmark.

## 8. Error and robustness analysis
Main errors were 135 nominal and 280 stress false proposals, with raw depth-axis marginal coverage of 0.020 and 0.000. Validation-only correction changes marginal coverage but does not establish joint 3D calibration. The JSON matching descriptor still says “greedy one-to-one” although the source runner uses exact assignment; this metadata discrepancy is disclosed in the manuscript, protocol and reanalysis report and the raw artifact has not been rewritten.

## 9. Scientific contributions and practical implications
The evidence supports a stress-audit benchmark for depth-only localization and a separation between localization and robot-specific reachability. It does not establish localization with a physical sensor or an actual robot. Product reachability remains UNKNOWN because boom/joint/tool/actuator geometry, stabilizer geometry, mass, centre of gravity, payload and soil-bearing model are incomplete.

## 10. Data availability statement
Raw nominal/stress JSON, scenario logs and uncertainty logs are retained in artifact 18270791114; hashes and reanalysis are documented in `RAW_ARTIFACT_REANALYSIS_20270102.md`. Further distribution requires rights and permission review.

## 11. Code availability statement
Source runners and geometry tools are retained under `research/three-volume/tools/` on the branch listed in the repository README. Public-release status, licensing, and contributor rights must be confirmed before distribution.

## 12. Funding, conflict of interest, authorship, and AI-use disclosure
- **Funding:** [Confirm from actual records.]
- **Conflict of interest:** [All authors to confirm.]
- **Author contributions:** [Enter only actual roles, agreed proportions, evidence and certifications.]
- **AI-use disclosure:** Generative AI was used to assist drafting/editing and support analysis/review in the workflow. Human authors must verify methods, numbers, references and conclusions and remain responsible for the final manuscript under applicable policy.

## 13. Appendices and supplementary materials
A. Coordinate-frame/units contract; B. camera and depth-noise configuration; C. raw candidate/ground-truth match logs; D. uncertainty calibration and bootstrap outputs; E. robot-geometry and UNKNOWN-reachability register; F. code, tests, source hashes and claim-to-evidence mapping.


## Supplementary illustrative reference-arm reachability benchmark
Because no product robot geometry is available, an explicitly illustrative reference model was created to test the method only: fixed-base 3-DOF (base yaw/shoulder pitch/elbow pitch), links 1.40 m + 1.00 m, fixed 0.25 m tool extension, yaw ±90°, shoulder −20° to 110°, elbow 5° to 145°, yaw-axis height 1.20 m, assumed base mass 90 kg, CoG [0,0,0.55] m, four outriggers/support radius 0.65 m, tool 3 kg, and payload 2 kg. Mass/CoG/stabilizer values are documented assumptions but are not used in torque, tipping, or soil-bearing calculations. Obstacles are sphere proxies and path collision is sampled at 21 joint-space interpolants.

A 100-point target grid (radial 0.8–2.4 m, azimuth −60° to +60°, height 2.0–3.8 m) was evaluated. Workspace sampling tested 392 joint configurations, of which 390 passed the obstacle check, occupying 367 voxels at 0.1 m resolution. Target outcomes were 59 reachable within this model, 41 unknown (40 had no IK solution within the joint/search limits; one sampled path collided), and zero proven unreachable. “Reachable” means only feasible under the stated kinematic/obstacle assumptions; unknown is not unreachable. This is a reference benchmark, not product reachability, and the target grid is not linked directly to the V2 localization artifact. See `REFERENCE_ROBOT_BENCHMARK_REPORT_20270102.md`.


## Supplementary visual figure

![Supplementary Figure S2. Conceptual simulated orchard, target coordinate frame, and reference workspace classification. Reachability labels are explanatory and must not be interpreted as measured reachability of a physical harvesting robot.](../three-volume/figures/promotion_paper2_3d_reachability_visuals.svg)

*Supplementary Figure S2. Conceptual simulated orchard, target coordinate frame, and reference workspace classification. Reachability labels are explanatory and must not be interpreted as measured reachability of a physical harvesting robot.*

Interpret this figure strictly as synthetic/simulated/conceptual illustration, not field photography or empirical experimental evidence.
