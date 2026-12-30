# Family-Disjoint Synthetic Benchmarking of Coconut Appearance-State Recognition with Open-Set Abstention

**Manuscript ID:** PUI89-PSP-C01  
**Article type:** Original Research Article  
**Author details:** [AUTHOR NAMES, AFFILIATIONS, ORCIDs AND CORRESPONDING AUTHOR — AUTHOR CONFIRMATION REQUIRED]  
**Submission status:** Journal-neutral working manuscript; not yet approved for submission

**Permanent Research ID:** `PUI89-PSP-C01`  
**Research series:** PUI89 Synthetic-Only Coconut Research (PSP)  

**Title:** Family-Disjoint Synthetic Benchmarking of Coconut Appearance-State Recognition with Open-Set Abstention  
**Document status:** Manuscript Draft C — evidence-locked working manuscript based on the current integrated synthetic pilot and current-head CI artifact. Results remain exploratory; independent reproduction and journal-specific review remain open. **Not approved for submission.**

## Abstract

### Background
Synthetic imagery can provide deterministic labels for agricultural vision experiments, but performance on a simplified renderer may reflect palette shortcuts rather than robust visual recognition. The distinction is particularly important when appearance labels are not independently validated biological states.

### Objective
To quantify the behaviour of a family-disjoint, simulator-grounded benchmark for four operational coconut-fruit appearance codes, including unknown rejection and sensitivity to illumination and occlusion.

### Methods
We generated 1,500 low-fidelity 3D point-splat scenes from 300 scene families. Each scene contained one procedurally modelled fruit, simulator-derived instance masks and one of five appearance codes (four known operational codes plus unknown). A deterministic nuisance renderer varied illumination, texture and foreground occlusion. Scene families were assigned to training, validation and test partitions by a deterministic hash. RGB-histogram, RGB-moment and combined features were evaluated using a 7-nearest-neighbour classifier with training-only standardisation. An open-set distance threshold was selected using validation-known records. The simulator instance mask was used as an oracle region of interest (ROI); therefore, the experiment evaluated appearance classification, not object detection. Uncertainty was estimated by family-cluster bootstrap.

### Results
The test partition contained 225 scenes from 45 held-out families (180 known and 45 unknown records). RGB histograms achieved the highest abstention-penalised macro-F1 (0.606; post-hoc 10,000-resample family-cluster 95% interval 0.551–0.654), known coverage of 0.889 and accepted-known accuracy of 0.644. Unknown rejection was 0.556, corresponding to a false-acceptance rate of 0.444. Histogram macro-F1 decreased from 0.748 under low illumination to 0.497 under high illumination. RGB moments and combined features achieved macro-F1 values of 0.569 and 0.562, respectively.

### Conclusions
The benchmark exposes substantial open-set and illumination weaknesses in a deliberately bounded synthetic domain. It supports reproducible within-simulator evaluation only. The operational appearance codes are not validated botanical maturity classes, and the oracle ROI precludes an end-to-end detection claim. Stronger nuisance interventions, non-oracle localization and independent reproduction are required before confirmatory or field-generalisation claims can be made.

**Keywords:** coconut; agricultural computer vision; synthetic data; deterministic ground truth; open-set recognition; selective prediction; family-disjoint evaluation; reproducibility

## 1. Introduction

Computer vision in agriculture frequently depends on images captured under changing illumination, viewpoint, occlusion, plant architecture, and background conditions. Dataset construction is particularly demanding when pixel-level or instance-level labels are needed. Synthetic-data methods offer a way to generate labels directly from scene geometry and rendering state, but the synthetic-to-real gap and the validity of the simulated domain remain central limitations.

