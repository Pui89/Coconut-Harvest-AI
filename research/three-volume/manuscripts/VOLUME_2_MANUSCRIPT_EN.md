# PUI89-PSP-C02 — Volume 2 — Full Manuscript Working Draft (English)

**Permanent Research ID:** `PUI89-PSP-C02`  
**Research series:** PUI89 Synthetic-Only Coconut Research (PSP)  

**Title:** Family-Disjoint Stress Evaluation of Depth-Only Coconut-Bunch Localization and Pinhole Uncertainty in Synthetic Orchard Scenes  
**Document status:** Manuscript Draft C — evidence-locked working manuscript based on the current depth-only stress pilot and current-head CI artifact. Precision, uncertainty calibration and product-specific reachability remain inadequate/unknown. **Not approved for submission.**

## Abstract

### Background
Robotic harvesting requires more than detecting a fruit in an image. Image-space detection, 3D localization, and mechanical reachability are distinct inference and feasibility problems. A visible target may still be outside a robot's collision-free workspace.

### Objective
This study proposes a reproducible synthetic benchmark that derives exact target geometry from a simulator scene graph and evaluates 3D localization separately from robot reachability.

### Methods
The synthetic evaluation protocol defines world, tree, base, camera, and tool coordinate frames; SI units; transform conventions; virtual RGB-D calibration; depth validity; and deterministic scene seeds. Ground-truth target positions and geometry are derived directly from scene state. Localization estimates are compared with simulator coordinates. Reachability is evaluated only when a named, complete robot model is available; otherwise the result is UNKNOWN. Any future model must include joint limits, inverse kinematics, collision geometry, workspace constraints, and clearance margins. Reachability labels are restricted to reachable, unreachable, or unknown.

### Results

**Exploratory depth-only stress pilot (not confirmatory).** One hundred eighty scene families were evaluated with 29 held-out test families per condition. Under nominal depth noise (σ=5 mm; 5% dropout), the depth-component proposal pipeline achieved precision 0.280 (95% family-cluster interval 0.238–0.323), recall 0.900 (0.814–0.979), F1 0.427 (0.372–0.481), and mean matched-centre error 0.148 m (0.141–0.159). Under stress (σ=20 mm; 25% dropout), precision was 0.160 (0.139–0.181), recall 0.883 (0.800–0.963), F1 0.270 (0.239–0.302), and mean error 0.159 m (0.152–0.174). Raw first-order covariance had zero marginal 95% coverage on the depth axis. Validation-only bias/scale correction improved held-out marginal coverage but required 37 nominal and 44 stress matched validation targets per axis, with large depth-axis bias. A preliminary base-envelope study is now linked, but boom, tool, load-bearing stabilizer, mass, centre-of-gravity and payload geometry remain missing; reachability stays UNKNOWN.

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

### 1.4 Related work and novelty positioning

High-performance fruit localization from RGB-D data is already established. Bhattacharya et al. (2025) combined vision-language detection, instance segmentation and DBSCAN clustering, reporting 7.7 mm mean absolute localization error on 219 apples across indoor/outdoor scenes and an in-field harvesting platform. Hossain et al. (2026) combined YOLOv8, Mask R-CNN and depth-aware back-projection, reporting an F1-score of 93.3% and 86.42 FPS. Hu et al. (2026) reported 6.3 mm 3D localization under occlusion using calibrated multi-view RGB-D fusion. These studies use different sensors, datasets and task definitions and are not direct head-to-head comparisons, but they establish a substantially higher performance context than the present depth-only component baseline (F1 0.427 nominal, 0.270 stress; mean error 148–159 mm). Accordingly, this paper is positioned as a family-disjoint synthetic stress audit of depth-only proposal failure and pinhole uncertainty miscalibration—not as a new state-of-the-art localization method. Its contribution hypothesis is the explicit separation of deterministic 3D simulator truth, non-oracle depth proposals, validation-only uncertainty correction, and a fail-closed robot-geometry gate. Product reachability remains UNKNOWN.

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

The depth-only multi-target pilot used 180 synthetic scene families, with 29 held-out test families per condition. At inference, proposals were generated from depth connected components; simulator geometry was used only for one-to-one scoring within a fixed 0.35 m centre tolerance. Trunk/frond clutter remained in the proposal space. Family-cluster bootstrap intervals used 500 resamples of the 29 test families.

