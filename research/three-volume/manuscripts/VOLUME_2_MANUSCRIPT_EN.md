# Family-Disjoint Stress Evaluation of Depth-Only Coconut-Bunch Localization and Pinhole Uncertainty in Synthetic Orchard Scenes

**Manuscript ID:** PUI89-PSP-C02  
**Article type:** Original Research Article  
**Author details:** [AUTHOR NAMES, AFFILIATIONS, ORCIDs AND CORRESPONDING AUTHOR — AUTHOR CONFIRMATION REQUIRED]  
**Submission status:** Journal-neutral working manuscript; not yet approved for submission

**Permanent Research ID:** `PUI89-PSP-C02`  
**Research series:** PUI89 Synthetic-Only Coconut Research (PSP)  

**Title:** Family-Disjoint Stress Evaluation of Depth-Only Coconut-Bunch Localization and Pinhole Uncertainty in Synthetic Orchard Scenes  
**Document status:** Manuscript Draft C — evidence-locked working manuscript based on the current depth-only stress pilot and current-head CI artifact. Precision, uncertainty calibration and product-specific reachability remain inadequate/unknown. **Not approved for submission.**

## Abstract

### Background
Robotic harvesting requires target localization and robot-specific reachability assessment, but these are distinct problems. A depth-based proposal may identify a plausible target location while still producing large errors, poorly calibrated uncertainty or an infeasible manipulation target.

### Objective
To evaluate a depth-only multi-target localization component under controlled synthetic depth noise and dropout, quantify first-order pinhole uncertainty miscalibration, and define an evidence-gated boundary for product-specific reachability.

### Methods
We generated 180 synthetic orchard scene families, each containing one to three procedurally modelled fruits, and evaluated two depth conditions: nominal noise (5 mm standard deviation, 5% dropout) and stress noise (20 mm, 25% dropout). A depth connected-component localizer generated proposals without using simulator masks during inference. Proposals were matched one-to-one to simulator target centres within a 0.35 m tolerance only for scoring. A first-order pinhole covariance model propagated pixel, depth and intrinsic uncertainty. Axis-wise bias and scale corrections were fitted on validation-family matches only. Precision, recall, F1, matched-centre error and marginal 95% axis coverage were evaluated on held-out families using family-cluster bootstrap intervals.

### Results
There were 29 held-out test families per condition. Nominal performance was precision 0.280, recall 0.900 and F1 0.427, with mean matched-centre error 0.148 m and p95 error 0.194 m. Under stress, precision was 0.160, recall 0.883 and F1 0.270, with mean error 0.159 m and p95 error 0.236 m. The raw marginal 95% depth-axis coverage was zero in both conditions. Validation-only bias/scale correction improved marginal axis coverage, but did not establish joint 3D calibration. Product-specific reachability was not computed because the robot geometry and load-bearing model were incomplete.

### Conclusions
The depth-only component produced many false proposals and poorly calibrated raw depth uncertainty under the tested synthetic conditions. The results support a bounded stress/failure analysis, not a high-accuracy localization claim. Product reachability remains unknown until a dimensioned robot model and independently validated feasibility checker are available.

**Keywords:** coconut harvesting; 3D localization; depth sensing; synthetic orchard; pinhole camera; uncertainty calibration; family-disjoint evaluation; robotic reachability

## 1. Introduction

Agricultural harvesting robots operate in cluttered environments where fruit targets may be partially occluded by leaves, branches, and neighbouring fruit. A robust system must estimate target location in a consistent coordinate frame and determine whether a specific manipulator and mobile base can reach that target without collision. These tasks should not be collapsed into a single detection score.

Prior work has explored geometry-aware fruit grasp estimation and collision-aware workspace reasoning in orchards. Liu et al. (2024) combined RGB-D point-cloud obstacle geometry, a Denavit–Hartenberg manipulator model, Levenberg–Marquardt inverse kinematics, and Bi-RRT planning in an artificial orchard. Han et al. (2025) integrated reachability and inverse-reachability maps with camera/hand–eye calibration, ROS 2, and a simulated orchard. Zhang et al. (2024) reported a complete apple-harvesting robot with field evaluation. These results mean that a generic claim to introduce RGB-D localization, DH kinematics, collision checking, or reachability maps would not be novel. The present study therefore investigates a narrower, testable contribution: a deterministic scene-graph ground-truth contract, explicit coordinate-transform and invalid-depth semantics, held-out scene-family evaluation, and a separately auditable false-safe analysis linking localization to robot-specific feasibility. A small camera or arm smoke fixture alone does not establish that contribution.