Agricultural synthetic-data research has demonstrated procedural generation and automatic label production for plant segmentation and phenotyping. Barth et al. developed a synthetic Capsicum dataset using measured plant properties and compared it with empirical greenhouse images. Ward and Moghadam used domain-randomized synthetic plant images for image-based phenotyping. Systematic reviews identify scene variation, including lighting and texture, as important factors in synthetic-data design. More recently, Moonen et al. (2026) reported a multi-task agricultural benchmark using procedural synthetic datasets for apple detection, potato–stone classification, and carrot-crack detection, with both synthetic-only and mixed real/synthetic training configurations. Their results showed a measurable synthetic-to-real performance gap for synthetic-only training, while limited real data combined with synthetic data improved performance. This sets a substantially higher benchmark than a palette-coded toy renderer. Because the present project is synthetic-only and does not use human annotations or real-image labels, its claims must remain within the simulator; novelty must come from the coconut-specific scene contract, deterministic truth, family-isolated evaluation, and rigorously controlled stress tests—not from implying sim-to-real transfer. These studies also establish a high bar: a synthetic dataset is not scientifically validated merely because labels are generated automatically.

Recent work further raises the bar. Hueller, Vecchio, and Antonelli (2026) report a procedural Blender/Unreal synthetic apple-detection pipeline and evaluate synthetic-only and mixed-data strategies, emphasizing photorealism and real-domain testing. This project deliberately cannot adopt their real-image/human-annotation validation route under its current synthetic-only policy. The defensible distinction must therefore be a rigorous simulator-domain benchmark with non-trivial coconut morphology, controlled nuisance factors, family-disjoint evaluation, and auditable label semantics; it must not imply cross-domain validity.

This study deliberately defines a narrower task: classification of *visible appearance codes* for coconut fruit in a declared synthetic domain. The four operational classes—young_green, mature_green, yellow, and brown_aging—are palette/appearance categories defined by this project. They are not verified botanical maturity stages. The project therefore avoids translating visual class names into claims about physiology, internal quality, harvest readiness, or yield.

### 1.1 Research question

Can a procedural synthetic orchard pipeline with deterministic simulator-native labels support a reproducible benchmark for four operational coconut appearance categories, while quantifying uncertainty, unknown cases, and sensitivity to controlled scene variation?

### 1.2 Objectives

1. Specify a deterministic data contract for synthetic coconut scene records.
2. Generate reproducible scene families with explicit appearance codes and provenance.
3. Render RGB and instance-mask outputs with file-level integrity records.
4. Compare transparent feature baselines and CPU-feasible classifiers.
5. Evaluate generalization across held-out scene families and stress conditions.
6. Report abstention, failure modes, compute cost, and limitations without extrapolating to biological or field performance.

### 1.3 Testable hypotheses

- H1: A fixed-seed generator produces byte-identical metadata records and deterministic rendering outputs under a pinned software environment.
- H2: Scene-family-separated evaluation produces a more defensible estimate of within-simulator generalization than record-level random splitting.
- H3: Controlled changes in illumination, viewpoint, scale, and occlusion affect classification performance and can be quantified through predeclared stress slices.
- H4: An abstention policy trades coverage for lower selective risk; the direction and magnitude must be measured rather than assumed.

### 1.4 Related work and novelty positioning

Synthetic agricultural dataset generation and automatic ground-truth production are established research directions. Barth et al. (2018) generated a large synthetic Capsicum dataset using measured plant properties and compared it with empirical greenhouse images. Ward and Moghadam (2020) used domain-randomized synthetic plant images for image-based phenotyping. Schieber et al. (2024) systematically reviewed synthetic-data generation and domain-randomization strategies, emphasizing that variation in lighting, texture and distracting scene content is important but does not, by itself, close the synthetic-to-real gap.

More recent agricultural benchmarks raise the validation bar. Moonen et al. (2026) reported multiple procedural datasets and a multi-task benchmark across synthetic and real agricultural domains, including comparisons between synthetic-only and mixed-data training. Hueller et al. (2026) developed procedural fruit-detection datasets with Blender/Unreal and evaluated real-domain transfer; Ushiroji and Fujinaga (2026) described automatic synthetic dataset generation for tomato-harvesting robot vision. These studies show that automatic labels and procedural generation are not novel contributions by themselves.

