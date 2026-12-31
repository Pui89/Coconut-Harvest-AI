# Coconut Appearance Classification from Synthetic Images

**Manuscript ID:** PUI89-PSP-C01  
**Article type:** Original Research Article  
**Authors:** Nuanmanee Phromnil; Olarik Surinta  
**Affiliations, ORCIDs and corresponding author:** [AUTHOR CONFIRMATION REQUIRED]  
**Submission status:** Journal-neutral working manuscript; not yet approved for submission

**Permanent Research ID:** `PUI89-PSP-C01`  
**Research series:** PUI89 Synthetic-Only Coconut Research (PSP)  

**Title:** Coconut Appearance Classification from Synthetic Images  
**Document status:** Manuscript Draft C — evidence-locked working manuscript based on the current integrated synthetic pilot and current-head CI artifact. Results remain exploratory; independent reproduction and journal-specific review remain open. **Not approved for submission.**

## Abstract

### Background
Synthetic imagery can provide deterministic labels for agricultural vision experiments, but performance on a simplified renderer may reflect palette shortcuts rather than robust visual recognition. This distinction is important when appearance labels are operational simulator codes rather than independently validated biological states.

### Objective
To quantify family-disjoint recognition and open-set behaviour under a paired intervention that removes the renderer's class-correlated hue prior.

### Methods
We generated 1,500 low-fidelity 3D point-splat scenes from 300 scene families for the primary seed. RGB-histogram, RGB-moment and combined features were evaluated with a 7-nearest-neighbour classifier and family-disjoint splits. The open-set threshold was selected using both known and unknown validation records by balanced accuracy. A paired label-independent palette counterfactual was run with the same seed, scene families and split. Two additional paired seeds used 180 families each. The simulator instance mask remained an oracle ROI; the experiment did not evaluate end-to-end detection.

### Results
In the primary seed, histogram macro-F1 was 0.507 with the class-correlated palette and 0.140 after hue was made independent of class. Two additional paired seeds yielded 0.619 versus 0.209 and 0.663 versus 0.247. Across all three seeds, paired family-cluster bootstrap intervals for the histogram macro-F1 difference were positive (0.270–0.466, 0.285–0.523 and 0.303–0.526). RGB moments achieved the highest primary-seed class-correlated macro-F1 (0.575), but all feature modes degraded strongly under the palette counterfactual.

### Conclusions
The benchmark exposes substantial dependence on class-correlated hue and weak open-set behaviour. It does not establish robust appearance recognition, botanical maturity classification or field generalization. Renderer redesign and independent biological/field validation remain necessary.

**Keywords:** coconut; agricultural computer vision; synthetic data; deterministic ground truth; palette shortcut; open-set recognition; family-disjoint evaluation; reproducibility

## 1. Introduction

Computer vision in agriculture frequently depends on images captured under changing illumination, viewpoint, occlusion, plant architecture, and background conditions. Dataset construction is particularly demanding when pixel-level or instance-level labels are needed. Synthetic-data methods offer a way to generate labels directly from scene geometry and rendering state, but the synthetic-to-real gap and the validity of the simulated domain remain central limitations.

Agricultural synthetic-data research has demonstrated procedural generation and automatic label production for plant segmentation and phenotyping. Barth et al. developed a synthetic Capsicum dataset using measured plant properties and compared it with empirical greenhouse images. Ward and Moghadam used domain-randomized synthetic plant images for image-based phenotyping. Systematic reviews identify scene variation, including lighting and texture, as important factors in synthetic-data design. More recently, Moonen et al. (2026) reported a multi-task agricultural benchmark using procedural synthetic datasets for apple detection, potato–stone classification, and carrot-crack detection, with both synthetic-only and mixed real/synthetic training configurations. Their results showed a measurable synthetic-to-real performance gap for synthetic-only training, while limited real data combined with synthetic data improved performance. This sets a substantially higher benchmark than a palette-coded toy renderer. Because the present project is synthetic-only and does not use human annotations or real-image labels, its claims must remain within the simulator; novelty must come from the coconut-specific scene contract, deterministic truth, family-isolated evaluation, and rigorously controlled stress tests—not from implying sim-to-real transfer. These studies also establish a high bar: a synthetic dataset is not scientifically validated merely because labels are generated automatically.