Directly relevant coconut work has also appeared. Fu et al. (2026) report multi-target coconut-canopy segmentation covering clusters, stalks, and leaves, together with a geometric picking-point localization method. Their study uses manually annotated canopy imagery and reports target-segmentation and picking-point results. Those data and annotations are not imported into this project because its current policy excludes human annotations and requires synthetic-only ground truth. The result nevertheless means that a generic claim to introduce coconut target recognition or picking-point localization is no longer defensible. A potential distinction must be demonstrated in deterministic 3D scene truth, explicit camera/coordinate semantics, non-oracle depth localization, and robot-specific reachability with independent false-safe accounting.

### 1.1 Research question

How does a depth-only connected-component proposal method behave under controlled synthetic depth noise and dropout, and how well does a first-order pinhole covariance model represent its held-out position errors? A separate engineering question is what evidence is required before localization can be converted into a product-specific reachability decision.
### 1.2 Objectives

1. Generate family-disjoint synthetic multi-target scenes with deterministic camera-frame target centres.
2. Evaluate depth-component proposals under nominal and stressed noise/dropout conditions.
3. Quantify proposal precision, recall, F1 and matched-target centre error.
4. Audit raw marginal uncertainty coverage and a validation-only axis-wise correction.
5. Define the missing mechanical evidence that prevents product-specific reachability from being evaluated.
### 1.3 Research questions

- RQ1: Does increased depth noise and dropout reduce proposal precision and F1 in the tested synthetic benchmark?
- RQ2: Does the uncorrected first-order pinhole covariance achieve nominal marginal 95% coverage on all three axes?
- RQ3: Can the available product geometry support a defensible reachability decision? The answer is evaluated as an evidence gate; no product reachability computation is claimed.
### 1.4 Related work and novelty positioning

Geometry-aware fruit localization and robot-workspace reasoning are established. Wang et al. (2022) combined RGB-D fruit segmentation and grasp-pose estimation with workspace modelling in apple orchards. Liu et al. (2024) used RGB-D point-cloud obstacle geometry, a Denavit–Hartenberg manipulator model, inverse kinematics and Bi-RRT planning. Han et al. (2025) used reachability and inverse-reachability maps, camera calibration and a ROS 2 harvesting architecture. Zhang et al. (2024) reported an apple-harvesting robot from system design through field evaluation.

Direct coconut work has also advanced. Fu et al. (2026) reported multi-target coconut-canopy segmentation and geometric picking-point localization, while Fu et al. (2025) studied multi-class coconut-cluster detection under occlusion. These studies make generic claims to introduce coconut target recognition, RGB-D localization, inverse kinematics or reachability maps untenable. Their human-annotated imagery is not imported into the present synthetic-only project.

Recent fruit-localization studies report substantially stronger results using calibrated RGB-D, instance segmentation, clustering and multi-view fusion. For example, the reported metrics in those studies are not directly comparable with the present depth-only component benchmark because sensors, datasets, matching tolerances and experimental settings differ. They nevertheless provide context for the present baseline's low precision and large matched-centre errors.

The contribution here is deliberately narrower: a family-disjoint synthetic stress evaluation of a depth-only connected-component baseline, explicit false-proposal accounting, and a validation-only audit of first-order pinhole uncertainty. It is not a new high-accuracy localization method or a robot-specific reachability algorithm. Product reachability remains UNKNOWN.
### 2.1 Study design and evidence boundary

This was a simulation-only stress evaluation of depth-based target proposals and first-order position uncertainty. It did not use a physical RGB-D camera, physical robot or orchard measurements. Simulator geometry supplied target-centre ground truth for scoring only. The localization pipeline generated candidates from the noisy depth image and did not use the simulator instance mask to create those candidates. Product-specific reachability was deliberately disabled because the required robot geometry and mechanical constraints were not available as a frozen, dimensioned model.

### 2.2 Scene-family generation and camera model

The benchmark generated 180 scene families. Each family contained one, two or three fruit targets, with the target count determined by the family index. Fruit centres were sampled in camera coordinates with x positions arranged around a nominal lateral sequence, bounded lateral/vertical perturbations and depth between approximately 3.3 and 4.5 m. Fruit radii were independently sampled from 0.15–0.23 m, 0.19–0.28 m and 0.14–0.22 m along the three model axes. Appearance codes cycled across the four known operational labels; appearance classification was not an endpoint in this paper.