Coconut-specific literature also distinguishes appearance classification from harvesting perception. Mandava et al. (2024) studied coconut maturity-level identification using deep-learning algorithms, while Fu et al. (2025) reported multi-class coconut-cluster detection under occlusion. Those studies do not validate the operational palette codes used here, and their datasets or annotations are not imported into this synthetic-only experiment. The four labels in the present work remain renderer-defined visible-appearance codes, not biological maturity classes.

Accordingly, this paper does not claim novelty in synthetic data generation, automatic labeling, coconut maturity recognition or sim-to-real transfer. Its narrower contribution is a deterministic, family-disjoint synthetic benchmark protocol for project-defined coconut appearance codes, with explicit unknown handling and nuisance-stratified evaluation. The present pilot remains exploratory because it uses oracle instance-mask ROIs, weak unknown rejection and low-fidelity image formation.
### 2.1 Study design and evidence boundary

This was a computational, synthetic-only benchmark study. The unit of partitioning and uncertainty resampling was the scene family. The simulator state defined the reference appearance code; no human annotation, manual correction, pseudo-labeling, biological assay or real-orchard image was used. The five simulator codes comprised four operational appearance categories (young_green, mature_green, yellow and brown_aging) and an explicit unknown code. These labels describe the renderer's assigned appearance palette and must not be interpreted as physiological maturity, internal quality or harvest readiness.

The experiment tested three feature representations under one fixed generator seed and one family-disjoint split. It did not evaluate a detector: the simulator instance mask supplied an oracle fruit ROI when extracting pixels. All estimates therefore condition on successful target isolation.

### 2.2 Scene-family generation

The benchmark generated 300 scene families with five scenes per family, yielding 1,500 scenes. Each scene contained one procedurally modelled fruit and an orchard-context proxy. Scene identifiers and family identifiers were deterministic strings derived from the master seed and family index. A fixed pseudorandom generator controlled fruit dimensions, position, orientation, class hue and nuisance parameters.

The image raster was 80 × 60 pixels. The pinhole projection parameters were fx = fy = 72 pixels, cx = 39.5 pixels and cy = 29.5 pixels. The camera coordinate convention was x-right, y-down and z-forward, with distances in metres. The trunk reference depth was 5.0 m. Fruit centres were sampled over x ∈ [−0.22, 0.22] m, y ∈ [−0.16, 0.16] m and z ∈ [3.2, 4.2] m. The three fruit radii were sampled independently from [0.18, 0.29] m, [0.22, 0.34] m and [0.17, 0.27] m, respectively; orientation was sampled over bounded Euler-angle ranges.

Each fruit surface was represented by 420 approximately uniform Fibonacci-sphere samples, transformed by its assigned orientation and projected through the pinhole model. A z-buffer selected the visible sample at each pixel. Class appearance was encoded through a class-dependent hue centre with bounded random hue, saturation, value and per-sample variation. The scene included a procedural trunk and seven frond-like context structures. This is a low-fidelity point-splat renderer, not a physically based renderer or calibrated camera model.

### 2.3 Nuisance rendering

After geometric rendering, a deterministic post-render nuisance stage applied spatially varying illumination, multiplicative texture variation and a foreground occluding strip. Illumination level was sampled from [0.20, 1.00], requested occlusion fraction from [0, 0.24], and texture strength from [0.02, 0.20]. The nuisance stage used a scene-specific deterministic seed. The foreground strip modified RGB, depth and instance buffers, so it could remove visible fruit pixels rather than merely overlay colour. These nuisance parameters were controlled synthetic perturbations; they were not calibrated distributions of natural orchard lighting, foliage or camera noise.

### 2.4 Data partitioning and leakage control

Scene families were assigned by a deterministic SHA-256 bucket function: buckets 0–69 to training, 70–84 to validation and 85–99 to test. All scenes belonging to one family remained in the same partition. The resulting split contained 1,060 training, 215 validation and 225 test scenes, with 45 held-out test families. The test set contained 180 known and 45 unknown records. The split function was applied before feature fitting. A family-level split prevents within-family scene leakage but does not, by itself, prove independence from every possible generator shortcut.

