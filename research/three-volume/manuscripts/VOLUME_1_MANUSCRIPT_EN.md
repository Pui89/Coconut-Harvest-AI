# Volume 1 — Full Manuscript Working Draft (English)

**Title:** Synthetic-Data-Driven Coconut Appearance-Stage Classification with Deterministic Ground-Truth Generation  
**Document status:** Manuscript Draft A — design/methods drafted and a preliminary 2D synthetic smoke experiment executed; full experiments and novelty verification remain open. **Not for journal submission.**

## Abstract

### Background
Agricultural vision systems are constrained by the cost and inconsistency of collecting images and producing reliable annotations. Synthetic data can provide repeatable labels from scene state, but its usefulness depends on whether the simulated appearance distribution is sufficiently specified and whether claims remain bounded by the simulator.

### Objective
This study is designed to establish a reproducible benchmark for classifying four operational coconut-fruit appearance categories from procedurally generated images, with simulator-derived labels, explicit unknown handling, family-level data splits, and robustness evaluation.

### Methods
A parameterized synthetic orchard generator is used to produce scene metadata and appearance codes. The proposed pipeline records generator and rule versions, fixed random seeds, scene-family identifiers, camera range, occlusion, illumination, coordinate metadata, and content hashes. A deterministic rendering pipeline produces RGB images and instance masks. Models are to be evaluated against simulator-native appearance labels using frozen scene-family train/validation/test splits. Baselines include colour/texture descriptors and CPU-feasible classifiers; abstention and controlled stress slices are included in the evaluation.

### Results
**Preliminary smoke test only.** On 800 scenes from the 64×64 orthographic 2D palette renderer, 530 known-class samples were used for training and 74 known-class samples for held-out testing; known accuracy and macro-F1 were 1.00, and 13/16 unknown samples were rejected. The perfect score reflects a simple simulator palette, not biological validity, real-image generalization, or orchard performance. This is not a journal-grade benchmark.

### Conclusions
The work may support a reproducible *within-simulator appearance benchmark* if the generator, rendering, split isolation, baselines, and tests are completed and independently reproduced. It cannot establish botanical maturity, internal fruit quality, harvest readiness, or real-orchard accuracy without separately approved and scientifically appropriate validation.

**Keywords:** coconut; agricultural computer vision; synthetic data; deterministic ground truth; domain randomization; appearance classification; abstention; reproducibility

## 1. Introduction

Computer vision in agriculture frequently depends on images captured under changing illumination, viewpoint, occlusion, plant architecture, and background conditions. Dataset construction is particularly demanding when pixel-level or instance-level labels are needed. Synthetic-data methods offer a way to generate labels directly from scene geometry and rendering state, but the synthetic-to-real gap and the validity of the simulated domain remain central limitations.

Agricultural synthetic-data research has demonstrated procedural generation and automatic label production for plant segmentation and phenotyping. Barth et al. developed a synthetic Capsicum dataset using measured plant properties and compared it with empirical greenhouse images. Ward and Moghadam used domain-randomized synthetic plant images for image-based phenotyping. Systematic reviews identify scene variation, including lighting and texture, as important factors in synthetic-data design. More recently, Moonen et al. (2026) reported a multi-task agricultural benchmark using procedural synthetic datasets for apple detection, potato–stone classification, and carrot-crack detection, with both synthetic-only and mixed real/synthetic training configurations. Their results showed a measurable synthetic-to-real performance gap for synthetic-only training, while limited real data combined with synthetic data improved performance. This sets a substantially higher benchmark than a palette-coded toy renderer. Because the present project is synthetic-only and does not use human annotations or real-image labels, its claims must remain within the simulator; novelty must come from the coconut-specific scene contract, deterministic truth, family-isolated evaluation, and rigorously controlled stress tests—not from implying sim-to-real transfer. These studies also establish a high bar: a synthetic dataset is not scientifically validated merely because labels are generated automatically.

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

### 2.7 Evaluation metrics

Report per-class precision, recall, and F1; macro-F1; confusion matrix; balanced accuracy; coverage; selective risk; abstention rate; class support; stress-slice metrics by illumination, range, occlusion, and viewpoint; CPU inference time; peak memory; and model size. Confidence intervals or repeated-seed variability must be computed using a method appropriate to the sampling unit (scene family). Do not treat correlated images from one family as independent replicates.

### 2.8 Statistical and reproducibility protocol