Recent work further raises the bar. Hueller, Vecchio, and Antonelli (2026) report a procedural Blender/Unreal synthetic apple-detection pipeline and evaluate synthetic-only and mixed-data strategies, emphasizing photorealism and real-domain testing. This project deliberately cannot adopt their real-image/human-annotation validation route under its current synthetic-only policy. The defensible distinction must therefore be a rigorous simulator-domain benchmark with non-trivial coconut morphology, controlled nuisance factors, family-disjoint evaluation, and auditable label semantics; it must not imply cross-domain validity.

This study deliberately defines a narrower task: classification of *visible appearance codes* for coconut fruit in a declared synthetic domain. The four operational classes—young_green, mature_green, yellow, and brown_aging—are palette/appearance categories defined by this project. They are not verified botanical maturity stages. The project therefore avoids translating visual class names into claims about physiology, internal quality, harvest readiness, or yield.

### 1.1 Research question

Can a procedural synthetic orchard pipeline with deterministic simulator-native labels support a reproducible benchmark for four operational coconut appearance categories, while quantifying uncertainty, unknown cases, and sensitivity to controlled scene variation?

### 1.2 Objectives

1. Evaluate three transparent RGB feature representations on a family-disjoint synthetic benchmark.
2. Quantify known-class coverage, accepted-known accuracy, abstention-penalised macro-F1 and unknown rejection.
3. Measure descriptive performance differences across the generated illumination and occlusion slices.
4. State the limits imposed by the point-splat renderer, simulator-assigned appearance codes and oracle instance-mask ROI.

### 1.3 Research questions

- RQ1: Which of the three tested RGB feature representations gives the strongest within-simulator performance under the declared family-disjoint split?
- RQ2: How often does the validation-selected open-set threshold reject unknown test records, and what known-class coverage is retained?
- RQ3: How does classification performance vary across the generated illumination and occlusion slices?
- RQ4: What limits the interpretation of these metrics as evidence about real coconut appearance?

### 1.4 Related work and novelty positioning

Synthetic agricultural dataset generation and automatic ground-truth production are established research directions. Barth et al. (2018) generated a large synthetic Capsicum dataset using measured plant properties and compared it with empirical greenhouse images. Ward and Moghadam (2020) used domain-randomized synthetic plant images for image-based phenotyping. Schieber et al. (2024) systematically reviewed synthetic-data generation and domain-randomization strategies, emphasizing that variation in lighting, texture and distracting scene content is important but does not, by itself, close the synthetic-to-real gap.

More recent agricultural benchmarks raise the validation bar. Moonen et al. (2026) reported multiple procedural datasets and a multi-task benchmark across synthetic and real agricultural domains, including comparisons between synthetic-only and mixed-data training. Hueller et al. (2026) developed procedural fruit-detection datasets with Blender/Unreal and evaluated real-domain transfer; Ushiroji and Fujinaga (2026) described automatic synthetic dataset generation for tomato-harvesting robot vision. These studies show that automatic labels and procedural generation are not novel contributions by themselves.

Coconut-specific literature also distinguishes appearance classification from harvesting perception. Mandava et al. (2024) studied coconut maturity-level identification using deep-learning algorithms, while Fu et al. (2025) reported multi-class coconut-cluster detection under occlusion. Those studies do not validate the operational palette codes used here, and their datasets or annotations are not imported into this synthetic-only experiment. The four labels in the present work remain renderer-defined visible-appearance codes, not biological maturity classes.