| Condition | Precision (95% CI) | Recall (95% CI) | F1 (95% CI) | Mean centre error (95% CI) | p95 centre error |
|---|---:|---:|---:|---:|---:|
| Nominal, σ=5 mm, 5% dropout | 0.280 (0.238–0.323) | 0.900 (0.814–0.979) | 0.427 (0.372–0.481) | 0.148 m (0.141–0.159) | 0.194 m |
| Stress, σ=20 mm, 25% dropout | 0.160 (0.139–0.181) | 0.883 (0.800–0.963) | 0.270 (0.239–0.302) | 0.159 m (0.152–0.174) | 0.236 m |

High recall is accompanied by many false proposals (139 nominal and 279 stress), so precision and F1 remain inadequate for a harvesting system. The first-order pinhole covariance model initially showed raw marginal 95% coverage of [0.833, 0.981, 0.000] on x/y/z for nominal data and [0.679, 0.849, 0.000] for stress data. This exposes a large systematic depth-axis bias.

A bias and scale correction was fit using validation families only. Nominal validation contained 37 matched targets per axis and produced bias [0.010, −0.005, −0.133] m with scale factors [5.53, 1.00, 7.90]; held-out marginal coverage was [1.000, 0.981, 1.000]. Stress validation contained 44 matched targets per axis and produced bias [−0.003, −0.001, −0.132] m with scale factors [4.99, 2.20, 1.21]; held-out coverage was [0.981, 0.981, 0.906]. These are marginal axis-wise intervals, not joint 3D coverage. The large depth-axis bias and scale factors show that the original covariance model is not calibrated.

A preliminary base-envelope geometry reference has been connected from the PUI89 coconut-crawler study: stowed length 2.4–2.8 m, width 1.35–1.60 m, height 1.65–1.95 m, deployed stabilizer width 2.8–3.6 m, and ground clearance 0.35–0.50 m. However, boom sections/joints/tool/actuators, load-bearing stabilizer geometry, mass, centre of gravity, payload and soil-bearing model are missing. The source is preliminary and not frozen for manufacture. Reachability computation is explicitly disabled and product reachability remains UNKNOWN.

![Figure 2. V2 localization precision, recall and F1 under nominal and stress depth conditions](../figures/v2_localization_precision_recall.svg)

![Figure 3. V2 marginal uncertainty coverage before and after validation-only correction](../figures/v2_uncertainty_coverage.svg)

*Figures 2–3. Marginal coverage is not joint 3D coverage; calibration uses validation families only.*

### 3.x Post-hoc family-level statistical audit

The retained test predictions were reanalysed with 10,000 family-cluster bootstrap replicates, restricting localization estimates to the 29 held-out test families in each condition. Nominal precision was 0.280 (95% interval 0.238–0.323), recall 0.900 (0.814–0.979), and F1 0.427 (0.372–0.481), with 139 false proposals (mean 4.79 per test family). The family-cluster interval for matched 3D error was 0.141–0.159 m. Under stress, precision was 0.160 (0.139–0.181), recall 0.883 (0.800–0.963), and F1 0.270 (0.239–0.302), with 279 false proposals (mean 9.62 per test family); the matched-error interval was 0.152–0.174 m. Raw depth-axis 95% marginal coverage remained 0/54 nominal and 0/53 stress. Validation-calibrated marginal coverage was 54/54, 53/54 and 54/54 for x/y/z nominal, and 52/53, 52/53 and 48/53 under stress. These are marginal axis-wise results from small samples, not joint 3D calibration. Reachability remains UNKNOWN.

## 4. Discussion

The expanded V2 pilot now uses 29 held-out families per condition. Precision remains low (0.280 nominal; 0.160 stress), and raw depth-axis coverage remains zero. Validation-only correction improves marginal coverage using 37–44 matched validation targets per axis, but the large bias/scale and non-joint intervals remain a major limitation. The preliminary base envelope is insufficient for robot-specific reachability.

The camera and manipulator fixtures demonstrate that the repository contains executable mathematical paths for pinhole projection, depth-derived localization under an oracle mask, and inverse-kinematics solving for a generic two-link arm. Their exact or near-exact answers are expected because the fixtures use known geometry and, for localization, a symmetric noise-free target with simulator point-ID masking. They are software checks, not estimates of performance on unknown coconut bunches.

The added covariance propagation makes uncertainty assumptions explicit and can support sensitivity studies, but first-order covariance is only as credible as its input variances and independence assumptions. It does not automatically account for segmentation errors, correlated camera calibration, depth discontinuities, or non-Gaussian outliers. A covariance matrix computed from assumed variances must not be described as empirically calibrated uncertainty.

The sampled workspace and generic DH collision utilities are useful scaffolding for reproducible geometry experiments. They do not yet represent a named coconut-harvesting robot, its complete links/tool/base/stabilizers, structural deflection, payload, or dynamic constraints. A finite joint grid may miss narrow feasible regions; likewise, collision-free samples do not prove that the continuous path between samples is collision-free. The new sampled swept-trajectory checker must therefore be treated as a conservative screening utility only after its geometric assumptions and sampling resolution are reported.

