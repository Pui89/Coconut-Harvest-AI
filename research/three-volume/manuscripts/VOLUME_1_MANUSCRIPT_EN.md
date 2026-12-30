# PUI89-PSP-C01 — Volume 1 — Full Manuscript Working Draft (English)

**Permanent Research ID:** `PUI89-PSP-C01`  
**Research series:** PUI89 Synthetic-Only Coconut Research (PSP)  

**Title:** Family-Disjoint Synthetic Benchmarking of Coconut Appearance-State Recognition with Open-Set Abstention  
**Document status:** Manuscript Draft C — evidence-locked working manuscript based on the current integrated synthetic pilot and current-head CI artifact. Results remain exploratory; independent reproduction and journal-specific review remain open. **Not approved for submission.**

## Abstract

### Background
Agricultural vision systems are constrained by the cost and inconsistency of collecting images and producing reliable annotations. Synthetic data can provide repeatable labels from scene state, but its usefulness depends on whether the simulated appearance distribution is sufficiently specified and whether claims remain bounded by the simulator.

### Objective
This study is designed to establish a reproducible benchmark for classifying four operational coconut-fruit appearance categories from procedurally generated images, with simulator-derived labels, explicit unknown handling, family-level data splits, and robustness evaluation.

### Methods
A parameterized synthetic orchard generator is used to produce scene metadata and appearance codes. The proposed pipeline records generator and rule versions, fixed random seeds, scene-family identifiers, camera range, occlusion, illumination, coordinate metadata, and content hashes. A deterministic rendering pipeline produces RGB images and instance masks. Models were evaluated against simulator-native appearance labels using frozen scene-family train/validation/test splits. Baselines include colour/texture descriptors and CPU-feasible classifiers; abstention and controlled stress slices are included in the evaluation.

### Results

**Exploratory 3D synthetic pilot (not confirmatory).** Three hundred scene families produced 1,500 3D point-splat scenes with family-disjoint train/validation/test partitions (1,060/215/225 scenes; 45 independent test families). The RGB-histogram 7-nearest-neighbour ablation achieved the highest macro-F1 (0.606; 95% family-cluster bootstrap interval 0.551–0.654 based on 10,000 post-hoc family resamples), known-class coverage 0.889, and accepted-known accuracy 0.644. Unknown rejection was only 0.556 (false acceptance 0.444). RGB moments and combined features achieved macro-F1 0.569 and 0.562. The class-prior reference accuracy was 0.25. Illumination slices showed marked sensitivity (histogram macro-F1 0.748 at low illumination versus 0.497 at high illumination). Evaluation still used simulator instance masks as an oracle ROI and simulator-defined appearance codes; it does not establish botanical maturity, field performance, or sim-to-real transfer.

### Conclusions
The work may support a reproducible *within-simulator appearance benchmark* if the generator, rendering, split isolation, baselines, and tests are completed and independently reproduced. It cannot establish botanical maturity, internal fruit quality, harvest readiness, or real-orchard accuracy without separately approved and scientifically appropriate validation.

**Keywords:** coconut; agricultural computer vision; synthetic data; deterministic ground truth; domain randomization; appearance classification; abstention; reproducibility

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

Synthetic agricultural dataset generation and automatic ground-truth production are established research directions. Moonen et al. (2026) benchmarked synthetic and mixed real/synthetic data across three agricultural tasks and documented a synthetic-to-real performance gap. Hueller et al. (2026) developed procedural fruit-detection datasets using Blender/Unreal and compared domain-generalization strategies; Ushiroji and Fujinaga (2026) likewise described automatic synthetic dataset generation for tomato-harvesting robot vision. Therefore, this paper does not claim novelty in synthetic data generation itself, automatic labeling, or sim-to-real transfer. Its narrower hypothesis is that a deterministic coconut appearance-code contract, family-disjoint evaluation, open-set abstention, and nuisance-stratified reporting can form a reproducible synthetic benchmark. The present 3D pilot still uses oracle instance-mask ROIs, weak unknown rejection and low-fidelity image formation; it does not yet establish a validated benchmark or agricultural maturity recognition.

## 2. Materials and Methods

### 2.1 Study design and scope

This is a computational benchmark study. Its ground truth is the authoritative state stored by the simulator, not a human interpretation of an image and not an independent biological measurement. No human annotation, manual label correction, or pseudo-labeling is used. All reported conclusions must identify whether they concern metadata determinism, renderer integrity, model performance on synthetic images, or real-world validity. These are separate evidence levels.

### 2.2 Data contract and scene generation

Each record is expected to include schema version, source type, generator/simulator version, seed, scene ID, scene-family ID, split, object ID, appearance code, appearance class, appearance status, label-rule version, 3D position, coordinate-frame declaration, nuisance parameters, and SHA-256 digest. Unknown appearance is represented explicitly and must not be coerced into one of the four classes.

The current metadata generator uses a fixed pseudorandom seed and assigns records to splits through a deterministic hash of scene-family IDs. This is intended to keep related records together. The split auditor checks required fields, class-code consistency, finite values, duplicate scene/object identifiers, family isolation, deterministic split assignment, and record hashes. These checks are implementation claims until the tests are executed and their logs retained.

### 2.3 Rendering pipeline

The current renderer produces 64×64 ASCII PPM RGB images, PGM depth proxies, and PGM instance masks. It is a 2D orthographic procedural proxy with simple fruit palettes and frond-like contextual lines. Its depth is a constant per-fruit proxy derived from camera range. It does not model perspective projection, calibrated camera intrinsics/extrinsics, physical materials, realistic foliage occlusion, sensor noise, or physically correct depth.