Accordingly, this paper does not claim novelty in synthetic data generation, automatic labeling, coconut maturity recognition or sim-to-real transfer. Its narrower contribution is a deterministic, family-disjoint synthetic benchmark protocol for project-defined coconut appearance codes, with explicit unknown handling and nuisance-stratified evaluation. The present pilot remains exploratory because it uses oracle instance-mask ROIs, weak unknown rejection and low-fidelity image formation.
## 2. Materials and Methods

### 2.1 Study design and evidence boundary

This was a computational, synthetic-only benchmark study. The unit of partitioning and uncertainty resampling was the scene family. The simulator state defined the reference appearance code; no human annotation, manual correction, pseudo-labeling, biological assay or real-orchard image was used. The five simulator codes comprised four operational appearance categories (young_green, mature_green, yellow and brown_aging) and an explicit unknown code. These labels describe the renderer's assigned appearance palette and must not be interpreted as physiological maturity, internal quality or harvest readiness.

The primary experiment tested three feature representations under seed 20261231 and a family-disjoint split; two additional paired seeds (20261232 and 20261233) were used for the palette-independence intervention. The primary seed generated 300 families and the two additional seeds generated 180 families each. It did not evaluate a detector: the simulator instance mask supplied an oracle fruit ROI when extracting pixels. All estimates therefore condition on successful target isolation. A separate class-agnostic RGB-D proposal baseline is implemented and scored independently of the oracle-ROI classifier. Its scoring now uses exact maximum-cardinality one-to-one IoU assignment, with maximum total IoU as the tie-break, rather than greedy highest-IoU matching. The detector inference path consumes RGB and depth only; simulator boxes are accessed after inference for scoring. This scoring correction is a code-level change only: no detector metrics are newly claimed until the benchmark is rerun and its raw outputs reviewed. A detector-only multi-seed runner has now been added to execute five predeclared seeds (20270111–20270115), 200 scene families per seed and 1,000 family-cluster bootstrap replicates per seed without running the oracle-ROI classifier. It retains per-seed locked-test metrics and intervals and reports pooled counts descriptively without a pooled confidence interval. The runner is implemented but has not been executed; no new detector performance estimate is claimed. 


This study is scoped as software research and development: synthetic image generation, computer-vision feature extraction, classification, open-set decision logic, non-oracle detection benchmarking, statistical evaluation and reproducible implementation. Mechanical product design, factory engineering, physical robot integration and field certification are outside the present research scope. Their absence does not block the software-method study; all claims remain limited to the declared synthetic generator and evaluation conditions.

### 2.2 Scene-family generation

The benchmark generated 300 scene families with five scenes per family, yielding 1,500 scenes. Each scene contained one procedurally modelled fruit and an orchard-context proxy. Scene identifiers and family identifiers were deterministic strings derived from the master seed and family index. A fixed pseudorandom generator controlled fruit dimensions, position, orientation, class hue and nuisance parameters.

The image raster was 80 × 60 pixels. The pinhole projection parameters were fx = fy = 72 pixels, cx = 39.5 pixels and cy = 29.5 pixels. The camera coordinate convention was x-right, y-down and z-forward, with distances in metres. The trunk reference depth was 5.0 m. Fruit centres were sampled over x ∈ [−0.22, 0.22] m, y ∈ [−0.16, 0.16] m and z ∈ [3.2, 4.2] m. The three fruit radii were sampled independently from [0.18, 0.29] m, [0.22, 0.34] m and [0.17, 0.27] m, respectively; orientation was sampled over bounded Euler-angle ranges.

Each fruit surface was represented by 420 approximately uniform Fibonacci-sphere samples, transformed by its assigned orientation and projected through the pinhole model. A z-buffer selected the visible sample at each pixel. In the class-correlated condition, class appearance was encoded through a class-dependent hue centre with bounded random hue, saturation, value and per-sample variation. In the label-independent counterfactual, hue centres were sampled independently of the appearance label while retaining the same seed, family identifiers, split, geometry and nuisance-generation protocol. The scene included a procedural trunk and seven frond-like context structures. This is a low-fidelity point-splat renderer, not a physically based renderer or calibrated camera model.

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

