# PUI89-PSP-C02 — Volume 2 — Full Manuscript Working Draft (English)

**Permanent Research ID:** `PUI89-PSP-C02`  
**Research series:** PUI89 Synthetic-Only Coconut Research (PSP)  

**Title:** Family-Disjoint Stress Evaluation of Depth-Only Coconut-Bunch Localization and Pinhole Uncertainty in Synthetic Orchard Scenes  
**Document status:** Manuscript Draft D — evidence-locked working manuscript based on the current depth-only stress pilot and current-head CI artifact. Precision, uncertainty calibration and product-specific reachability remain inadequate/unknown. **Not approved for submission.**

## Abstract

**Background:** Robotic harvesting requires target localization in three dimensions, but a detected target is not necessarily reachable by a particular robot. Depth noise, missing measurements, false proposals, coordinate-frame errors, and uncertainty calibration can all affect actionability.

**Objective:** This study evaluates a depth-only synthetic benchmark for coconut-bunch localization, explicitly separating simulator-ground-truth localization from robot-specific reachability.

**Methods:** A deterministic simulator generated 180 scene families. Nominal and stress conditions were evaluated on family-disjoint test partitions with 29 held-out families per condition. Candidate-to-ground-truth matching used exact maximum-cardinality one-to-one assignment followed by minimum total 3D distance, with a fixed 0.35 m centre tolerance. The nominal condition used 5 mm depth noise and 5% dropout; the stress condition used 20 mm noise and 25% dropout. Family-cluster bootstrap intervals were computed from the recorded evaluation protocol. Validation-only bias and scale corrections were assessed separately from raw uncertainty.

**Results:** Nominal precision, recall, and F1 were 0.266, 0.875, and 0.408, respectively; stress-condition values were 0.152, 0.893, and 0.259. False proposals numbered 135 in the nominal condition and 280 in the stress condition. Raw marginal 95% axis-wise uncertainty coverage in the depth axis was 0.020 nominally and 0.000 under stress. Validation-derived corrections improved held-out marginal axis coverage, but did not establish joint 3D calibration. Product-specific robot reachability remains UNKNOWN because the complete robot, tool, stabilizer, payload, centre-of-gravity, and soil-interaction model is not defined.

**Conclusions:** The current results expose substantial precision and uncertainty-calibration limitations in the depth-only proposal pipeline. They do not establish reliable picking-point localization, collision-free actionability, or reachability for a physical robot. The benchmark is a simulator-bounded engineering evaluation, not real-world validation.

**Keywords:** coconut harvesting; depth-only localization; 3D coordinates; synthetic benchmark; uncertainty calibration; false proposals; robot reachability; family-disjoint evaluation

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

### 1.4 Related work and novelty positioning

High-performance fruit localization from RGB-D data is already established. Bhattacharya et al. (2025) combined vision-language detection, instance segmentation and DBSCAN clustering, reporting 7.7 mm mean absolute localization error on 219 apples across indoor/outdoor scenes and an in-field harvesting platform. Hossain et al. (2026) combined YOLOv8, Mask R-CNN and depth-aware back-projection, reporting an F1-score of 93.3% and 86.42 FPS. Hu et al. (2026) reported 6.3 mm 3D localization under occlusion using calibrated multi-view RGB-D fusion. These studies use different sensors, datasets and task definitions and are not direct head-to-head comparisons. The current seed-20261231 depth-only benchmark records F1 0.408 nominally and 0.259 under stress, with mean centre error 0.152 m in both conditions; it should not be presented as a competitive state-of-the-art localizer. Accordingly, this paper is positioned as a family-disjoint synthetic stress audit of depth-component proposal failure and pinhole uncertainty miscalibration—not as a new state-of-the-art localization method. Its contribution hypothesis is the explicit separation of deterministic 3D simulator truth, non-oracle depth-component proposals, validation-only marginal uncertainty correction, and a fail-closed robot-geometry gate. Product reachability remains UNKNOWN.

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

In the reported V2 experiment, each of the 180 deterministic scene families contains one to three synthetic fruit ellipsoids placed in front of a simplified trunk/frond background. Fruit centres are sampled within the declared camera-frame volume (x approximately −0.50 to +0.50 m, y approximately −0.12 to +0.12 m, z 3.3–4.5 m); ellipsoid radii are sampled within the ranges encoded by the runner. The scene renderer projects surface samples into the pinhole image and records simulator-derived object centres, radii, instance masks, and scene-family identifiers. Family assignment uses a deterministic SHA-256-derived bucket split, with 70% train, 15% validation and 15% test allocation at family level.