The raster was 96 × 72 pixels with pinhole intrinsics fx = fy = 85 pixels, cx = 47.5 pixels and cy = 35.5 pixels. The trunk reference depth was 5.2 m. The deterministic 3D point-splat renderer produced RGB, depth and instance buffers. A nuisance pass used fixed illumination level 0.75, texture strength 0.05 and a per-family foreground-occlusion fraction sampled from 0 to 0.12. The camera convention was x-right, y-down and z-forward in metres.

### 2.3 Depth sensor perturbation

Two experimental conditions were evaluated independently on the same family-generation protocol:

- **Nominal:** additive Gaussian depth noise with standard deviation 0.005 m and independent per-pixel dropout probability 0.05.
- **Stress:** additive Gaussian depth noise with standard deviation 0.020 m and independent per-pixel dropout probability 0.25.

For valid depth pixels, noise was added and values were lower-bounded at 0.05 m. Invalid/background pixels remained zero. These parameters define synthetic perturbations; they are not measurements of a commercial depth camera or a calibrated sensor noise model.

### 2.4 Depth-only proposal generation

The localizer segmented the depth image into connected components using an absolute depth-jump threshold of max(0.025 m, 4σ), a relative depth-jump threshold of 0.02, a minimum component size of six pixels, a maximum component size of 1,200 pixels and an accepted depth range of 2.5–5.5 m. Candidate components were subsequently restricted to 8–900 pixels. Candidate positions were estimated from component image bounds and median depth using the declared pinhole intrinsics. Trunk and frond structures were not semantically classified, so they could contribute false proposals.

No simulator mask or target identity was used during proposal generation. After inference, candidates were sorted by pixel count and greedily matched one-to-one to the nearest remaining simulator target centre if the Euclidean centre distance was no greater than 0.35 m. This matching rule was used only to calculate true positives, false positives, false negatives and localization errors. It is not an operational target-association algorithm.

### 2.5 First-order uncertainty propagation

The covariance utility propagated declared variances in image coordinates, depth and camera intrinsics through the Jacobian of the pinhole projection. The input variances used for matched proposals were 0.25 pixel² for u and v, σ² for depth, and 0.04 for each of fx, fy, cx and cy. The method assumed independent input errors and local linearity. It did not model correlated calibration errors, lens distortion, segmentation uncertainty, target-shape uncertainty or non-Gaussian tails.

For each matched validation target, the residual between the estimated camera-frame position and simulator centre was retained per axis. A validation-only correction was fitted separately for x, y and z: the bias was the median residual, and the scale factor was the larger of 1 and the 95th percentile of absolute bias-corrected standardized residual divided by 1.96. These corrections were then applied unchanged to the held-out test matches. Corrected marginal axis coverage is not joint 3D coverage and does not establish a calibrated multivariate confidence region.

### 2.6 Localization metrics and statistical analysis

A candidate was a true positive only when matched within 0.35 m of a unique simulator target. Precision, recall and F1 were calculated from aggregate TP/FP/FN counts. Mean and 95th-percentile Euclidean centre error were calculated over matched targets only; they therefore do not include localization errors for missed targets or false proposals. Raw and validation-corrected marginal 95% coverage were reported separately for each coordinate axis. The held-out test set contained 29 scene families per condition. Confidence intervals were obtained by resampling test scene families with replacement (500 replicates in the original analysis; the retained-prediction post-hoc audit used 10,000 replicates). Targets within a family were kept together during resampling.

### 2.7 Robot-specific reachability gate

Reachability was not evaluated. A preliminary base-envelope reference contained stowed length 2.4–2.8 m, width 1.35–1.60 m, height 1.65–1.95 m, deployed stabilizer width 2.8–3.6 m and ground clearance 0.35–0.50 m. This envelope was explicitly marked preliminary, not frozen and not for manufacture. Boom sections, joints, tool and actuators, load-bearing stabilizer geometry, mass, centre of gravity, payload and soil-bearing model were missing. Therefore, the solver was disabled and product reachability remained UNKNOWN. No result from a generic arm fixture was substituted for the product robot.

### 2.8 Reproducibility and implementation

The experiment used dependency-light Python modules for deterministic 3D scene generation, nuisance rendering, depth connected-component localization and pinhole covariance propagation. Each condition used a fixed master seed and a deterministic family split (70% training, 15% validation and 15% test by hash); only validation-family matches were used for uncertainty correction. The historical research CI evidence and exact benchmark source are recorded in the repository audit. Per-run runner inventory, exact package versions, full environment provenance and clean-checkout independent reproduction remain pending.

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