### 2.5 Feature extraction and classification

For each scene, RGB values were extracted only from pixels whose simulator instance identifier equalled the target fruit identifier. This oracle mask was used only to define the ROI. Three feature modes were compared:

1. **RGB histogram:** eight normalised bins per channel, producing 24 features.
2. **RGB moments:** per-channel mean and standard deviation, producing six features.
3. **Combined:** concatenation of the 24 histogram and six moment features.

Each feature was standardised using the training-set mean and standard deviation only; the same fitted transform was applied to validation and test records. Classification used Euclidean 7-nearest-neighbour voting. Ties were resolved deterministically using the declared known-class order. The class-prior reference accuracy was calculated from the training class frequencies.

### 2.6 Open-set abstention

The four known classes were used for supervised nearest-neighbour voting. Unknown records were retained exclusively for open-set evaluation and were not treated as a fifth supervised class. For each validation-known record, the distance to its nearest training neighbour was computed. The 95th percentile of these validation distances defined the mode-specific rejection threshold. A test prediction was rejected (abstained) when its nearest-neighbour distance exceeded that threshold or when the oracle ROI contained no fruit pixels. The threshold was fixed before test scoring. No threshold was selected from test outcomes.

Known coverage was the fraction of known test records receiving a known-class prediction. Accepted-known accuracy was the proportion of correct predictions among accepted known records. Macro-F1 used the four known classes and counted abstentions on known records as false negatives. Unknown rejection was the proportion of unknown test records rejected; unknown false acceptance was its complement.

### 2.7 Evaluation and statistical analysis

The primary metric was four-class macro-F1 with abstention penalty. Secondary metrics were known coverage, accepted-known accuracy, unknown rejection and unknown false-acceptance rate. Nuisance-slice metrics were calculated for low, medium and high illumination and for low/high occlusion using the same held-out test set; these slices are descriptive and are not independent cohorts.

The initial analysis used 500 scene-family bootstrap replicates. A post-hoc reanalysis of retained predictions used 10,000 family-cluster bootstrap replicates and is labelled post-hoc throughout. Families, not individual scenes, were sampled with replacement. The post-hoc threshold sensitivity analysis is reported as an exploratory operating-point trade-off and does not replace the validation-selected threshold. No multiple-seed confirmatory experiment was performed.

### 2.8 Reproducibility and implementation

The implementation is dependency-light Python and uses deterministic pseudorandom seeds, explicit feature extraction and serialisable experiment outputs. The relevant source modules are the 3D scene renderer, nuisance renderer, benchmark runner and family-cluster bootstrap utility in `research/three-volume/tools/`. The historical research CI evidence is identified in the manuscript evidence register and repository audit. Exact runner hardware, operating-system image, runtime/package versions and complete per-run provenance are not yet verified in the manuscript package and must not be inferred from the developer's laptop. A clean-checkout independent reproduction remains pending.

## 3. Results

The integrated 3D pilot generated 300 scene families and 1,500 scenes. The deterministic family split yielded 1,060 training, 215 validation and 225 test scenes, with 45 independent held-out test families (180 known and 45 unknown records). The 7-nearest-neighbour classifier used train-only standardization; the open-set threshold was selected from validation-known nearest-neighbour distances. The simulator instance mask supplied an oracle ROI, so the experiment isolates appearance features rather than end-to-end detection. Five hundred family-cluster bootstrap replicates were used.

| Feature ablation | Known coverage | Accepted-known accuracy | Macro-F1 with abstention penalty | 95% family-cluster interval | Unknown rejection |
|---|---:|---:|---:|---:|---:|
| RGB histogram | 0.889 | 0.644 | 0.606 | 0.551–0.654 | 0.556 |
| RGB moments | 0.956 | 0.581 | 0.569 | 0.490–0.640 | 0.556 |
| Combined | 0.894 | 0.596 | 0.562 | 0.495–0.630 | 0.556 |

