# Family-Disjoint Stress Evaluation of Depth-Only Coconut-Bunch Localization and Pinhole Uncertainty in Synthetic Orchard Scenes

**Manuscript ID:** PUI89-PSP-C02  
**Article type:** Original Research Article  
**Authors:** Nuanmanee Phromnil; Olarik Surinta  
**Affiliations, ORCIDs and corresponding author:** [AUTHOR CONFIRMATION REQUIRED]  
**Submission status:** Journal-neutral working manuscript; not yet approved for submission

**Permanent Research ID:** `PUI89-PSP-C02`  
**Research series:** PUI89 Synthetic-Only Coconut Research (PSP)  

**Title:** Family-Disjoint Stress Evaluation of Depth-Only Coconut-Bunch Localization and Pinhole Uncertainty in Synthetic Orchard Scenes  
**Document status:** Manuscript Draft E — software-only working manuscript. Protocol v1.4 uses training-only bias fitting, validation-family split-conformal calibration, and counts any missed target as uncovered. The five-seed confirmatory run is pending; depth-only proposal precision remains low. Existing Section 3 values are archived v1.3 development results and are not the v1.4 confirmatory result. **Not approved for submission.**

## Abstract

### Background
Software perception must estimate target location in a declared coordinate frame, quantify uncertainty and expose false proposals/abstentions under depth noise and missing data. This paper evaluates software outputs only; downstream mechanical reachability is outside scope.

### Objective
To evaluate depth-only coconut-bunch localization, a non-oracle RGB-D proposal comparator, validation-only position-bias correction and joint 3D uncertainty calibration in synthetic orchard scenes.

### Methods
We generated 180 synthetic scene families for each of three fresh seeds (20270113–20270115), with one to three fruit targets. Nominal (5 mm, 5% dropout), intermediate (10 mm, 15%) and stress (20 mm, 25%) depth conditions were evaluated. Depth-only connected components used no simulator masks at inference. A separate RGB-D detector used RGB and depth only, with its score threshold selected on validation families. Validation-only median position-bias correction and two joint-covariance methods—analytic covariance inflation and empirical residual covariance with 15% diagonal shrinkage—were evaluated on locked test families.

### Results
Across 72 held-out families per condition, depth-only precision/recall/F1 were 0.375/0.804/0.511 (nominal), 0.306/0.816/0.446 (intermediate) and 0.238/0.747/0.361 (stress). Mean matched-centre error fell from 0.155–0.163 m raw to 0.058–0.080 m after validation-only bias correction, but p95 error remained 0.226–0.250 m. Raw analytic joint 3D coverage was zero in all conditions. Empirical residual covariance achieved mean held-out joint coverage 0.916, 0.948 and 0.846, respectively. The separate RGB-D comparator achieved F1 0.797, 0.800 and 0.692.

### Conclusions
The depth-only baseline remains proposal-limited; RGB-D improves selectivity, and empirical residual covariance improves uncertainty coverage, but stress coverage remains below 95%. These are synthetic software results, not field accuracy or physical sensor calibration.

## 1. Introduction

Agricultural harvesting robots operate in cluttered environments where fruit targets may be partially occluded by leaves, branches, and neighbouring fruit. A software perception pipeline must estimate target location in a consistent coordinate frame, expose uncertainty and abstain when the available depth evidence is insufficient. Downstream mechanical reachability is a separate engineering task and is not evaluated in this paper.

Prior work has explored geometry-aware fruit grasp estimation and collision-aware workspace reasoning in orchards. Liu et al. (2024) combined RGB-D point-cloud obstacle geometry, a Denavit–Hartenberg manipulator model, Levenberg–Marquardt inverse kinematics, and Bi-RRT planning in an artificial orchard. Han et al. (2025) integrated reachability and inverse-reachability maps with camera/hand–eye calibration, ROS 2, and a simulated orchard. Zhang et al. (2024) reported a complete apple-harvesting robot with field evaluation. These results mean that a generic claim to introduce RGB-D localization, DH kinematics, collision checking, or reachability maps would not be novel. The present study therefore investigates a software contribution: a deterministic scene-graph ground-truth contract, explicit coordinate-transform and invalid-depth semantics, held-out scene-family evaluation, non-oracle depth proposal scoring, and validation-only uncertainty calibration. No mechanical reachability or physical integration claim is made.