The four known classes were used for supervised nearest-neighbour voting. Unknown records were retained exclusively for open-set evaluation and were not treated as a fifth supervised class. For each validation record, the distance to its nearest training neighbour was computed. Validation records included both known and unknown labels. Candidate thresholds were evaluated by balanced accuracy, defined as the mean of known acceptance and unknown rejection rates; ties preferred higher known acceptance and then the smaller threshold. The selected mode-specific threshold was fixed before test scoring. No threshold was selected from test outcomes.

Known coverage was the fraction of known test records receiving a known-class prediction. Accepted-known accuracy was the proportion of correct predictions among accepted known records. Macro-F1 used the four known classes and counted abstentions on known records as false negatives. Unknown rejection was the proportion of unknown test records rejected; unknown false acceptance was its complement.

### 2.7 Evaluation and statistical analysis

The primary metric was four-class macro-F1 with abstention penalty. Secondary metrics were known coverage, accepted-known accuracy, unknown rejection and unknown false-acceptance rate. Nuisance-slice metrics were calculated for low, medium and high illumination and for low/high occlusion using the same held-out test set; these slices are descriptive and are not independent cohorts.

Each primary-seed feature ablation used 500 scene-family bootstrap replicates. For the paired histogram palette intervention, retained predictions from both conditions were matched by scene ID and family ID and analysed with 10,000 paired family-cluster bootstrap resamples (seed 20261236). The additional seeds were treated as separate paired replications; their descriptive results were not pooled as if they were one independent test set. Families, not individual scenes, were sampled with replacement. The post-hoc threshold sensitivity analysis is reported as an exploratory operating-point trade-off and does not replace the validation-selected threshold. No multiple-seed confirmatory experiment was performed.

### 2.8 Reproducibility and implementation

The implementation is dependency-light Python and uses deterministic pseudorandom seeds, explicit feature extraction and serialisable experiment outputs. The relevant source modules are the 3D scene renderer, nuisance renderer, benchmark runner and family-cluster bootstrap utility in `research/three-volume/tools/`. The historical research CI evidence is identified in the manuscript evidence register and repository audit. Exact runner hardware, operating-system image, runtime/package versions and complete per-run provenance are not yet verified in the manuscript package and must not be inferred from the developer's laptop. A clean-checkout independent reproduction remains pending.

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
| Figures | Quantitative Figure 1 has verified raw-output lineage and checksum; Figure 7 is a separate illustrative synthetic SVG. | Figure 7 has a recorded generator, seed and checksum; it is not a raw benchmark sample |
| Result tables | Metrics reproduced in Section 3 | Reconcile every value and denominator with raw run outputs and analysis scripts |
| Workflow / architecture diagrams | Conceptual diagrams, if added | Label as design diagrams, not empirical results |
| Synthetic illustrations | Figure 7, `v1_synthetic_scene_and_mask.svg` | Editable SVG; generator `generate_synthetic_science_figures.py` v1.0.0; seed 20261231; illustrative only, not raw benchmark imagery |

Figure 1 is an SVG file present in the repository at `../figures/v1_macro_f1_ci.svg`. Its presence and SVG title metadata were checked. The quantitative Figure 1 raw-output lineage and checksum are verified in the figure lineage register; Figure 7 is a separate illustrative synthetic SVG, not a raw benchmark frame.

### 2.14 Supplementary materials and reproducibility package

The intended supplement should contain: (S1) dataset schema and data dictionary; (S2) generator and label-rule specification; (S3) frozen split manifest and hashes; (S4) software/dependency and licence/provenance manifest; (S5) hardware/runner environment report per run; (S6) exact commands/configurations/seeds; (S7) raw predictions or event logs; (S8) metric/statistical analysis scripts; (S9) figure-generation scripts and checksums; and (S10) CI logs and artifact index. Items not actually present in a release must be marked NOT RUN or NOT VERIFIED, not described as included.