The class-prior reference accuracy was 0.25. For the best macro-F1 feature mode, 20 of 45 unknown records were falsely accepted as known (false-acceptance rate 0.444). Thus, the open-set rejection mechanism remains weak despite outperforming the class-prior reference on known appearance codes.

Nuisance-slice analysis exposed sensitivity. For RGB histograms, macro-F1 was 0.748 in low illumination, 0.572 in mid illumination, and 0.497 in high illumination. High-occlusion and low-occlusion slices achieved 0.597 and 0.616, respectively. These are descriptive slices of the same held-out set, not independent test cohorts. The renderer uses per-object overlapping hue centres, random illumination, multiplicative texture and a foreground-bar occluder; these controls are not calibrated natural orchard image formation.

![Figure 1. V1 macro-F1 and family-cluster intervals](../figures/v1_macro_f1_ci.svg)

*Figure 1. Macro-F1 with abstention penalty and 95% family-cluster intervals across 45 held-out scene families.*

### 3.x Post-hoc analysis of retained test predictions

A post-hoc reanalysis of the retained CI artifact used 10,000 scene-family bootstrap resamples; it did not generate new scenes or an independent test set. The histogram ablation retained macro-F1 0.606 (95% interval 0.551–0.654), known-class coverage 0.889, accepted-known accuracy 0.644, unknown rejection 0.556 and unknown false acceptance 0.444. Performance varied with illumination: macro-F1 was 0.748 (0.602–0.861) in the low-illumination slice and 0.497 (0.385–0.584) in the high-illumination slice. Tightening the validation-derived OOD threshold to 0.70 of its original value increased unknown rejection to 0.644 but reduced known coverage to 0.806 and macro-F1 to 0.579. This is an exploratory operating-point trade-off, not a newly selected confirmatory threshold. These results do not validate botanical maturity or field generalization.

## 4. Discussion

The principal result is not high classification performance but the measured weakness of open-set rejection and the dependence of performance on illumination. The best representation, RGB histograms, achieved an abstention-penalised macro-F1 of 0.606, yet rejected only 55.6% of unknown records. The corresponding 44.4% false-acceptance rate means that nearly half of the unsupported test appearances were assigned one of the known operational codes. Accepted-known accuracy of 0.644 also shows that a high coverage operating point does not guarantee reliable accepted predictions.

The illumination analysis identifies a material nuisance sensitivity: histogram macro-F1 declined from 0.748 in the low-illumination slice to 0.497 in the high-illumination slice. Because these slices reuse the same held-out families, the contrast is descriptive rather than an independent replicated experiment. Nevertheless, it demonstrates that the benchmark's appearance features are not invariant to the controlled illumination perturbation used here. The post-hoc threshold analysis further shows the expected coverage–rejection trade-off: a stricter threshold increased unknown rejection but reduced known coverage and macro-F1. This should be interpreted as an operating-point sensitivity, not evidence that a robust threshold has been found.

The family-disjoint split is a useful safeguard against leakage among related generated scenes. It does not solve the more fundamental construct and domain limitations. Class labels are assigned through a class-dependent hue centre, while the evaluated features are colour histograms and moments. A classifier can therefore exploit the designed palette mapping without learning coconut morphology or a biological state. The renderer's low-fidelity point-splat geometry, simple context and synthetic nuisance model cannot represent the full variation of real fruit surfaces, foliage, shadows, specularities, camera response or orchard backgrounds.

The oracle instance mask is another important boundary. It removes the detection and localization problem from the experiment and gives the feature extractor access to target pixels without having to find the target. The reported metrics therefore cannot be compared directly with end-to-end fruit detection or robotic harvesting systems. A future benchmark should compare oracle-ROI and predicted-ROI conditions, include non-oracle detection proposals, and test class/palette interventions that deliberately break the relationship between label and hue. These are future experiments, not completed results.