Directly relevant coconut work has also appeared. Fu et al. (2026) report multi-target coconut-canopy segmentation covering clusters, stalks, and leaves, together with a geometric picking-point localization method. Their study uses manually annotated canopy imagery and reports target-segmentation and picking-point results. Those data and annotations are not imported into this project because its current policy excludes human annotations and requires synthetic-only ground truth. The result nevertheless means that a generic claim to introduce coconut target recognition or picking-point localization is no longer defensible. A defensible distinction must be demonstrated through deterministic 3D scene truth, explicit camera/coordinate semantics, non-oracle depth localization, validation-only uncertainty calibration and independent-family error accounting.

### 1.1 Research question

How does a depth-only connected-component proposal method behave under controlled synthetic depth noise and dropout, and how well does a first-order pinhole covariance model represent its held-out position errors? The software questions are how proposal errors vary with controlled depth noise/dropout and whether validation-only calibration improves held-out 3D uncertainty coverage.
### 1.2 Objectives

1. Generate family-disjoint synthetic multi-target scenes with deterministic camera-frame target centres.
2. Evaluate depth-component proposals under nominal and stressed noise/dropout conditions.
3. Quantify proposal precision, recall, F1 and matched-target centre error.
4. Audit raw marginal uncertainty coverage and a validation-only axis-wise correction.
5. Define the software output boundary and the conditions under which the estimator must abstain.
### 1.3 Research questions

- RQ1: Does increased depth noise and dropout reduce proposal precision and F1 in the tested synthetic benchmark?
- RQ2: Does the uncorrected first-order pinhole covariance achieve nominal marginal 95% coverage on all three axes?
- RQ3: Does validation-only bias correction and joint covariance calibration improve held-out 3D uncertainty coverage without hiding large residual errors?
### 1.4 Related work and novelty positioning

Geometry-aware fruit localization and robot-workspace reasoning are established. Wang et al. (2022) combined RGB-D fruit segmentation and grasp-pose estimation with workspace modelling in apple orchards. Liu et al. (2024) used RGB-D point-cloud obstacle geometry, a Denavit–Hartenberg manipulator model, inverse kinematics and Bi-RRT planning. Han et al. (2025) used reachability and inverse-reachability maps, camera calibration and a ROS 2 harvesting architecture. Zhang et al. (2024) reported an apple-harvesting robot from system design through field evaluation.

Direct coconut work has also advanced. Fu et al. (2026) reported multi-target coconut-canopy segmentation and geometric picking-point localization, while Fu et al. (2025) studied multi-class coconut-cluster detection under occlusion. These studies make generic claims to introduce coconut target recognition, RGB-D localization, inverse kinematics or reachability maps untenable. Their human-annotated imagery is not imported into the present synthetic-only project.

Recent fruit-localization studies report substantially stronger results using calibrated RGB-D, instance segmentation, clustering and multi-view fusion. For example, the reported metrics in those studies are not directly comparable with the present depth-only component benchmark because sensors, datasets, matching tolerances and experimental settings differ. They nevertheless provide context for the present baseline's low precision and large matched-centre errors.

The broader harvesting literature also includes the climbing coconut-picking robot studied by Zheng et al. (2024), and a perception-to-actionability review by Gao et al. (2026). For context on high-performing non-coconut localization pipelines, Bhattacharya et al. (2025) reported apple localization using detection, segmentation and clustering; Hossain et al. (2026) studied depth-aware back-projection; and Hu et al. (2026) evaluated calibrated multi-view RGB-D localization under occlusion. These results are not direct comparators because their sensors, tasks, data and validation protocols differ, but they reinforce that a simple depth-component baseline should be presented as a failure/stress benchmark rather than a state-of-the-art method.

The contribution is deliberately bounded: a family-disjoint synthetic stress evaluation of a depth-only connected-component baseline, explicit false-proposal accounting, and a validation-only audit of first-order pinhole uncertainty. It is not presented as a high-accuracy localization method or a field-ready system.
## 2. Materials and Methods

### 2.1 Study design and evidence boundary