The current V2 scenes do not model a complete coconut palm canopy, realistic bunch/stalk topology, terrain, wind, or a physical orchard. They use a simplified trunk/frond proxy and synthetic ellipsoid targets. The exact target centre is ground truth only within this declared scene geometry. The localizer generates proposals from depth connected components; simulator object geometry is used only after inference for scoring and uncertainty evaluation.

### 2.4 Virtual sensor model

The reported seed-20261231 V2 run uses the deterministic 3D point-splat scene renderer and a pinhole camera raster of 96 × 72 pixels. The declared intrinsics are fx = fy = 85 pixels, cx = 47.5 pixels, and cy = 35.5 pixels. The camera coordinate convention is x-right, y-down, z-forward, with distances in metres. The renderer generates a z-buffer from projected ellipsoid surface samples; this provides exact depth only relative to the synthetic scene geometry, not a calibrated physical sensor.

The stress wrapper perturbs valid depth samples with zero-mean Gaussian noise and independently drops valid pixels to zero. The nominal condition uses σ = 0.005 m and 5% dropout; the stress condition uses σ = 0.020 m and 25% dropout. A nuisance pass uses fixed illumination level 0.75, texture strength 0.05, and a scene-specific occlusion fraction sampled from 0–0.12. The depth-component localizer receives the declared intrinsics, an absolute depth-jump threshold of max(0.025 m, 4σ), a 2% relative depth-jump threshold, component-size limits, and an expected depth range of 2.5–5.5 m. Proposals outside the subsequent 8–900 pixel count range are excluded. Simulator instance geometry is used only for evaluation matching; proposals are generated from depth components, not from simulator masks.

The 2D orthographic renderer and its constant-per-fruit depth proxy are legacy fixtures and are not used to generate the reported V2 point-splat depth scenes. The virtual sensor remains simplified: no physical sensor calibration, lens distortion, temporal correlation, multipath, reflective-surface failure model, or measured orchard noise distribution is represented. The results therefore quantify performance under the declared synthetic pinhole/noise model only.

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

The fresh seed-20261231 depth-only rerun used 180 synthetic scene families, with 29 held-out test families per condition. Proposals were generated exclusively from depth connected components; simulator geometry was used only for one-to-one scoring within a fixed 0.35 m centre tolerance. Candidate-to-truth assignment was corrected to exact maximum-cardinality matching followed by minimum total distance, avoiding candidate-order greedy undercounting. Family-cluster bootstrap intervals use 500 resamples.

**Table 1. Depth-only localization performance under nominal and stress conditions.**

| Condition | Precision (95% CI) | Recall (95% CI) | F1 (95% CI) | Mean centre error (95% CI) | p95 centre error | False proposals |
|---|---:|---:|---:|---:|---:|---:|
| Nominal, σ=5 mm, 5% dropout | 0.266 (0.235–0.299) | 0.875 (0.800–0.944) | 0.408 (0.370–0.448) | 0.152 m (0.143–0.161) | 0.241 m | 135 |
| Stress, σ=20 mm, 25% dropout | 0.152 (0.128–0.173) | 0.893 (0.810–0.965) | 0.259 (0.223–0.291) | 0.152 m (0.139–0.167) | 0.241 m | 280 |

High recall remains accompanied by many false proposals, so precision and F1 are inadequate for a harvesting system. The raw first-order pinhole covariance model produced marginal 95% axis coverage [0.816, 0.980, 0.020] for nominal x/y/z and [0.740, 0.880, 0.000] under stress. The depth-axis uncertainty remains severely under-covered before calibration.

A bias and scale correction was fitted on validation families only. Nominal validation contained 63 matched targets per axis, with bias [0.007, 0.003, −0.140] m and scale factors [4.37, 1.00, 3.74]; held-out validation-calibrated marginal coverage was [0.918, 0.980, 0.898]. Stress validation contained 61 matched targets per axis, with bias [0.007, −0.001, −0.129] m and scale factors [4.76, 1.73, 2.24]; held-out calibrated coverage was [0.980, 0.940, 1.000]. These are marginal axis-wise intervals, not joint 3D coverage. Large bias/scale corrections show that the raw covariance model remains poorly specified.

The preliminary base-envelope geometry reference remains incomplete: boom sections/joints/tool/actuators, load-bearing stabilizer geometry, mass, centre of gravity, payload and soil-bearing model are missing. Reachability computation remains disabled and product reachability remains **UNKNOWN**.