The central scientific question remains open: whether a deterministic scene-graph and coordinate-frame contract, combined with uncertainty-aware localization and independently auditable robot reachability, adds value beyond existing orchard RGB-D and reachability methods. The current fixtures do not answer that question. A full study requires a 3D orchard scene graph, non-oracle target localization, controlled sensor perturbations, a fully specified robot model, family-held-out tests, and a false-safe analysis in which unknown cases are never counted as reachable.

## 5. Limitations

The repository's current camera model is a mathematical pinhole fixture, not a validated sensor model. The depth-localization demonstration uses an oracle mask and symmetric noise-free geometry. A full 3D orchard scene graph, non-oracle segmentation/localization, calibrated sensor-noise study, product-specific robot geometry, complete tool/base/stabilizer collision model, and independent robot validation remain absent. The two-link DH arm is generic. Sampled workspace voxels are approximate, and the swept-trajectory checker samples intermediate joint configurations using simplified capsule/sphere geometry; neither proves continuous reachability or continuous swept-volume clearance. Structural compliance, wind, vibration, crop motion, base stability, payload, and dynamic feasibility are not modelled. The current work therefore cannot support physical reach claims, including a specific maximum reach distance.

## 6. Conclusion

The current work provides a protocol and tested fixtures separating simulator truth, sensor-estimated position and robot reachability. With 29 held-out families, depth-only localization achieved F1 0.427 nominal and 0.270 under stress, with many false proposals and zero raw depth-axis coverage. Validation-only marginal correction improves coverage but does not make the estimator suitable for harvesting decisions. A stronger contribution requires better segmentation/association, realistic depth-error models, a complete product robot model and independent evaluation. Reachability remains UNKNOWN.


### 2.9 Equipment, computing environment, and software actually used

This is a computational/simulation study. No physical coconut-harvesting robot, orchard deployment, laboratory sensor rig, or calibrated field instrument is claimed as having been used in the reported experiments. The exact GitHub-hosted runner hardware (CPU model, RAM, GPU model/VRAM and storage) for each cited run is **NOT VERIFIED in the manuscript evidence currently retained**. The repository owner's development laptop specification is not substituted for the machine that executed a particular CI job.

| Item | Evidence-backed statement | Status |
|---|---|---|
| Physical robot / harvesting mechanism | No product-specific physical robot was used in the reported campaigns | NOT APPLICABLE to these software-only campaigns |
| Physical camera / depth sensor | No physical camera or depth sensor measurement is claimed | NOT APPLICABLE |
| Execution CPU / RAM / GPU | Per-run runner inventory must be taken from the archived CI environment report; not stated here without that report | NOT VERIFIED |
| Operating system / architecture | CI workflow environment is runner-managed; exact per-run image/version must be linked to the run artifact | NOT VERIFIED |
| Python / runtime version | Must be taken from the run's environment report and dependency manifest; do not infer from workflow defaults | NOT VERIFIED |
| Simulator / renderer / libraries | Exact versions and commit-to-run mapping must be listed in the supplementary software manifest | NOT VERIFIED |
| CAD / physical engineering software | Not used to produce the reported computational benchmark results | NOT APPLICABLE |

A submission-grade software inventory must provide package name, exact version, licence, provenance/origin review, and the experiment/run IDs in which each package was used. Software merely available in the repository or on a developer's computer is not evidence of use.

### 2.10 Dataset, provenance, and data management

The evaluated records are synthetic and simulator-generated. The source-of-truth boundary is the declared simulator state and the versioned generation rules. The manuscript does not claim a licensed real-orchard image collection, biological reference measurements, or human-labelled ground truth. A final dataset manifest must identify generator version, scene-family IDs, seeds, split assignment, record counts, schema version, hashes, excluded records, and rights/provenance review for every external asset or dependency. Until the complete file-level review and frozen manifest are attached, dataset provenance and release completeness remain **NOT VERIFIED**.

### 2.11 Experimental protocol and reproducibility record

The reported pilot results are exploratory and must be interpreted only within the stated synthetic scenario distribution. The final reproducibility package must link each table and figure to: (i) source commit SHA, (ii) workflow/run ID, (iii) command and configuration, (iv) seed list, (v) input/split manifest hash, (vi) raw prediction or event log, (vii) analysis script, and (viii) generated artifact checksum. The run-specific records are the authority; prose values must be reconciled against them before submission. No unrecorded rerun, hardware execution, or independent reproduction is implied.