This was a simulation-only stress evaluation of depth-based target proposals and first-order position uncertainty. It did not use a physical RGB-D camera, physical robot or orchard measurements. Simulator geometry supplied target-centre ground truth for scoring only. The localization pipeline generated candidates from the noisy depth image and did not use the simulator instance mask to create those candidates. Robot-specific reachability is outside this software-localization study and is not an evaluated endpoint.


This study is scoped as software research and development for depth/RGB-D processing, 3D target localization, coordinate transformation, uncertainty estimation, proposal association and statistical calibration. It does not claim robot-specific reachability, mechanical design, factory engineering, physical integration or field validation. Simulated camera/noise parameters are explicit software-model assumptions, not measurements from a physical sensor. These out-of-scope engineering activities are not prerequisites for the software localization claims.

### 2.2 Scene-family generation and camera model

The benchmark generated 180 scene families. Each family contained one, two or three fruit targets, with the target count determined by the family index. Fruit centres were sampled in camera coordinates with x positions arranged around a nominal lateral sequence, bounded lateral/vertical perturbations and depth between approximately 3.3 and 4.5 m. Fruit radii were independently sampled from 0.15–0.23 m, 0.19–0.28 m and 0.14–0.22 m along the three model axes. Appearance codes cycled across the four known operational labels; appearance classification was not an endpoint in this paper.

The raster was 96 × 72 pixels with pinhole intrinsics fx = fy = 85 pixels, cx = 47.5 pixels and cy = 35.5 pixels. The trunk reference depth was 5.2 m. The deterministic 3D point-splat renderer produced RGB, depth and instance buffers. A nuisance pass used fixed illumination level 0.75, texture strength 0.05 and a per-family foreground-occlusion fraction sampled from 0 to 0.12. The camera convention was x-right, y-down and z-forward in metres.

### 2.3 Depth sensor perturbation

Three experimental conditions were evaluated for each fresh seed 20270113, 20270114 and 20270115, with 180 scene families per seed:

- **Nominal:** additive Gaussian depth noise σ = 0.005 m and independent pixel dropout 0.05.
- **Intermediate:** σ = 0.010 m and dropout 0.15.
- **Stress:** σ = 0.020 m and dropout 0.25.

This produces 72 held-out scene families per condition pooled across the three seeds. Earlier seed campaigns are retained as development evidence and are not pooled into this confirmatory evaluation. Noise/dropout values are synthetic assumptions, not measurements from a commercial depth camera.

### 2.4 Depth-only and RGB-D proposal generation

The depth-only localizer segmented the depth image into connected components using an absolute depth-jump threshold of max(0.025 m, 4σ), a relative depth-jump threshold of 0.02, a minimum component size of six pixels, a maximum component size of 1,200 pixels and an accepted depth range of 2.5–5.5 m. Candidate components were subsequently restricted to 8–900 pixels. Candidate positions were estimated from component image bounds and median depth using the declared pinhole intrinsics. Trunk and frond structures were not semantically classified and could contribute false proposals.

No simulator mask or target identity was used during depth-only proposal generation. After inference, candidates were evaluated against simulator target centres only for scoring. The evaluator uses exact bitmask dynamic-programming assignment to maximize one-to-one matches within the 0.35 m Euclidean tolerance and then minimize total matched distance.

A separate non-oracle RGB-D detector comparator used RGB and depth only. Its score threshold was selected using validation families and evaluated once on locked test families. No simulator instance mask or labels were supplied at inference. Neither matching procedure is an operational temporal tracking algorithm.

### 2.5 First-order uncertainty and validation calibration

The analytic covariance utility propagated declared variances in image coordinates, depth and camera intrinsics through the Jacobian of the pinhole projection. Input variances were 0.25 pixel² for u and v, σ² for depth, and 0.04 for each of fx, fy, cx and cy. The method assumes independent input errors and local linearity; it does not model correlated calibration errors, lens distortion, segmentation uncertainty, target-shape uncertainty or non-Gaussian tails.

The confirmatory uncertainty procedure follows protocol v1.4. Componentwise median 3D residual bias is estimated using matched training-family targets only. For each matched target in validation families, the squared Mahalanobis residual is computed using the declared per-candidate first-order pinhole covariance after subtracting the training-estimated bias. The calibration score for each family is the maximum target score in that family. A finite-sample split-conformal order statistic is used at nominal 90% and 95% coverage: rank = ceil((n_cal+1)(1-alpha)). If the rank exceeds the calibration-family count, or if the selected score is infinite because a calibration family has no matched target, finite_threshold_available is false and no coverage estimate is reported. Test families are used once. Test families with no matched targets count as uncovered; target-level coverage uses all simulator ground-truth targets as its denominator, so missed targets count as uncovered. Train, validation and test family IDs are checked for disjointness.