![Figure 2. V2 localization precision, recall and F1 under nominal and stress depth conditions](../figures/v2_localization_precision_recall.svg)

![Figure 3. V2 marginal uncertainty coverage before and after validation-only correction](../figures/v2_uncertainty_coverage.svg)

*Figures 2–3. Marginal coverage is not joint 3D coverage; calibration uses validation families only.*

### 3.1 Evaluation and calibration boundary

The global one-to-one assignment correction changes the matching contract; prior greedy-matcher metrics are historical and are not pooled with this rerun. The source commit implements exact maximum-cardinality one-to-one assignment followed by minimum total distance, and the regression test exercises the greedy-counterexample case. **Artifact metadata caveat:** the V2 JSON descriptor emitted by this run still contained the stale string “greedy one-to-one”; the implementation in the tested source commit was already the exact matcher. The descriptor string has since been corrected in the branch, but this correction did not regenerate a new benchmark artifact. The held-out results still show high false-proposal counts and weak precision. Validation calibration improves marginal coverage but requires substantial axis-specific scale inflation and does not establish joint 3D uncertainty calibration. Reachability remains UNKNOWN.

## 4. Discussion

The fresh seed-20261231 rerun uses 29 held-out families per condition and the corrected global one-to-one matcher. Precision remains low (0.266 nominal; 0.152 stress), with 135 and 280 false proposals, respectively. Raw depth-axis coverage remains 0.020 nominal and zero under stress. Validation-only correction improves marginal coverage using 63 and 61 matched targets per axis, but large bias/scale corrections and non-joint intervals remain major limitations. The preliminary base envelope is insufficient for robot-specific reachability.

The camera and manipulator fixtures demonstrate that the repository contains executable mathematical paths for pinhole projection, depth-derived localization under an oracle mask, and inverse-kinematics solving for a generic two-link arm. Their exact or near-exact answers are expected because the fixtures use known geometry and, for localization, a symmetric noise-free target with simulator point-ID masking. They are software checks, not estimates of performance on unknown coconut bunches.

The added covariance propagation makes uncertainty assumptions explicit and can support sensitivity studies, but first-order covariance is only as credible as its input variances and independence assumptions. It does not automatically account for segmentation errors, correlated camera calibration, depth discontinuities, or non-Gaussian outliers. A covariance matrix computed from assumed variances must not be described as empirically calibrated uncertainty.

The sampled workspace and generic DH collision utilities are useful scaffolding for reproducible geometry experiments. They do not yet represent a named coconut-harvesting robot, its complete links/tool/base/stabilizers, structural deflection, payload, or dynamic constraints. A finite joint grid may miss narrow feasible regions; likewise, collision-free samples do not prove that the continuous path between samples is collision-free. The new sampled swept-trajectory checker must therefore be treated as a conservative screening utility only after its geometric assumptions and sampling resolution are reported.

The central scientific question remains open: whether a deterministic scene-graph and coordinate-frame contract, combined with uncertainty-aware localization and independently auditable robot reachability, adds value beyond existing orchard RGB-D and reachability methods. The current fixtures do not answer that question. A full study requires a 3D orchard scene graph, non-oracle target localization, controlled sensor perturbations, a fully specified robot model, family-held-out tests, and a false-safe analysis in which unknown cases are never counted as reachable.

## 5. Limitations

The repository's current camera model is a mathematical pinhole fixture, not a validated sensor model. The depth-localization demonstration uses an oracle mask and symmetric noise-free geometry. A full 3D orchard scene graph, non-oracle segmentation/localization, calibrated sensor-noise study, product-specific robot geometry, complete tool/base/stabilizer collision model, and independent robot validation remain absent. The two-link DH arm is generic. Sampled workspace voxels are approximate, and the swept-trajectory checker samples intermediate joint configurations using simplified capsule/sphere geometry; neither proves continuous reachability or continuous swept-volume clearance. Structural compliance, wind, vibration, crop motion, base stability, payload, and dynamic feasibility are not modelled. The current work therefore cannot support physical reach claims, including a specific maximum reach distance.

## 6. Conclusion

The current work provides a protocol and tested fixtures separating simulator truth, sensor-estimated position and robot reachability. With 29 held-out families per condition, corrected depth-only localization achieved F1 0.408 nominal and 0.259 under stress, but precision remained 0.266/0.152 with 135/280 false proposals. Raw depth-axis marginal coverage remained 0.020/0.000. Validation-only marginal correction improves coverage but does not make the estimator suitable for harvesting decisions. A stronger contribution requires better segmentation/association, realistic depth-error models, a complete product robot model and independent evaluation. Reachability remains UNKNOWN.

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