Every run must record commit SHA, environment, dependency versions, seed, split-manifest hash, model configuration, raw predictions, and metrics. At least one clean-checkout reproduction must be completed. Statistical comparisons must state the unit of resampling and multiple-comparison handling where applicable. Missing data and failed runs must be reported rather than silently discarded.

## 3. Results

**Preliminary software smoke evidence (CI run 52333402010; not a scientific validation result).** An 800-scene 2D procedural-rendering pipeline completed, and the render-manifest integrity audit passed. The baseline used 530 known-class training records and was evaluated on 74 held-out known-class records plus 16 held-out unknown records. On this toy distribution, known-class accuracy, coverage, and macro-F1 were each 1.00; 13/16 unknown records were rejected (0.8125). The experiment used a 64×64 orthographic palette renderer and simulator-native labels.

These results are intentionally reported as a pipeline smoke test only. Perfect performance on a small, low-fidelity palette distribution is a warning that the task is too easy; it does not establish biological-stage validity, visual realism, robustness, sim-to-real transfer, or orchard performance. The 74 known test records are not a journal-grade benchmark. A submission still requires a defensible coconut appearance model, substantially broader scene/lighting/occlusion stress tests, uncertainty intervals, stronger baselines, and a verified novelty contribution. Retain the run artifact and its SHA-256 linkage.

## 4. Discussion — Questions to resolve after experiments

The discussion must determine whether the benchmark adds methodological value beyond existing agricultural synthetic-data pipelines. It must compare the actual generator and evaluation protocol with prior work, explain which nuisance factors were represented and which were omitted, assess the consequences of the 2D renderer if it remains in use, and distinguish deterministic label correctness from visual realism. If results are limited to a simple palette-coded renderer, the paper must be reframed as a software/data-contract validation note rather than a high-impact agricultural vision contribution.

A positive synthetic test score would show only that a model learned the declared synthetic distribution. It would not establish that the four categories correspond to biological stages or that the model performs in a real orchard. Any real-image assessment would require separately approved rights and a carefully specified evaluation protocol; the current project rule prohibits human annotations as ground truth.

## 5. Limitations

The present implementation has a low-fidelity 2D renderer, no validated coconut morphology distribution, no empirical calibration of appearance parameters, no field dataset, no independent biological reference, and no completed model evaluation. The metadata generator's deterministic behavior and the audit utilities still require executed test evidence. These limitations currently block a results-complete journal submission.

## 6. Conclusion

This manuscript defines a reproducible protocol for simulator-native coconut appearance classification. Its contribution remains provisional until a sufficiently expressive generator, robust renderer, leakage-controlled dataset, model baselines, statistical evaluation, and independent reproduction are completed. The work is strictly about synthetic visual appearance and must not be represented as biological maturity classification or field-validated performance.

## Declarations

- **Funding:** To be confirmed by the author; do not infer external funding.
- **Conflicts of interest:** Author confirmation required.
- **Ethics:** No human or animal subjects are planned in this computational protocol; final declaration must match actual work.
- **Data/code availability:** Repository branch and release artefacts to be frozen and checked before submission.
- **Author contributions:** To be completed by the actual contributors; no roles are to be invented.
- **AI assistance disclosure:** Complete according to the selected journal's current policy and actual use.

## References

1. Barth, R., IJsselmuiden, J., Hemming, J., & van Henten, E. J. (2018). Data synthesis methods for semantic segmentation in agriculture: A Capsicum annuum dataset. *Computers and Electronics in Agriculture, 144*, 284–296. https://doi.org/10.1016/j.compag.2017.12.001
2. Ward, D., & Moghadam, P. (2020). Scalable learning for bridging the species gap in image-based plant phenotyping. *Computer Vision and Image Understanding*. https://doi.org/10.1016/j.cviu.2020.103009
3. Schieber, H., Demir, K. C., Kleinbeck, C., Yang, S. H., & Roth, D. (2024). Indoor Synthetic Data Generation: A Systematic Review. *Computer Vision and Image Understanding, 240*, 103907. https://doi.org/10.1016/j.cviu.2023.103907
4. Moonen, S., Jansen, W., Liao, W., Rahmani, M. H., Ahar, A., Bey-Temsamani, A., Steckel, J., & Michiels, N. (2026). Synthetic Data for Data-Efficient Agricultural Computer Vision: Three Datasets and a Multi-Task Benchmark Across Real and Simulated Domains. *AgriEngineering, 8*(10), 414. https://doi.org/10.3390/agriengineering8100414

**Reference verification note:** bibliographic metadata was checked against publisher/index pages during drafting; recheck full author list, page/article number, access rights, and citation style before submission.