Prior agricultural synthetic-data work has already demonstrated procedural scene generation, automatic labels and domain randomization. The contribution of this study is consequently narrow: a deterministic, family-disjoint benchmark contract with explicit unknown handling and nuisance-stratified evaluation for project-defined coconut appearance codes. It is not a claim to introduce synthetic agricultural data generation or coconut maturity classification. Without an independent biological reference—which is outside the present synthetic-only scope—the four appearance codes must remain operational renderer labels.

A further confirmatory study should predeclare the generator version, class-to-palette intervention, held-out nuisance ranges, unknown composition, primary metric and family-level sample-size rationale. It should report raw predictions, confusion matrices, risk–coverage curves, per-class support and uncertainty intervals. Independent reproduction from a clean checkout and a complete dependency/provenance record are also required. Until these conditions are met, the present paper is best regarded as an exploratory synthetic benchmark and failure-analysis study.

## 5. Limitations

Several limitations constrain interpretation. First, the renderer is a low-fidelity point-splat approximation with one fruit per scene, a simplified trunk/frond context and a synthetic class-dependent hue palette. It does not model realistic coconut morphology, physical materials, natural foliage occlusion, calibrated camera response or photorealistic image formation. Second, labels are simulator-defined operational appearance codes rather than independently measured botanical maturity classes. Third, the classifier receives an oracle instance-mask ROI, so the study does not evaluate detection, segmentation or end-to-end perception. Fourth, only one master seed and one fixed family split were used; the held-out set contains 45 families, and nuisance slices are not independent cohorts. Fifth, unknown rejection remains weak and illumination sensitivity is substantial. Sixth, no real-world, biological, field or sim-to-real validation was performed.

The historical CI evidence demonstrates execution of the configured synthetic benchmark, but the current manuscript package does not yet include a complete per-run environment inventory, final software/licence/origin manifest, clean-checkout independent reproduction or verified figure-to-raw-output checksum chain. These are reproducibility and submission-readiness gaps, not grounds for inventing missing results.

## 6. Conclusion

This study evaluated a deterministic, family-disjoint synthetic benchmark for four operational coconut appearance codes with an explicit unknown state. Across 225 held-out scenes from 45 families, RGB histograms achieved the highest abstention-penalised macro-F1 (0.606), but unknown false acceptance remained 0.444 and performance declined under high illumination. These findings expose limitations in open-set rejection and nuisance robustness rather than establish a reliable coconut maturity classifier. Because the experiment used simulator labels and an oracle instance-mask ROI, its conclusions are restricted to the declared synthetic domain. Future work should test palette-independent cues, richer morphology and image formation, non-oracle target proposals, stronger unknown evaluation and independent reproduction. No claim about botanical maturity, harvest readiness, fruit quality, yield or orchard deployment is supported.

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


### Topic-specific evidence interpretation — C01

The target variable is a simulator-defined visible appearance code, not botanical maturity. The four class names are operational palette categories. The reported 1,500-scene pilot and 45 held-out families support only exploratory within-renderer classification analysis. The oracle instance-mask ROI removes the detection/localization problem from this experiment. The observed unknown false-acceptance rate (0.444) and illumination sensitivity are central negative findings and must remain prominent in the abstract, results, and discussion. No claim about harvest maturity, fruit quality, yield, or orchard deployment is supported.


## Expanded scientific specification — C01

### 1.5 Operational construct and estimand

The construct measured in this study is a simulator-assigned visible-appearance code. It is not a latent biological state. The estimand is the expected classification performance of a specified model and decision rule on previously unseen scene families drawn from the declared generator distribution. It is conditional on the generator version, renderer, camera abstraction, class palette, nuisance-factor ranges, split policy and evaluation protocol. A change to any of these elements defines a changed benchmark and must be versioned rather than silently pooled with the current pilot.

The four known labels are mutually exclusive operational categories. The unknown label represents records outside the supported known-label set; it is not a fifth appearance class with a guaranteed visual signature. The data contract must reject contradictory records, missing object identifiers, non-finite coordinates and class codes that do not map to the declared label-rule version. A record is eligible for the known-class denominator only when its simulator state explicitly assigns one of the four known codes. Unknown detection is evaluated separately against the unknown subset.