## 3. Results

The primary paired experiment generated 300 scene families and 1,500 scenes. The deterministic split contained 1,060 training, 215 validation and 225 test scenes, with 43 held-out test families (180 known and 45 unknown records). The validation-only threshold was selected using both known and unknown validation examples by balanced accuracy; the test partition was not used for threshold selection. The simulator instance mask remained an oracle ROI.

**Table 1. Primary-seed held-out appearance metrics by feature ablation (class-correlated palette).**

| Feature ablation | Known coverage | Accepted-known accuracy | Macro-F1 with abstention penalty | 95% family-cluster interval | Unknown rejection |
|---|---:|---:|---:|---:|---:|
| RGB histogram | 0.785 | 0.578 | 0.507 | 0.436–0.584 | 0.651 |
| RGB moments | 0.820 | 0.638 | 0.575 | 0.494–0.658 | 0.628 |
| Combined | 0.785 | 0.622 | 0.545 | 0.461–0.621 | 0.651 |

The class-prior reference accuracy was 0.25. For the histogram mode, 15 of 43 unknown records were falsely accepted as known (false-acceptance rate 0.349). Histogram macro-F1 was 0.626, 0.515 and 0.305 in low-, mid- and high-illumination slices, respectively. These slices are descriptive subsets of the same held-out partition.

![Figure 1. V1 macro-F1 and family-cluster intervals](../figures/v1_macro_f1_ci.svg)

*Figure 1. Paired histogram macro-F1 difference between class-correlated and label-independent palettes across three seeds, with family-cluster 95% intervals.*

![Figure 7. Synthetic coconut appearance-code and instance-mask examples](../figures/v1_synthetic_scene_and_mask.svg)

*Figure 7. Illustrative deterministic ellipsoid renderings for four simulator appearance codes and the simulator instance-mask convention. This is not a raw benchmark RGB frame; the mask is an oracle illustration and does not represent end-to-end detection.*

### 3.1 Paired palette-independence counterfactual across three seeds

The label-independent condition retained the same generated family IDs, labels, split, renderer geometry and nuisance settings for each seed; hue centres were sampled independently of appearance labels. The primary seed used 300 families; two additional paired seeds used 180 families each. The histogram feature mode was evaluated on the same held-out scene records in each pair.

| Seed | Generated families | Held-out test families | Class-correlated macro-F1 | Label-independent macro-F1 | Paired difference | Paired family-cluster 95% interval |
|---|---:|---:|---:|---:|---:|---:|
| 20261231 | 300 | 43 | 0.507 | 0.140 | 0.367 | 0.270–0.466 |
| 20261232 | 180 | 29 | 0.619 | 0.209 | 0.410 | 0.285–0.523 |
| 20261233 | 180 | 26 | 0.663 | 0.247 | 0.416 | 0.303–0.526 |

Each interval used 10,000 paired scene-family bootstrap resamples (seed 20261236). Across seeds, median histogram macro-F1 was 0.619 with the class-correlated palette and 0.209 with label-independent hue. Unknown rejection under the class-correlated palette was 0.651, 0.793 and 0.577; under the counterfactual it was 0.488, 0.207 and 0.000. The paired macro-F1 difference was positive in every seed, and every family-cluster interval excluded zero.

The negative-control result indicates that the classifier relies strongly on the class-correlated hue prior. The counterfactual is diagnostic evidence of a simulator shortcut, not proof that all colour or texture information is invalid and not a test of real orchard appearance. It does, however, invalidate a broad visual-understanding interpretation of the current benchmark.

### 3.2 Evidence boundary

All labels remain simulator-defined operational appearance codes. No botanical maturity reference, cultivar/site/season sample, real-camera dataset, non-oracle object detection or field evaluation was used. The result therefore supports a reproducible shortcut-sensitivity study only; it does not establish maturity classification or field-generalizable recognition.

## 4. Discussion