9. Bhattacharya, S., Arunachalam, C., Zhang, K., Li, J., Lu, R., & Li, Z. (2025). Detect, segment, cluster: Apple localization for robotic harvesting in complex orchards. *Smart Agricultural Technology, 12*, 101642. https://doi.org/10.1016/j.atech.2025.101642
10. Hossain, T., Shi, P., & Kovacs, L. (2026). Dual-detector vision and depth-aware back-projection for accurate apple detection and 3D localisation for robotic harvesting. *Robotics, 15*(2), 47. https://doi.org/10.3390/robotics15020047
11. Hu, S., Sun, M., Zhao, C., & Xiong, Y. (2026). Calibration-enhanced multi-view RGB-D vision for robust recognition and 3D localization of strawberries under occlusions. *Computers and Electronics in Agriculture, 241*, 111221. https://doi.org/10.1016/j.compag.2025.111221

**Reference verification:** Author lists, titles, publication years, volume/article numbers, and DOI identifiers were checked against publisher/index records during this revision. Recheck the journal's citation style before submission.


## Revision B — additional implementation and evidence boundary

This revision incorporates the CPU-first tools added to the research branch: scene-family cluster bootstrap and calibration metrics (Volume 1); sampled joint-grid workspace estimation and first-order pose covariance propagation (Volume 2); time-expanded dynamic-occupancy A* and sampled joint-trajectory collision screening (Volume 3). The focused regression tests are included in the repository's three-volume suite. On commit `7905f7a1f3d6c99b3bec1456fe980acd1e3e744b`, the automatically triggered Coconut Research CI passed 95/95 tests (24 existing tool tests plus 71 three-volume tests) on both push and pull-request events. A subsequent README-only correction is present at commit `cab4ef2e22947a47d7e2fab2d1700828256fb0b3`; its repository-wide workflow rerun must be checked separately. Passing software tests verifies tested code paths and invariants, not the scientific hypotheses or the validity of the simulator as a model of real orchards.


## Revision B2 — experiment protocol and Thai manuscript harmonization — 2026-12-29

The repository now includes the prospective [Three-Volume Experiment Preregistration and Evaluation Matrix](../EXPERIMENT_PREREGISTRATION_AND_EVALUATION_MATRIX.md). It specifies family-level split isolation, deterministic run identity, cluster-aware uncertainty analysis, raw evidence retention, volume-specific factors/baselines/metrics, negative controls and stop/go gates. It is a protocol document; no new confirmatory experiment is claimed.

The Thai companion manuscripts were harmonized to this Draft B evidence boundary in commit `e361ee66bf2ff157d7597d2a3b086cb7c03e8ed2`. All six manuscripts are working drafts. Full scientific benchmark execution, novelty validation, independent reproduction and journal approval remain open. **Submission status: NO-GO.**


## Documentation closeout — 2026-12-29

**GPT documentation status:** complete for the evidence currently available in the repository. This is a full-text, evidence-bounded working manuscript, not a journal-ready or accepted paper.

- Latest verified GitHub Actions evidence: [Coconut Research CI run 52820934589](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52820934589) — successful on tested source commit `0c7dd505fb6a7ac3f5e90d6782855ea86c175853`; [evidence artifact 18270791114](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52820934589/artifacts/18270791114). The run completed 24 standard-library tests and 116 three-volume regression tests (140/140 total), plus fresh-seed integrated synthetic campaigns.
- The tested source commit completed 24 standard-library tool tests and 116 three-volume regression tests (140/140 passed), plus shared-data audit, 800-scene rendering audit, integrated V1/V2/V3 campaigns, dynamic-retreat, compound-fault and artifact-generation steps. All 12 PR workflow checks completed successfully.
- Numerical claims are limited to the declared synthetic pilot and logged denominators. CI success verifies tested software paths and recorded simulator runs; it does not establish external validity, biological truth, real-orchard performance or physical safety.
- Literature positioning is linked from the research README. The search is focused, not systematic/exhaustive, and not every reference has completed a final publisher/Crossref metadata audit.

**Submission remains NO-GO.** Remaining gates require new scientific evidence or author/journal decisions: volume-specific experiments, independent clean-checkout reproduction, complete provenance/licence/origin review, systematic literature screening, final reference audit, target-journal scope/ranking/fee/template checks, and author-confirmed declarations. Do not invent affiliations, funding, ethics approvals, ORCIDs or conflicts.