### 1.6 Causal and measurement boundary

The simulator controls the assigned class and nuisance variables. The rendered pixels are downstream observations generated by the renderer. A classifier can exploit any stable pixel-level shortcut, including palette, object size, mask geometry or renderer artifacts. Consequently, performance alone cannot establish that the model has learned a biologically meaningful visual concept. The study should report controlled ablations that remove or perturb colour information, vary texture independently of class, and test whether performance collapses when the class-to-palette mapping is changed. Such tests diagnose shortcut dependence; they do not create biological validity.

### 2.15 Formal data and split specification

Let each scene record be represented as r=(f,s,o,y,u,v), where f is the scene-family identifier, s the scene identifier, o the object identifier, y the simulator-native class code, u the nuisance-variable vector and v the generator/label-rule version. The split function must map all records with the same f to exactly one partition. The family mapping is frozen before fitting. Duplicate detection is performed at record and rendered-file levels; near-duplicate thresholds, if used, are selected without examining test labels or model errors. Any excluded record remains in an exclusion ledger with a reason code and source hash.

### 2.16 Model fitting and decision protocol

All preprocessing parameters are fitted on training data only. Hyperparameters and any abstention threshold are selected using validation data only. The test partition is opened once for the predeclared comparison. The paper must identify the exact feature vector, distance metric, neighbour count, scaling rule, tie-breaking rule, missing-value handling and threshold selection rule for each baseline. The reported 7-nearest-neighbour result is an exploratory pilot result; it is not a universal best model and must not be presented as such. If multiple candidate models are compared, the primary model and primary metric must be declared before confirmatory evaluation.

### 2.17 Required robustness and diagnostic experiments

The next experiment set should include: (i) colour-only, texture-only and combined features; (ii) class-palette permutation to expose direct colour shortcuts; (iii) held-out illumination and camera-range bands; (iv) controlled occlusion and scale shifts; (v) renderer-seed and scene-family replication; (vi) unknown cases drawn from deliberately unsupported appearance combinations; and (vii) a mask-oracle versus predicted-ROI comparison if an end-to-end detector is later implemented. These are proposed gates, not completed experiments. Each should specify a primary outcome and sample-size rationale before test execution.

### 3.1 Interpretation of the pilot and denominator discipline

The pilot's 225 test scenes contain 180 known and 45 unknown records. Known-class coverage, accepted-known accuracy and unknown rejection have different denominators and must always be reported with their numerators. Macro-F1 with abstention penalty is a project-defined aggregate and must be accompanied by its exact calculation. The family-cluster bootstrap resamples scene families, not individual images; the number of resamples and random seed must be stated consistently. Post-hoc threshold changes are sensitivity analyses and cannot replace the originally reported operating point.

### 4.1 What the results do and do not establish

The results establish only that, under the current low-resolution synthetic renderer and oracle instance-mask crop, simple colour features separate some simulator-defined palette classes. The weak unknown rejection and illumination sensitivity are central findings, not secondary caveats. A meaningful next contribution would be to demonstrate that the benchmark remains informative after palette shortcuts are reduced and scene morphology, occlusion and illumination become more challenging. No claim about coconut maturity, harvest timing, quality grading or orchard deployment follows from the current data.

### 5.1 Threats to validity

Construct validity is limited because appearance codes are not independently measured botanical states. Internal validity depends on correct split isolation, preprocessing fit boundaries and artifact lineage. Statistical conclusion validity is limited by the small number of independent test families and correlated scenes. External validity is intentionally untested because the project excludes real-image labels and field validation. Reproducibility is incomplete until exact run environments, dependency versions, raw predictions, figure scripts and checksums are linked to the manuscript.

### 6.1 Decision gate for a confirmatory version