### 2.12 Statistical reporting and unit of analysis

Scene family / hazard family is the clustering unit where family-level resampling is reported. Images, targets, or repeated scenario variants within one family must not be treated as independent experimental units. Confidence intervals and p-values are conditional on the sampled synthetic benchmark and the specified analysis; they do not establish external validity. Post-hoc analyses must remain labelled post-hoc. Any changed threshold, metric, exclusion rule, or analysis after inspecting test results must be disclosed.

### 2.13 Figure and table evidence register

| Item | Content | Evidence requirement |
|---|---|---|
| Figure 1–6 (where present) | Existing manuscript-linked SVG result plots | Verify each SVG exists at the linked path, is generated from the cited run's raw outputs, and has a recorded checksum |
| Result tables | Metrics reproduced in Section 3 | Reconcile every value and denominator with raw run outputs and analysis scripts |
| Workflow / architecture diagrams | Conceptual diagrams, if added | Label as design diagrams, not empirical results |
| Synthetic examples | Generated image samples, if added | Label clearly as synthetic and include generator/seed provenance |

At this stage, the manuscript-linked figures are **NOT VERIFIED by this document-only audit**. A Markdown image reference is not proof that the file exists, is current, or matches the reported run. Missing plots must not be replaced with illustrative or fabricated data.

### 2.14 Supplementary materials and reproducibility package

The intended supplement should contain: (S1) dataset schema and data dictionary; (S2) generator and label-rule specification; (S3) frozen split manifest and hashes; (S4) software/dependency and licence/provenance manifest; (S5) hardware/runner environment report per run; (S6) exact commands/configurations/seeds; (S7) raw predictions or event logs; (S8) metric/statistical analysis scripts; (S9) figure-generation scripts and checksums; and (S10) CI logs and artifact index. Items not actually present in a release must be marked NOT RUN or NOT VERIFIED, not described as included.

## Structured discussion and conclusion checklist

The Discussion must answer each research question using the reported evidence, compare only with verified prior work, explain negative results and failure modes, and distinguish exploratory from confirmatory analysis. It must not introduce new unreported results. The Limitations section must identify simulator fidelity, sampling, leakage risks, oracle/privileged inputs, missing independent reproduction, and absent physical validation. The Conclusion must state only what the synthetic experiments support and list what remains unknown. These are editorial requirements, not additional experimental findings.


### Topic-specific evidence interpretation — C02

The study separates target localization from mechanical reachability. The reported depth-only pilot has low precision and F1, high false-proposal counts, and zero raw marginal 95% coverage on the depth axis. Validation-only correction improves marginal axis coverage but does not establish joint 3D calibration. A preliminary base envelope is not a complete harvesting robot model. Because boom, joints, tool, actuators, stabilizer load path, mass, centre of gravity, payload, soil interaction, and collision geometry are incomplete, product-specific reachability must remain **UNKNOWN**. Do not convert target localization metrics into a reachability success rate.


## Expanded scientific specification — C02

### 1.5 Research construct and estimands

This study separates two questions that are often conflated: where the target is estimated to be, and whether a particular machine can physically reach it. Localization error is an estimator-performance quantity. Reachability is a feasibility predicate defined by a specific robot geometry, joint limits, tool envelope, collision model, base pose, stabilizer state, payload and environmental constraints. A low localization error cannot establish reachability, and a reachable target under one robot configuration cannot establish reachability for another.

The primary localization estimand is the distribution of target-position error on held-out synthetic scene families under the declared sensor and coordinate-frame model. Reachability is reported only for a fully specified robot configuration and a separately validated feasibility checker. Because the present product-specific geometry and mechanical parameters are incomplete, product-level reachability remains UNKNOWN rather than being inferred from the generic simulator.

### 1.6 Coordinate-frame and measurement contract

Every position must declare its frame, units, axis directions, handedness, timestamp and transform provenance. The manuscript should distinguish orchard/world, robot base, sensor optical, target and tool frames. Transform composition must be explicit and testable; a numerically plausible point in the wrong frame is an invalid estimate. Ground-truth target coordinates are generated from deterministic scene geometry. Sensor observations are derived through the declared virtual-sensor model and must not be confused with ground truth.

The data record should include scene-family and scene identifiers, target identifier, world-frame truth, sensor-frame observation, estimated pose, transform chain, sensor noise parameters, occlusion state, range, timestamp, robot configuration identifier and validity flags. Invalid, missing or stale measurements must be retained as explicit failure cases rather than silently removed.

### 2.15 Localization pipeline and baseline fairness