The principal finding is the mismatch between high recall and low precision. Under nominal noise, the component localizer recovered 90.0% of target instances but precision was only 28.0%, producing 139 false proposals. Under stress noise and dropout, precision fell to 16.0%, F1 to 0.270 and false proposals increased to 279, while recall remained 88.3%. This behaviour indicates that the proposal mechanism is permissive: it frequently returns candidate components that cannot be associated with a target under the evaluation tolerance. For robotic harvesting, false proposals increase downstream association and planning burden and should not be hidden by recall alone.

Matched-centre error was 0.148 m nominally and 0.159 m under stress, with p95 errors of 0.194 m and 0.236 m. These errors are large relative to the precision needed for manipulation and are computed only on matched proposals. They do not describe the error distribution of missed targets or false proposals. The results should therefore be interpreted as a stress audit of a simple depth-only component baseline, not as evidence of accurate 3D coconut localization.

The raw first-order uncertainty model failed particularly strongly on the depth axis: raw marginal 95% coverage was zero in both conditions. The validation-only correction improved marginal coverage by fitting axis-wise bias and scale factors on validation matches, but the required depth-axis bias was approximately −0.132 to −0.133 m and scale factors were large. Such corrections reveal systematic model mismatch rather than validating the original covariance assumptions. Furthermore, marginal coverage on each axis does not imply joint 3D coverage. The method assumes independent input errors and local linearity and does not represent correlated calibration uncertainty, segmentation uncertainty or non-Gaussian tails.

The study deliberately separates localization from reachability. A target coordinate is not a manipulation-feasibility result. The available base-envelope study is preliminary and omits the boom, joints, tool, actuators, stabilizer load path, mass, centre of gravity, payload and soil support. Since the robot-specific feasibility checker was disabled, no product reachability labels or false-safe reachability rates exist. This is a positive evidence-control decision: UNKNOWN is preferable to an unsupported reachable/unreachable claim.

Prior work has already demonstrated RGB-D fruit localization, collision-aware orchard manipulation and reachability/inverse-reachability mapping. The contribution here is narrower and less ambitious: a family-disjoint synthetic stress evaluation of a depth-only connected-component baseline, explicit reporting of false proposals, and a validation-only audit of first-order pinhole uncertainty. It is not a new high-accuracy localization method, a new reachability algorithm or a field-tested harvesting system.

Future work should first reduce false proposals through a non-oracle semantic/instance proposal method and a clearly defined target-association protocol. It should then evaluate depth calibration across range, occlusion and sensor perturbation, using independent validation families and joint uncertainty metrics. Product reachability should remain disabled until a traceable robot model and complete mechanical constraints are available. These steps require new experiments and cannot be inferred from the present results.

## 5. Limitations

The scene generator and virtual depth process are simplified synthetic approximations. Noise is additive Gaussian perturbation with independent pixel dropout and does not represent the full failure modes of a physical depth sensor, including multipath, reflective surfaces, sunlight interference, motion, temporal correlation or calibration drift. The component localizer uses depth discontinuities and size filters; trunk/frond clutter is not semantically rejected. The 0.35 m matching tolerance is an evaluation convention and not a manipulation tolerance. Matched-centre error excludes unmatched targets and false proposals. The uncertainty model uses a first-order Jacobian and independent input variances, while its validation correction is axis-wise and not joint 3D calibration. Only 29 held-out families per condition were evaluated. No physical sensor, orchard, robot or harvesting trial was used. Product-specific reachability was not computed because the required mechanical model was incomplete. The experiment therefore supports only a synthetic stress/failure analysis.

## 6. Conclusion

A depth-only connected-component localizer was evaluated on 180 synthetic scene families under nominal and stressed depth-noise/dropout conditions. It achieved high recall but low precision: F1 was 0.427 nominally and 0.270 under stress, with 139 and 279 false proposals, respectively. Raw marginal 95% depth-axis uncertainty coverage was zero in both conditions. Validation-only axis-wise correction improved marginal coverage but required large bias and scale adjustments and did not establish joint 3D calibration. Product-specific reachability was not computed and remains UNKNOWN because the robot model is incomplete. The results identify failure modes in a simple synthetic localization baseline; they do not demonstrate accurate field localization, harvesting capability or physical reachability.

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