The earlier validation-fitted analytic covariance inflation and empirical residual covariance diagnostics are retained only as exploratory v1.3 comparisons. They are not the primary confirmatory calibration under v1.4. No test residual is used to fit bias or conformal threshold. This is a software-model uncertainty analysis, not a physical sensor calibration.

### 2.6 Localization metrics and statistical analysis

A depth-only candidate was a true positive only when matched within 0.35 m of a unique simulator target. Precision, recall and F1 use aggregate TP/FP/FN counts. Mean and p95 Euclidean centre error are reported for matched targets only and exclude missed targets and false proposals. The RGB-D comparator reports its own precision/recall/F1 at a validation-selected threshold. Raw analytic joint coverage, bias-corrected analytic joint coverage and empirical residual-covariance joint coverage are reported separately. Each condition pools 72 held-out families across three fresh seeds. Family-cluster bootstrap intervals use 10,000 resamples of the (seed, scene-family) cluster; pooled estimates describe only the declared synthetic generator.

### 2.7 Software output boundary and abstention semantics

The estimator outputs camera-frame target-location candidates and uncertainty summaries under the declared synthetic pinhole/depth model. These outputs are software estimates only. They do not authorize robot motion, establish grasp feasibility or imply collision-free reachability. A downstream application must treat low-confidence, ambiguous or out-of-distribution outputs as abstentions and must not infer mechanical feasibility from a target coordinate. No product geometry, arm model or actuator interface is required or evaluated in this study.

### 2.8 Reproducibility and implementation

The experiment used dependency-light Python modules for deterministic 3D scene generation, nuisance rendering, depth connected-component localization and pinhole covariance propagation. Each seed used a deterministic family split (70% training, 15% validation and 15% test by hash); only validation-family matches were used for uncertainty correction. The multi-seed pooled analysis resampled the held-out family clusters across seeds. The historical research CI evidence and exact benchmark source are recorded in the repository audit. Per-run runner inventory, exact package versions, full environment provenance and clean-checkout independent reproduction remain pending.

**Archived execution evidence:** [Coconut Research CI run 52487767811](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52487767811), source commit `3ef88522eac78d930a4249b40dbca12c0812e819`; evidence artifact [18129828513](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52487767811/artifacts/18129828513), SHA-256 `c4a25f6eb7a662ce8ae9bc6051acdd6584481faba34e74dbd96f1c025330d2f3`. This is a historical successful synthetic research run, not a rerun of the current documentation branch and not independent reproduction.

**Current GitHub verification (2026-12-30):** [Coconut Research CI run 52816427360](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52816427360) completed with SUCCESS on commit `1965980cc681722a88abc0e4480170b8df749a19`. The run passed 24 tool-level unit tests and 110 three-volume regression tests (134 total), shared synthetic-data and render-manifest audits, and all three integrated synthetic benchmark campaigns. Evidence artifact [coconut-research-ci-evidence, artifact 18266864739](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52816427360/artifacts/18266864739), SHA-256 `8a7d38f6993cde18a5375971b6bbdfdf0ffbc83b68b42eb214845574d8b62d61`. Runtime: Ubuntu 26.04.1 / `ubuntu-26.04` image / CPython 3.11.18. This is repository CI evidence, not independent reproduction or physical validation.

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
| Figures | Quantitative Figures 2–3 have verified raw-output lineage and checksums; Figure 8 is a separate illustrative synthetic SVG. | Figure 8 has a recorded generator, seed and checksum; it is not a raw benchmark frame or sensor capture |
| Result tables | Metrics reproduced in Section 3 | Reconcile every value and denominator with raw run outputs and analysis scripts |
| Workflow / architecture diagrams | Conceptual diagrams, if added | Label as design diagrams, not empirical results |
| Synthetic illustration | Figure 8, `v2_synthetic_depth_and_pointcloud.svg` | Editable SVG; generator `generate_synthetic_science_figures.py` v1.0.0; seed 20261232; schematic depth/point cloud, not physical sensor data |