The main finding is strong dependence on the renderer's class-correlated hue prior. Across three paired seeds, the histogram macro-F1 difference between class-correlated and label-independent palettes ranged from 0.367 to 0.416; all three 10,000-resample family-cluster intervals excluded zero. The label-independent condition reduced median histogram macro-F1 from 0.619 to 0.209. This is direct diagnostic evidence that the current feature/renderer combination exploits a palette shortcut rather than learning robust appearance cues.

The class-correlated condition itself remains weak as an open-set recognizer. Unknown rejection varied from 0.577 to 0.793 across seeds, while the label-independent condition ranged from 0 to 0.488. The primary-seed feature ablation showed RGB moments at macro-F1 0.575, histogram at 0.507 and combined features at 0.545. These results do not identify a deployable feature representation; they show that the apparent ranking and performance depend on the synthetic palette design and threshold operating point.

The family-disjoint split prevents related generated scenes from crossing partitions, but it does not remove construct or domain limitations. The renderer remains a low-fidelity point-splat approximation with simplified fruit morphology, foliage context, lighting and texture. The oracle instance mask also removes detection and localization from the task. Consequently, the benchmark does not evaluate end-to-end perception.

The contribution is narrow: a deterministic, family-disjoint benchmark contract with explicit unknown handling, nuisance slices and a paired palette-independence counterfactual for simulator-defined operational appearance codes. It does not introduce synthetic agricultural data generation, establish botanical maturity classes or demonstrate real-orchard visual understanding.

The next scientific step is not to tune the current model against the held-out set. It is to redesign the generator so that label, hue, morphology and texture can be independently varied; include non-oracle target proposals and broader unknown families; and freeze a new confirmatory protocol before generating a new test set. A biological reference or real-world data source would require separate rights, provenance and validation review.

## 5. Limitations

The renderer now exposes an explicit `palette_mode=label_independent` setting that samples each fruit's hue centre independently of its appearance code while retaining the same scene geometry path. Regression tests compare otherwise identical single-fruit scenes with different labels under this mode. This is an implementation-level counterfactual control; the reported three-seed intervention results above remain the previously executed experiment and are not retroactively attributed to this newly added renderer option. The renderer is a low-fidelity point-splat approximation with one fruit per scene, simplified trunk/frond context and limited physical material/lighting effects. Labels are simulator-defined operational appearance codes, not independently measured botanical maturity classes. The classifier receives an oracle instance-mask ROI and therefore does not evaluate detection, segmentation or end-to-end perception. The palette intervention isolates one known shortcut but does not eliminate all possible simulator shortcuts or establish realism.

The primary seed contains 43 held-out families; the two additional seeds contain 29 and 26 held-out families. The three seeds improve reproducibility but remain a small synthetic family population. Nuisance slices are descriptive subsets, not independent cohorts. Unknown rejection is variable across seeds. No real-world camera, biological reference, cultivar/site/season sample, field test or sim-to-real validation was used.

A fresh-runner clean-checkout replay is a software reproducibility check, not independent third-party reproduction. The complete raw-output-to-figure generation and checksum chain, final dependency/licence/provenance audit, author declarations and journal-specific submission package remain incomplete.

## 6. Conclusion

This study evaluated a deterministic, family-disjoint synthetic benchmark for four operational coconut appearance codes and an explicit unknown state. A paired palette-independence counterfactual across three seeds reduced histogram macro-F1 by 0.367–0.416, with all paired family-cluster intervals excluding zero. This exposes a strong class-correlated hue shortcut and weak open-set robustness. The simulator labels and oracle ROI restrict conclusions to the declared synthetic domain. The study does not establish botanical maturity classification, harvest readiness, fruit quality, yield or orchard deployment.

## Declarations

- **Funding:** To be confirmed by the author; do not infer external funding.
- **Conflicts of interest:** Author confirmation required.
- **Ethics:** No human or animal subjects are planned in this computational protocol; final declaration must match actual work.
- **Data/code availability:** Repository branch and release artefacts to be frozen and checked before submission.
- **Author contributions:** To be completed by the actual contributors; no roles are to be invented.
- **AI assistance disclosure:** Complete according to the selected journal's current policy and actual use.