All methods must receive the same sensor observations, coordinate conventions, target definitions and train/validation/test partitions. The baseline set should include a simple geometric or depth-only estimator, a robust estimator with declared outlier handling, and a clearly specified oracle upper bound only when it is labelled as such. Parameter tuning occurs on validation families. The test set is not used to choose thresholds, filter sizes, depth corrections or model variants. Report the full error distribution and failure rate, not only mean error.

### 2.16 Robot-specific reachability formulation

For a robot configuration q, target pose x, tool geometry G, environment obstacles O and operational constraints C, define reachability as a conjunction of: inverse-kinematic feasibility; joint-limit compliance; collision-free swept volume; tool approach and retreat feasibility; base/stabilizer support; payload and torque limits; and safety-zone compliance. If any required term is unknown, the overall product-level result is UNKNOWN. A generic two-link or abstract arm may be used for algorithmic unit tests, but its result must be labelled generic-fixture feasibility and cannot be transferred to the coconut harvester product.

### 2.17 Evaluation metrics and statistical interpretation

Localization reporting should include axis-wise bias and absolute error, Euclidean position error, median and upper quantiles, failure-to-estimate rate, outlier rate, and marginal as well as joint coverage for uncertainty intervals. Marginal 95% coverage on each axis does not imply 95% joint 3D coverage. Report precision/recall/F1 for any target-proposal stage with the exact matching tolerance. Reachability metrics, if later eligible, must include false-reachable and false-unreachable rates, collision-check assumptions and the proportion of UNKNOWN decisions. Family-level resampling is required when scenes share a generated orchard family.

### 3.1 Reading the current pilot

The depth-only pilot's low precision/F1 and high false-proposal count indicate that the current proposal stage is not sufficiently selective. Zero raw marginal 95% depth-axis coverage is a calibration failure under the evaluated configuration. A validation-only correction that improves marginal coverage does not demonstrate joint 3D calibration and must not be described as a general solution. These findings motivate improved sensor modelling and calibration analysis; they do not support claims about a real depth camera or a functioning harvest arm.

### 4.1 Error propagation and engineering implications

The next analysis should propagate target-position uncertainty through the transform chain and into a robot-specific workspace boundary. It should distinguish perception uncertainty from geometric-model uncertainty and mechanical uncertainty. A target near a workspace boundary should not be labelled reachable merely because its point estimate lies inside the boundary. Conservative margins must be justified by measured or bounded uncertainty sources. Where those bounds are unavailable, the system should abstain or return UNKNOWN.

### 5.1 Threats to validity

The virtual sensor may omit real depth failure modes, reflective surfaces, sunlight interference, motion blur, calibration drift and occlusion complexity. Generic geometry cannot represent product link dimensions, joint limits, boom flex, tool envelope, base stability, soil interaction or payload. Oracle target truth and simplified proposals may create optimistic estimates. Family-level sample sizes may be insufficient for narrow uncertainty claims. These limitations preclude physical reachability and field-performance conclusions.

### 6.1 Gate for product-level reachability claims

Before any product-level reachability result is reported, the project must freeze a traceable CAD-derived robot model; joint and actuator limits; tool and payload geometry; base and stabilizer constraints; mass, centre-of-gravity and soil-support assumptions; collision geometry; sensor calibration; and an independently tested feasibility checker. The complete model and its provenance must be versioned. Until then, product-specific reachability is UNKNOWN and journal submission remains NO-GO.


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

- Reproducibility evidence: [Coconut Research CI run 52487767811](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52487767811); [archived evidence artifact 18129828513](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52487767811/artifacts/18129828513); artifact SHA-256 `c4a25f6eb7a662ce8ae9bc6051acdd6584481faba34e74dbd96f1c025330d2f3`.
- The current-head run executed 24 standard-library tool tests and 110 three-volume regression tests (134/134 passed), plus integrated synthetic-data, rendering, benchmark, dynamic-retreat, compound-fault and artifact-generation steps.
- Numerical claims are limited to the declared synthetic pilot and logged denominators. CI success verifies tested software paths and recorded simulator runs; it does not establish external validity, biological truth, real-orchard performance or physical safety.
- Literature positioning is linked from the research README. The search is focused, not systematic/exhaustive, and not every reference has completed a final publisher/Crossref metadata audit.

**Submission remains NO-GO.** Remaining gates require new scientific evidence or author/journal decisions: volume-specific experiments, independent clean-checkout reproduction, complete provenance/licence/origin review, systematic literature screening, final reference audit, target-journal scope/ranking/fee/template checks, and author-confirmed declarations. Do not invent affiliations, funding, ethics approvals, ORCIDs or conflicts.