Consequently, the current renderer is suitable for testing deterministic file creation, masks, manifests, and pipeline integrity. It is not yet suitable for claims about realistic coconut appearance, calibrated RGB-D sensing, or sim-to-real transfer. A higher-fidelity renderer may be introduced only after software licensing, asset provenance, dependency origin/control, and local compute feasibility are documented.

### 2.4 Dataset partitioning and leakage control

The primary partitioning unit is the scene family, not the individual image. A family must appear in exactly one of training, validation, or test. The split manifest must be frozen before model selection. Duplicate and near-duplicate checks should operate on metadata and rendered-file hashes, with a documented threshold for any perceptual similarity test. Test data must not be used for model selection, threshold tuning, or renderer parameter tuning.

### 2.5 Classification baselines

The minimum comparison set is:
1. A transparent colour-statistics baseline.
2. A colour-plus-texture feature baseline.
3. A CPU-feasible classical classifier.
4. A compact learning-based classifier only if the local free software stack and available hardware support a reproducible run.

The final manuscript must state all feature definitions, preprocessing, hyperparameters, model-selection rules, software versions, and compute environment. A model must not be added solely to inflate the number of comparisons.

### 2.6 Unknown handling and selective prediction

Records with simulator appearance code `unknown` are excluded from four-class supervised accuracy and retained as a separate unknown/out-of-domain evaluation set. A model prediction may be withheld when its confidence is below a threshold fixed using validation data only. Coverage is the proportion of eligible samples receiving a class prediction. Selective risk is the error rate among covered samples. The threshold, calibration procedure, and handling of ties must be predeclared.

### 2.7 Evaluation metrics and uncertainty

Report per-class precision, recall, and F1; macro-F1; confusion matrix; balanced accuracy; coverage; selective risk; abstention rate; class support; stress-slice metrics by illumination, range, occlusion, and viewpoint; CPU inference time; peak memory; and model size. The implemented calibration utility additionally computes multiclass Brier score, fixed-bin expected calibration error (ECE), reliability-bin counts, and risk–coverage points for explicitly supplied confidence thresholds. Calibration bins and thresholds must be declared before test evaluation; thresholds are selected on validation data only. Calibration is specific to the synthetic distribution and must not be interpreted as biological or field calibration. Confidence intervals or repeated-seed variability must use scene family as the resampling unit; correlated images from one family are not independent replicates.

### 2.8 Statistical and reproducibility protocol

Every run must record commit SHA, environment, dependency versions, seed, split-manifest hash, model configuration, raw predictions, and metrics. At least one clean-checkout reproduction must be completed. Statistical comparisons must state the unit of resampling and multiple-comparison handling where applicable. Missing data and failed runs must be reported rather than silently discarded.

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

The expanded 3D pilot now contains 45 held-out families. Histogram features achieved macro-F1 0.606, but unknown false acceptance remained 0.444 and high-illumination performance fell to macro-F1 0.497. The oracle ROI and synthetic labels remain substantial limitations; this is a benchmark-development result, not a validated appearance classifier.

The pilot demonstrates that the repository can generate a fixed number of low-resolution synthetic records, preserve simulator-native labels, and pass a manifest-integrity audit. It does not demonstrate that the image distribution is representative of coconut orchards. The perfect known-class score is therefore evidence of an under-challenging classification problem, not evidence of a highly capable classifier. In particular, a palette-coded renderer can make the class label nearly identical to a colour threshold; such a result cannot support claims about learned visual understanding.

The methodological value that remains worth testing is the combination of a versioned appearance-label contract, family-isolated data splits, explicit unknown handling, calibration reporting, and controlled nuisance-factor evaluation. This contribution must be compared with prior agricultural synthetic-data pipelines, including recent multi-task synthetic benchmarks. A novelty claim should be limited to the exact benchmark design and evidence actually established. The addition of Brier score, ECE, and risk–coverage metrics improves evaluation completeness but is not, by itself, a novel scientific contribution.

The 800-scene pilot has only 74 held-out known-class examples and 16 unknown examples. It is too small and too simple to support narrow confidence intervals or meaningful robustness conclusions. The 13/16 unknown rejection count also leaves three unknown examples accepted by the classifier; those errors require inspection and must not be hidden by reporting known-class accuracy alone. The test set must remain frozen while a materially richer renderer and baselines are developed.

Most importantly, the four labels are operational visual appearance codes. They are not independently validated botanical maturity classes. Without a permitted independent biological reference, the paper must not infer physiological maturity, internal quality, harvest readiness, yield, or real-orchard accuracy. Under the project's synthetic-only and no-human-annotation constraints, the defensible claim is limited to reproducibility and predictive behaviour within a declared simulator domain.

## 5. Limitations

The renderer is a 64×64 2D orthographic proxy with simplified palettes and frond-like lines. It does not provide realistic 3D coconut morphology, physically based materials, calibrated camera geometry, realistic foliage occlusion, or sensor noise. No empirical coconut appearance distribution or independent biological reference has been established. The pilot test set is small, and the perfect known-class score indicates that the current task is too easy. The new calibration evaluator is unit-tested but has not yet been used to report calibration metrics from a full held-out prediction set. No complete baseline comparison, scene-family bootstrap interval, stress-slice analysis, or independent clean-checkout reproduction of the full scientific experiment is available. These gaps prevent a results-complete journal submission.

## 6. Conclusion

The current evidence supports a reproducible synthetic benchmark prototype, not a validated agricultural vision benchmark. Across 45 held-out families, the best feature ablation achieved macro-F1 0.606, while unknown false acceptance remained 0.444 and high-illumination performance degraded. The oracle ROI and low-fidelity renderer prevent end-to-end or field claims. A stronger contribution requires non-oracle detection baselines, richer morphology/texture/background variation, improved open-set rejection, frozen stress evaluation and independent reproduction.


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