## Reproducible synthetic illustration assets and data boundary

A supplementary, deterministic demonstration bundle can be generated under `synthetic_benchmark_assets/C01/` with the committed generator and `--seed 20270101 --per-paper 6` (six SVG frames). The frames vary simulator appearance code, palette, background, view angle, illumination and occlusion; palette is sampled independently of the appearance-code label. The associated `ground_truth.jsonl`, `index.csv` and `SHA256SUMS.json` retain scene-level labels, factors and file hashes. These assets are a reproducibility and pipeline illustration supplement only; they are **not** the raw scenes used to calculate the reported benchmark metrics, do not replace the frozen confirmatory split, and do not establish biological maturity or field generalization. The labels are simulator appearance codes, not botanical maturity classes. All files are marked synthetic.

## References

1. Barth, R., IJsselmuiden, J., Hemming, J., & van Henten, E. J. (2018). Data synthesis methods for semantic segmentation in agriculture: A Capsicum annuum dataset. *Computers and Electronics in Agriculture, 144*, 284–296. https://doi.org/10.1016/j.compag.2017.12.001
2. Ward, D., & Moghadam, P. (2020). Scalable learning for bridging the species gap in image-based plant phenotyping. *Computer Vision and Image Understanding, 197–198*, 103009. https://doi.org/10.1016/j.cviu.2020.103009
3. Schieber, H., Demir, K. C., Kleinbeck, C., Yang, S. H., & Roth, D. (2024). Indoor Synthetic Data Generation: A Systematic Review. *Computer Vision and Image Understanding, 240*, 103907. https://doi.org/10.1016/j.cviu.2023.103907
4. Moonen, S., Jansen, W., Liao, W., Rahmani, M. H., Ahar, A., Bey-Temsamani, A., Steckel, J., & Michiels, N. (2026). Synthetic Data for Data-Efficient Agricultural Computer Vision: Three Datasets and a Multi-Task Benchmark Across Real and Simulated Domains. *AgriEngineering, 8*(10), 414. https://doi.org/10.3390/agriengineering8100414

5. Hueller, J., Vecchio, M., & Antonelli, F. (2026). Designing effective synthetic datasets for fruit detection in agriculture. *Smart Agricultural Technology, 15*, 102605. https://doi.org/10.1016/j.atech.2026.102605

6. Mandava, R. K., Mittal, H., & Hemalatha, N. (2024). Identifying the maturity level of coconuts using deep learning algorithms. *Materials Today: Proceedings, 103*, 410–414. https://doi.org/10.1016/j.matpr.2023.09.071
7. Fu, Y., Zheng, H., Wang, Z., Huang, J., & Fu, W. (2025). Detection of multi-class coconut clusters for robotic picking under occlusion conditions. *International Journal of Agricultural and Biological Engineering, 18*(1), 267–278. https://doi.org/10.25165/j.ijabe.20251801.9031

8. Ushiroji, T., & Fujinaga, T. (2026). Automatic generation of synthetic data and object detection datasets in virtual environments based on tomato-harvesting robot vision. *Smart Agricultural Technology, 14*, article 101947. https://doi.org/10.1016/j.atech.2026.101947


## Parallel confirmatory detector campaign (implementation update)
A detector-only five-seed campaign runner has been added. Its preregistered defaults are 200 synthetic scene families per seed, seeds 20270111–20270115, and 1,000 family-cluster bootstrap replicates per seed. It bypasses the oracle-ROI appearance classifier, selects the detector score threshold using validation families only, and evaluates locked test families once. Per-seed results and intervals are retained; pooled counts are descriptive only and have no pooled confidence interval. The runner and tests have not yet completed an execution on the target commit, so this update reports no new detector performance result. Synthetic-only and baseline-detector limitations remain.