Figures 2 and 3 are SVG files present in the repository at `../figures/v2_localization_precision_recall.svg` and `../figures/v2_uncertainty_coverage.svg`. Their presence and SVG title metadata were checked. Quantitative Figures 2–3 have verified raw-output lineage and checksums in the figure lineage register; Figure 8 is a separate illustrative synthetic SVG, not a raw benchmark frame or sensor capture.

### 2.14 Supplementary materials and reproducibility package

The intended supplement should contain: (S1) dataset schema and data dictionary; (S2) generator and label-rule specification; (S3) frozen split manifest and hashes; (S4) software/dependency and licence/provenance manifest; (S5) hardware/runner environment report per run; (S6) exact commands/configurations/seeds; (S7) raw predictions or event logs; (S8) metric/statistical analysis scripts; (S9) figure-generation scripts and checksums; and (S10) CI logs and artifact index. Items not actually present in a release must be marked NOT RUN or NOT VERIFIED, not described as included.

## 3. Results

The confirmatory depth-only campaign used 180 scene families per seed and three fresh seeds (20270113–20270115). Each condition contains 72 held-out families pooled across seeds. RGB-D comparator results are evaluated on the same locked test families.

**Table 1. Pooled held-out depth-only localization, RGB-D comparator and uncertainty results.**

| Condition | Held-out families | Depth-only P/R/F1 | RGB-D P/R/F1 | Raw mean centre error | Bias-corrected mean error | Bias-corrected p95 error | Raw analytic joint coverage | Empirical joint coverage (mean) | Empirical covariance inflation (mean) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Nominal (5 mm / 5%) | 72 | 0.375 / 0.804 / 0.511 | 0.891 / 0.722 / 0.797 | 0.155 m | 0.058 m | 0.226 m | 0.000 | 0.916 | 1.74 |
| Intermediate (10 mm / 15%) | 72 | 0.306 / 0.816 / 0.446 | 0.845 / 0.759 / 0.800 | 0.157 m | 0.067 m | 0.250 m | 0.000 | 0.948 | 2.27 |
| Stress (20 mm / 25%) | 72 | 0.238 / 0.747 / 0.361 | 0.701 / 0.684 / 0.692 | 0.163 m | 0.080 m | 0.249 m | 0.000 | 0.846 | 1.74 |

Depth-only false proposals pooled to 212 nominal, 292 intermediate and 377 stress. Raw analytic joint coverage was zero in all conditions. Empirical residual covariance improved mean held-out joint coverage to 0.916 nominal, 0.948 intermediate and 0.846 stress; the stress result remains below the nominal 95% target. Bias correction reduced mean matched-centre error but p95 error remained high. The RGB-D comparator improved precision/F1, although stress recall was 0.684.

![Figure 2. V2 localization precision, recall and F1 across depth conditions](../figures/v2_localization_precision_recall.svg)

![Figure 3. V2 marginal uncertainty coverage before and after validation-only correction](../figures/v2_uncertainty_coverage.svg)

*Figure 2 and Figure 3 retain their registered figure lineage. Figure 3 displays marginal z-axis coverage only; it must not be interpreted as joint 3D coverage.*

![Figure 8. Synthetic depth raster and pinhole point-cloud visualization](../figures/v2_synthetic_depth_and_pointcloud.svg)

*Figure 8 is an illustrative synthetic scene/depth visualization, not a raw campaign frame or physical sensor measurement.*

### 3.1 Multi-seed aggregation and uncertainty

The pooled analysis resampled 72 held-out scene families per condition across seeds 20270113–20270115. Depth-only F1 was 0.511 nominal, 0.446 intermediate and 0.361 stress. RGB-D comparator F1 was 0.797, 0.800 and 0.692. Bias correction reduced mean matched-centre error, but p95 remained 0.226–0.250 m. Empirical residual covariance coverage averaged 0.916, 0.948 and 0.846; stress coverage remains below 95%. All bias/covariance parameters were fit on validation families only; test families were not used for tuning.

### 3.2 Software-only interpretation boundary

The campaign evaluates depth/RGB-D localization and uncertainty estimation only. It does not evaluate robot-specific reachability, mechanical feasibility, physical integration or field deployment. Those are outside the research scope and no conclusion about them is drawn from localization coordinates.