A confirmatory version requires a frozen generator and split manifest; a documented class/palette intervention; stronger unknown evaluation; independent clean-checkout reproduction; complete per-run environment and provenance records; figure files regenerated from raw predictions; and a predeclared analysis plan. Until those gates are met, retain the status exploratory working manuscript and journal submission NO-GO.


## Declarations

- **Funding:** To be confirmed by the author; do not infer external funding.
- **Conflicts of interest:** Author confirmation required.
- **Ethics:** No human or animal subjects are planned in this computational protocol; final declaration must match actual work.
- **Data/code availability:** Repository branch and release artefacts to be frozen and checked before submission.
- **Author contributions:** To be completed by the actual contributors; no roles are to be invented.
- **AI assistance disclosure:** Complete according to the selected journal's current policy and actual use.

## Related-work update — 2026-12-29

Prior work has already applied deep learning to coconut maturity-level identification (Mandava et al., 2024), while recent coconut-harvesting studies address multi-class cluster detection under occlusion (Fu et al., 2025) and broader canopy target recognition (Fu et al., 2026). This study therefore does not claim the first coconut maturity classifier, first coconut detector, or first automated coconut picking-point method. Its four labels remain simulator-defined visible-appearance codes, not biological maturity states. Any defensible contribution is restricted to deterministic coconut-specific synthetic rendering and a family-disjoint synthetic-domain benchmark with explicit OOD/selective prediction and calibration analysis. The oracle instance mask used in the current pilot is an upper-bound classification input, not a deployed detector; no real-world transfer or field performance is claimed.

## References

1. Barth, R., IJsselmuiden, J., Hemming, J., & van Henten, E. J. (2018). Data synthesis methods for semantic segmentation in agriculture: A Capsicum annuum dataset. *Computers and Electronics in Agriculture, 144*, 284–296. https://doi.org/10.1016/j.compag.2017.12.001
2. Ward, D., & Moghadam, P. (2020). Scalable learning for bridging the species gap in image-based plant phenotyping. *Computer Vision and Image Understanding*. https://doi.org/10.1016/j.cviu.2020.103009
3. Schieber, H., Demir, K. C., Kleinbeck, C., Yang, S. H., & Roth, D. (2024). Indoor Synthetic Data Generation: A Systematic Review. *Computer Vision and Image Understanding, 240*, 103907. https://doi.org/10.1016/j.cviu.2023.103907
4. Moonen, S., Jansen, W., Liao, W., Rahmani, M. H., Ahar, A., Bey-Temsamani, A., Steckel, J., & Michiels, N. (2026). Synthetic Data for Data-Efficient Agricultural Computer Vision: Three Datasets and a Multi-Task Benchmark Across Real and Simulated Domains. *AgriEngineering, 8*(10), 414. https://doi.org/10.3390/agriengineering8100414

5. Hueller, J., Vecchio, M., & Antonelli, F. (2026). Designing effective synthetic datasets for fruit detection in agriculture. *Smart Agricultural Technology, 15*, 102605. https://doi.org/10.1016/j.atech.2026.102605

6. Mandava, R. K., Mittal, H., & Hemalatha, N. (2024). Identifying the maturity level of coconuts using deep learning algorithms. *Materials Today: Proceedings, 103*, 410–414. https://doi.org/10.1016/j.matpr.2023.09.071
7. Fu, Y., Zheng, H., Wang, Z., Huang, J., & Fu, W. (2025). Detection of multi-class coconut clusters for robotic picking under occlusion conditions. *International Journal of Agricultural and Biological Engineering, 18*(1), 267–278. https://doi.org/10.25165/j.ijabe.20251801.9031

**Reference verification note:** bibliographic metadata was checked against publisher/index pages during drafting; recheck full author list, page/article number, access rights, and citation style before submission.


8. Ushiroji, T., & Fujinaga, T. (2026). Automatic generation of synthetic data and object detection datasets in virtual environments based on tomato-harvesting robot vision. *Smart Agricultural Technology, 14*, article 101947. https://doi.org/10.1016/j.atech.2026.101947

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