## 4. Discussion

The depth-only baseline retained high recall but low precision: pooled F1 was 0.511 nominal, 0.446 intermediate and 0.361 stress. The RGB-D comparator raised F1 to 0.797, 0.800 and 0.692, respectively, but its stress recall remained 0.684. This suggests that adding RGB information and validation-selected detector scoring improves proposal selectivity under this synthetic generator, but does not establish field generalization.

Raw analytic joint 3D coverage remained zero. Validation-only bias correction reduced mean matched-centre error, and empirical residual covariance produced mean joint coverage of 0.916 nominal, 0.948 intermediate and 0.846 stress. The stress condition therefore remains under-covered. Empirical covariance inflation was approximately 1.0–2.5 across seed/condition runs; it is a validation-derived software calibration, not a physical sensor calibration.

Matched-centre error is calculated only for matched proposals and excludes missed targets and false proposals. It is therefore not a complete end-to-end localization error measure and is not evidence of manipulation-grade accuracy. The 0.35 m matching tolerance is an evaluation convention, not a robot task tolerance.

The study reports localization as a software perception output, not as a manipulation-feasibility result. A target coordinate alone cannot establish that a physical robot can reach or harvest the target; that downstream question is outside the present study and is not used as a criterion for the software contribution.

The contribution is a multi-seed synthetic stress evaluation of a depth-only connected-component baseline, an RGB-D non-oracle comparator, explicit false-proposal accounting, validation-only position-bias correction and empirical joint-covariance calibration. It is not a high-accuracy field localization method. Future software work should improve depth proposal selectivity, test stronger RGB-D baselines, reduce p95 error, evaluate realistic depth failure models and validate joint coverage across broader independent synthetic families.

## 5. Limitations

The scene generator and virtual depth process are simplified synthetic approximations. Additive Gaussian perturbation and independent pixel dropout do not represent multipath, reflective surfaces, sunlight interference, motion, temporal correlation or calibration drift in a physical sensor. The depth-only localizer uses depth discontinuities and size filters; trunk/frond clutter is not semantically rejected. The 0.35 m matching tolerance is not a manipulation tolerance, and matched-centre error excludes unmatched targets and false proposals.

Each condition pools 72 held-out families across three fresh seeds. Family-cluster intervals quantify variation within the synthetic generator only. The analytic first-order covariance under-covered badly; validation bias correction and empirical residual covariance improved mean error/coverage but stress joint coverage remained below 95%. No physical sensor, orchard, robot or harvesting trial was used. Robot-specific reachability is outside scope.

The RGB-D comparator is a software detector evaluated on synthetic RGB/depth observations. It is not a trained or calibrated model for real orchard images, and its test metrics must not be transferred to field performance.

## 6. Conclusion

The depth-only connected-component localizer achieved pooled F1 values of 0.511 nominally, 0.446 at intermediate noise/dropout and 0.361 under stress. The RGB-D comparator achieved F1 0.797, 0.800 and 0.692. Validation-only bias correction reduced mean matched-centre error, while empirical residual covariance improved joint coverage to 0.916, 0.948 and 0.846; stress coverage remained below 95%, and raw analytic joint coverage was zero. These results identify software proposal and uncertainty failure modes within a synthetic benchmark; they do not demonstrate field localization or harvesting capability.

## Declarations

Funding, conflicts, ethics, author contributions, AI-use disclosure, and data/code availability must be completed from actual project records and journal policies. Do not invent affiliations, ORCID identifiers, funding, or validation partners.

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


## Appendix A: Software-method specification — C02

### Software estimand and output contract

The estimand is the held-out error distribution of depth-only target proposals and camera-frame 3D position estimates under the declared synthetic scene and depth-noise model. A proposal is a software hypothesis, not a confirmed fruit identity or a manipulation command. The benchmark reports matched-target error alongside false proposals, missed targets, abstentions and uncertainty coverage. The target-centre convention is the simulator-defined centre; the visible-surface/centre offset is part of measured estimator error and is not silently corrected using test ground truth.

### Coordinate and measurement contract

Every position must declare its coordinate frame, unit, axis directions, handedness, timestamp and transform provenance. This study uses the camera optical frame (x-right, y-down, z-forward; metres) and the simulator world frame only for deterministic generation and scoring. Transform composition must be testable. Simulator truth is used only for evaluation; inference receives the declared depth observations and camera intrinsics.

Records must retain scene-family/scene IDs, target IDs, simulator truth, depth observation, estimated position, transform parameters, depth-noise/dropout parameters, occlusion, range, split, matching result and validity/abstention flags. Missing, stale or invalid values remain explicit failure cases and must not be silently dropped.

### Localization pipeline and baseline fairness

All methods must receive the same sensor observations, coordinate conventions, target definitions and family-disjoint train/validation/test partitions. Baselines should include a simple depth-component estimator and at least one stronger geometric or robust depth estimator; any oracle upper bound must be labelled separately. Hyperparameters are selected using validation families only. Test families must not select thresholds, filter sizes, depth corrections or model variants. Report error distributions and failure rates, not only means.

### Software output and abstention semantics

The estimator returns camera-frame target candidates and uncertainty summaries under the declared synthetic pinhole/depth model. These outputs do not authorize robot motion, establish grasp feasibility or imply collision-free reachability. A downstream system must abstain on ambiguous, invalid, low-confidence or out-of-distribution observations. No product geometry, arm model, actuator interface or mechanical feasibility checker is required or evaluated in this software study.

### Metrics and statistical interpretation

Report axis-wise bias and absolute error, Euclidean position error, median and upper quantiles, failure-to-estimate, false-proposal and missed-target rates, and both marginal and joint uncertainty coverage. Marginal 95% coverage on each axis does not imply 95% joint 3D coverage. For proposal stages, report precision/recall/F1 with the exact matching tolerance. Resample at scene-family level where scenes share a generator family. Calibration must be fit on validation families only and evaluated once on locked test families.

### Family-level split-conformal joint uncertainty

The updated uncertainty audit adds a family-level split-conformal diagnostic alongside the analytic pinhole covariance and validation-residual covariance analyses. The three partitions have strictly separate roles: matched residuals from training families estimate the 3D bias; validation families provide calibration scores; and locked test families are used only for final coverage evaluation. For each calibration family, the score is the maximum squared Mahalanobis residual across its matched targets, so correlated targets from one rendered scene do not inflate the calibration sample count. The finite-sample order statistic is indexed at \(k=\lceil(n_{cal}+1)(1-\alpha)\rceil\). If \(k>n_{cal}\), the requested distribution-free threshold is unavailable and the method must report no finite threshold rather than substitute an empirical test quantile. At 95% nominal coverage, at least 19 calibration families are required even before accounting for unmatched families. Any family with one or more ground-truth targets lacking a valid matched estimate is retained and assigned an infinite score, making calibration fail closed; a test family with any unmatched target counts as uncovered, and all ground-truth targets remain in the target-weighted denominator. Both family-weighted and target-weighted test coverage are reported, with the latter not replacing the family-level guarantee. This is a synthetic-distribution diagnostic, not physical sensor calibration or a guarantee under distribution shift.

### Interpretation of current pilot evidence

Low precision/F1 and many false proposals indicate that the current proposal stage does not select targets reliably. Zero raw marginal z-axis coverage indicates calibration failure under the evaluated configuration. Validation-based correction may improve coverage but does not by itself validate the original covariance assumptions; excessive covariance inflation can make intervals uninformative. These are software benchmark findings, not evidence about any physical depth camera or harvesting robot.

### Threats to validity

The virtual sensor may omit reflective-surface failures, sunlight interference, motion blur, temporal correlation, calibration drift and real occlusion. The renderer uses simplified point-splat geometry; the depth-component proposal can merge fruit with trunk/frond clutter. Oracle simulator truth and simple proposals may distort task difficulty. Family counts may be insufficient for narrow uncertainty claims. These limitations restrict claims to the declared synthetic distribution.

### Software-method release criteria

Before claiming a software localization contribution, freeze the target/coordinate contract, source and dependency versions, deterministic family splits, non-oracle inference path, fair baselines, validation-only calibration, locked test results, confidence intervals, failure/abstention accounting and source-to-artifact hashes. Remaining failures must be reported as negative results or limitations; they must not be converted into a pass by changing the test set or acceptance threshold after observing test outcomes.
