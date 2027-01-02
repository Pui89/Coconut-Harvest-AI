# COCONUT-PROMOTION-01
## Synthetic-Image-Based Classification of Coconut External Appearance with Deterministic Simulator-Grounded Labels

**English manuscript — translated working draft 0.1**  
**Thai source:** `01_SYNTHETIC_IMAGE_COCONUT_APPEARANCE_CLASSIFICATION_TH.md`  
**Status:** Technical working draft; not submission-ready. English translation requires scientific and language review, reference verification, author confirmation, and final evidence reconciliation.

> **Promotion-track separation.** This document belongs to the three-work promotion dossier. It is separate from the PSP-C01/PSP-C02/PSP-C03 international-journal publication plan and does not alter that plan. The existence of this draft does not establish that the applicant performed every research task or that the work is an official Department of Agriculture output.
>
> **Evidence boundary.** All numerical results reported here are from synthetic data and simulation. They are not field results, tests of a physical robot, biological maturity validation, or machinery safety evidence.

## Abstract

### Background
Agricultural computer vision is constrained by the cost of image acquisition and consistent annotation. Synthetic data can provide repeatable labels from simulator scene state, but its value depends on the realism and declared distribution of image characteristics and on keeping claims within the simulator's validity domain.

### Objective
This study develops a reproducible benchmark prototype for classifying four operational categories of visible coconut external appearance from procedurally generated images. The benchmark uses simulator-derived labels, scene-family-disjoint data splits, explicit unknown handling, and controlled robustness evaluation.

### Methods
A procedural synthetic coconut-orchard scene generator and appearance-code contract were specified. Generator version, label-rule version, random seed, scene-family identifier, camera range, occlusion, illumination, coordinates, and hashes were recorded. A deterministic renderer generated RGB images and instance masks. Transparent color/texture feature baselines and CPU-compatible classifiers were evaluated using train/validation/test partitions separated by scene family. Abstention and stress conditions were assessed.

### Results
An exploratory integrated 3D synthetic run (seed 20261231) generated 300 scene families and 1,500 scenes. Family-disjoint partitions contained 1,095 training, 190 validation, and 215 held-out test scenes. The test set comprised 43 families, with 172 known-class and 43 unknown records. The out-of-distribution threshold was selected on validation data containing known and unknown examples by maximizing balanced accuracy. RGB moments achieved the highest recorded macro-F1 with abstention penalty, 0.5755 (family-cluster 95% interval 0.4937–0.6580), with known coverage 0.8198, accepted-known accuracy 0.6383, unknown rejection 0.6279, and unknown false acceptance 0.3721. The classifier used a simulator instance mask as an oracle region of interest (ROI). Labels are simulator-defined appearance codes, not biological maturity classes.

### Conclusion
The evidence supports an exploratory synthetic appearance-classification benchmark within the declared simulator only. It does not establish physiological maturity, internal quality, harvest readiness, or performance in real coconut orchards.

**Keywords:** coconut; agricultural computer vision; synthetic data; deterministic ground truth; domain randomization; external appearance; open-set recognition; abstention; reproducibility.

## 1. Introduction

Agricultural vision systems must operate under changing illumination, viewpoint, occlusion, plant structure, and background. Dataset construction is expensive, particularly when pixel- or object-level labels are required. Synthetic data can generate labels directly from scene geometry and rendering state. However, the simulation-to-reality gap and the validity of the simulated domain remain central limitations.

Prior work has demonstrated procedural plant modelling and automatic annotation, including the Capsicum dataset of Barth et al. and image-based plant phenotyping work by Ward and Moghadam. Schieber et al.'s systematic review identifies scene diversity, including illumination and surface appearance, as important factors in synthetic-data design. Moonen et al. (2026) reported a multi-task agricultural computer-vision benchmark using synthetic scene-generation pipelines for apple detection, potato-versus-stone classification, and carrot-crack detection, comparing synthetic-only training with real and mixed data. Their findings describe a synthetic-to-real gap under synthetic-only training and improvements from adding limited real data. This raises the benchmark standard beyond a toy renderer that assigns a fixed colour to each class.

The present project is constrained to synthetic-only data and does not use human annotations or labels derived from real images. Its claims must therefore remain within the simulator. Any defensible contribution must be tied to a coconut-specific scene contract, deterministic simulator truth, family-disjoint evaluation, and controlled stress tests—not sim-to-real transfer. Hueller, Vecchio, and Antonelli (2026) further report Blender/Unreal-based synthetic fruit-detection pipelines emphasizing photorealism and real-domain evaluation. Such real-domain validation is not available under the current synthetic-only constraint.

The task is deliberately narrow: classify visible external-appearance codes in a declared synthetic domain. The four operational labels—`young_green`, `mature_green`, `yellow`, and `brown_aging`—are project-defined appearance codes, not biologically validated maturity stages. They must not be interpreted as internal quality, harvest readiness, or yield.

### 1.1 Research question
Can a deterministic synthetic coconut-orchard image-generation process and simulator-derived labels support a reproducible benchmark for four visible-appearance categories, while explicitly measuring uncertainty, unknown inputs, and controlled scene variation?

### 1.2 Objectives
1. Define a data contract for synthetic coconut scenes.
2. Generate reproducible scene families with appearance codes and provenance.
3. Produce RGB images and instance masks with file-integrity evidence.
4. Compare transparent baselines and CPU-compatible classifiers.
5. Evaluate held-out scene families and controlled stress conditions.
6. Report abstention, failure modes, computational cost, and limitations without extending claims to biology or field performance.

### 1.3 Testable hypotheses
- H1: A fixed-seed generator produces byte-identical metadata under a pinned software environment.
- H2: Scene-family-disjoint splitting provides a more credible within-simulator generalization estimate than image-level random splitting.
- H3: Controlled changes in illumination, viewpoint, scale, and occlusion affect performance and can be quantified through stress slices.
- H4: Abstention creates a measurable trade-off between coverage and selective risk; this trade-off must be measured rather than assumed.

### 1.4 Related work and novelty boundary
Synthetic agricultural datasets and automatic ground-truth generation are established approaches. Moonen et al. (2026) compare synthetic and mixed real/synthetic data across three agricultural tasks; Hueller et al. (2026) develop fruit datasets with Blender/Unreal and evaluate domain generalization; Ushiroji and Fujinaga (2026) report synthetic dataset generation for tomato-harvesting robot vision. This manuscript therefore does not claim novelty for synthetic data generation, automatic labelling, or sim-to-real transfer. Its narrower hypothesis concerns a deterministic coconut appearance-code contract combined with family-disjoint evaluation, open-set abstention, and nuisance-stratified reporting. The current pilot still uses an oracle instance-mask ROI, has weak unknown rejection, and uses a low-resolution renderer. It is not a validated agricultural maturity classifier.

## 2. Materials and Methods

### 2.1 Study design and scope
This is a computational benchmark study. Ground truth is taken from the simulator's known state, not from human interpretation or biological measurement. Human annotation, manual label correction, and pseudo-labels are outside the current protocol. Each conclusion must distinguish deterministic metadata evidence, renderer integrity, synthetic-image model performance, and real-world validity; these are different evidence levels.

### 2.2 Data contract and scene generation
Each record should include schema version, source type, generator/simulator version, seed, scene ID, scene-family ID, split, object ID, appearance code/class/status, label-rule version, 3D position, coordinate frame, nuisance parameters, and SHA-256 digest. Unknown status is explicit and must not be forced into one of the four known classes.

The generator uses fixed pseudorandom seeds and assigns splits from a hash of scene-family IDs so related scenes remain in one partition. The split auditor checks required fields, class-code consistency, finite values, duplicate scene/object identifiers, family isolation, deterministic splits, and record hashes. These are implementation properties only when supported by actual run logs.

### 2.3 Rendering pipeline
The current renderer creates 64×64 ASCII PPM RGB images, PGM depth proxies, and PGM instance masks using a 2D orthographic projection. It uses simplified fruit colours and leaf-like lines; depth is constant per fruit based on camera range. It does not simulate perspective, calibrated camera intrinsics/extrinsics, physical materials, realistic leaf occlusion, sensor noise, or geometrically accurate depth.

Accordingly, the renderer is suitable for testing deterministic file generation, masks, manifests, and pipeline integrity. It is not suitable for claims of photorealism, calibrated RGB-D measurement, or sim-to-real transfer. Any higher-fidelity renderer must undergo licence, asset provenance, dependency origin/control, and local-compute feasibility checks.

### 2.4 Data splitting and leakage prevention
Scene family—not individual image—is the primary split unit. Each family must occur in exactly one of train, validation, or test. The split manifest must be frozen before model selection. Duplicate and near-duplicate records should be checked using metadata and image hashes, with a declared perceptual-similarity threshold if used. Test data must not be used for model selection, threshold tuning, or renderer adjustment.

### 2.5 Classification baselines
The minimum comparison set comprises (1) an interpretable colour-statistics baseline, (2) combined colour and texture features, (3) a CPU-compatible classical classifier, and (4) a compact learning model only if free tools and local resources support reproducibility. Features, preprocessing, hyperparameters, model-selection rules, software versions, and compute environment must be recorded.

### 2.6 Unknown inputs and selective prediction
Records labelled unknown are excluded from supervised four-class accuracy and retained as a separate unknown/out-of-domain evaluation set. A model may abstain when its score is below a threshold selected on validation data only. Coverage is the proportion of records receiving a prediction; selective risk is the error rate among accepted predictions. Threshold selection, calibration, and tie handling must be declared.

### 2.7 Metrics
Report per-class precision, recall and F1; macro-F1; confusion matrix; balanced accuracy; coverage; selective risk; abstention rate; class support; stress-slice metrics by illumination, range, occlusion and viewpoint; CPU inference time; peak memory; and model size. Confidence intervals and multi-seed variability must use an appropriate sampling unit. Related images from the same scene family must not be treated as independent observations.

### 2.8 Statistical analysis and reproducibility
Every run must record commit SHA, environment, dependency versions, seed, split-manifest hash, model configuration, raw predictions, and metrics. At least one clean-checkout reproduction is required. Statistical comparisons must state the resampling unit and multiple-comparison handling where appropriate. Missing data and failed runs must be reported rather than silently removed.

### 2.9 Calibration, selective prediction, and family-level uncertainty
The evaluation tools support multiclass Brier score, fixed-bin expected calibration error (ECE), reliability bins, and risk–coverage curves. Bin definitions, sample counts, and metric denominators must be recorded. Confidence thresholds must be selected on a frozen validation set only. Confidence intervals should resample scene families rather than individual images.

These tools are evaluators for supplied prediction records; their existence does not establish that a full confirmatory prediction bundle or complete Brier/ECE analysis has been produced. Calibration within a simulator is not evidence of calibration in real orchards.

## 3. Results

The integrated run used seed 20261231 and generated 300 scene families (1,500 scenes). Family-disjoint partitions contained 1,095 training, 190 validation, and 215 held-out test scenes. The held-out test contained 43 families (172 known and 43 unknown records). A 7-nearest-neighbours classifier with train-only standardization was used. For each feature ablation, the open-set distance threshold was selected on validation known and unknown records by maximizing balanced accuracy. No test labels were used for threshold selection. Family-cluster bootstrap intervals were based on 500 replicates. The simulator instance mask remains an oracle ROI upper bound, not an end-to-end detector.

**Table 1. Synthetic appearance classification and unknown rejection by feature ablation**

| Feature ablation | Known coverage | Accuracy among accepted known | Macro-F1 with abstention penalty (95% family CI) | Unknown rejection | Unknown false acceptance |
|---|---:|---:|---:|---:|---:|
| RGB histogram | 0.785 | 0.578 | 0.507 (0.436–0.584) | 0.651 | 0.349 |
| RGB moments | 0.820 | 0.638 | **0.575 (0.494–0.658)** | 0.628 | 0.372 |
| Combined | 0.785 | 0.622 | 0.545 (0.461–0.621) | 0.651 | 0.349 |

The class-prior baseline had accuracy 0.25. Although RGB moments achieved the highest macro-F1, it incorrectly accepted 16 of 43 unknown records (false-acceptance rate 0.372). Histogram and combined features rejected 28 of 43 unknown records (0.651) but had lower macro-F1. Validation calibration improved threshold selection but did not make open-set recognition reliable.

For RGB moments, macro-F1 in nuisance slices was 0.682 under low illumination, 0.530 under medium illumination, and 0.492 under high illumination. High- and low-occlusion slices yielded 0.593 and 0.541, respectively. These are descriptive slices from the same test set, not independent cohorts. The renderer uses simplified illumination, texture, and foreground-bar occlusion rather than calibrated natural-orchard image formation.

![Figure 1. Macro-F1 and family-cluster confidence interval](../three-volume/figures/v1_macro_f1_ci.svg)

*Figure 1. Macro-F1 with abstention penalty and family-cluster 95% interval across 43 held-out test families.*

### 3.1 Validation-only OOD threshold selection
Thresholds were selected using known and unknown validation distances by maximizing balanced accuracy between known acceptance and unknown rejection. Validation results were: histogram threshold 1.331 (known acceptance 0.829, unknown rejection 0.711, balanced accuracy 0.770); moments threshold 0.619 (0.868, 0.684, 0.776); and combined threshold 1.577 (0.816, 0.711, 0.763). These are validation calibration results, not test results. Held-out unknown false acceptance remains a key generalization measure.

Current evidence supports only a synthetic appearance-benchmark prototype. It does not validate botanical maturity, harvest readiness, natural orchard imagery, cultivar/season transfer, or field performance. The oracle ROI prevents an end-to-end detection claim. Unknown false acceptance and illumination sensitivity remain high; the current status is **NO-GO for journal submission**.

## 4. Discussion

In the seed-20261231 experiment, RGB moments achieved macro-F1 0.575 (family-cluster 95% interval 0.494–0.658) on 43 held-out families. However, unknown false acceptance remained 0.372 and high-illumination macro-F1 was 0.492. The oracle ROI and synthetic labels remain substantial limitations; the classifier is not validated.

The pilot shows that the repository can generate a fixed set of synthetic records, preserve simulator labels, and pass manifest-integrity checks. It does not show that the image distribution represents real coconut orchards. Perfect known-class scores in earlier pilots may indicate that the task is too easy, rather than high classifier capability. In particular, a renderer that assigns colours by class can make classification nearly equivalent to colour thresholding and does not support a visual-understanding claim.

The methodological questions worth further testing are a versioned appearance-code contract, scene-family-disjoint splits, explicit unknown handling, calibration reporting, and controlled nuisance-factor evaluation. These must be compared against existing agricultural synthetic-data pipelines, including newer multi-task benchmarks. Brier score, ECE, and risk–coverage curves would improve evaluation completeness but are not scientific novelty by themselves.

The earlier 800-scene pilot contained only 74 known-class test examples and 16 unknown examples, too few and too easy to support narrow confidence intervals or strong robustness conclusions. Rejection of 13/16 unknown records still left three unknown records accepted. These errors must remain visible. The test set must be frozen while improving the renderer and baselines.

Crucially, the four labels are operational appearance codes, not biologically validated maturity stages. Without an independent, authorized biological reference, the paper must not infer physiological maturity, internal quality, harvest readiness, yield, or real-orchard accuracy. Under the synthetic-only and no-human-annotation constraints, defensible claims are limited to reproducibility and predictive behaviour within the declared simulator domain.

## 5. Limitations

The current implementation uses a low-resolution 2D orthographic renderer. It lacks three-dimensional coconut morphology, physically based materials, calibrated cameras, realistic leaf occlusion, and a complete sensor-noise model. Appearance distributions have not been validated against empirical orchard data or independent biological references. The pilot test set is small, and earlier perfect scores suggest an overly simple task. Calibration and cluster-bootstrap tools exist in the codebase, but a full held-out prediction bundle with complete Brier/ECE reporting, comprehensive baseline comparison, full stress-slice analysis, and independent clean-checkout reproduction has not been established. These limitations preclude describing the work as a validated benchmark.

## 6. Conclusion

Current evidence supports only a reproducible synthetic benchmark prototype, not a validated agricultural vision benchmark. Across 43 held-out families, RGB moments achieved the highest macro-F1 of 0.575, but unknown false acceptance remained 0.372 and high-illumination macro-F1 was 0.492. The oracle ROI and simplified renderer do not support end-to-end or field claims. Further work requires non-oracle detection baselines, greater morphological/texture/background diversity, improved open-set rejection, and independent reproduction.

## Declarations

- **Funding:** To be confirmed by the author(s); no external funding is inferred.
- **Conflict of interest:** Pending author confirmation.
- **Ethics:** The computational protocol did not plan human or animal subjects; the final statement must reflect the work actually performed.
- **Data and code availability:** The branch and release artifacts must be pinned and audited before any release.
- **Author contributions:** Include only actual contributors and verified roles.
- **AI-use disclosure:** Must follow the selected journal or agency policy and accurately describe actual use.

## Literature-review update (29 December 2026)

Prior work has used deep learning to identify coconut maturity levels (Mandava et al., 2024), detected multiple coconut-cluster classes under occlusion (Fu et al., 2025), and studied canopy target recognition for harvesting (Fu et al., 2026). This work therefore does not claim to be the first system for coconut maturity classification, coconut detection, or automated picking-point localization. Its four labels are simulator-defined appearance codes, not biological maturity states. A potentially defensible contribution is limited to a deterministic coconut-specific 3D synthetic-data generator and a family-disjoint synthetic-domain benchmark with explicit OOD/selective-prediction and calibration evaluation. The simulator instance mask in the pilot is an oracle upper bound, not a deployed detector; no sim-to-real or field-performance claim is made.

## References

1. Barth, R., IJsselmuiden, J., Hemming, J., & van Henten, E. J. (2018). Data synthesis methods for semantic segmentation in agriculture: A Capsicum annuum dataset. *Computers and Electronics in Agriculture, 144*, 284–296. https://doi.org/10.1016/j.compag.2017.12.001
2. Ward, D., & Moghadam, P. (2020). Scalable learning for bridging the species gap in image-based plant phenotyping. *Computer Vision and Image Understanding, 197–198*, article 103009. https://doi.org/10.1016/j.cviu.2020.103009
3. Schieber, H., Demir, K. C., Kleinbeck, C., Yang, S. H., & Roth, D. (2024). Indoor Synthetic Data Generation: A Systematic Review. *Computer Vision and Image Understanding, 240*, 103907. https://doi.org/10.1016/j.cviu.2023.103907
4. Moonen, S., Jansen, W., Liao, W., Rahmani, M. H., Ahar, A., Bey-Temsamani, A., Steckel, J., & Michiels, N. (2026). Synthetic Data for Data-Efficient Agricultural Computer Vision: Three Datasets and a Multi-Task Benchmark Across Real and Simulated Domains. *AgriEngineering, 8*(10), 414. https://doi.org/10.3390/agriengineering8100414
5. Hueller, J., Vecchio, M., & Antonelli, F. (2026). Designing effective synthetic datasets for fruit detection in agriculture. *Smart Agricultural Technology, 15*, 102605. https://doi.org/10.1016/j.atech.2026.102605
6. Mandava, R. K., Mittal, H., & Hemalatha, N. (2024). Identifying the maturity level of coconuts using deep learning algorithms. *Materials Today: Proceedings, 103*, 410–414. https://doi.org/10.1016/j.matpr.2023.09.071
7. Fu, Y., Zheng, H., Wang, Z., Huang, J., & Fu, W. (2025). Detection of multi-class coconut clusters for robotic picking under occlusion conditions. *International Journal of Agricultural and Biological Engineering, 18*(1), 267–278. https://doi.org/10.25165/j.ijabe.20251801.9031
8. Ushiroji, T., & Fujinaga, T. (2026). Automatic generation of synthetic data and object detection datasets in virtual environments based on tomato-harvesting robot vision. *Smart Agricultural Technology, 14*, article 101947. https://doi.org/10.1016/j.atech.2026.101947

**Reference note:** Bibliographic records, author lists, issue/article details, and DOI resolution require an independent item-by-item audit before submission. The list above preserves the Thai source and does not certify its metadata.

## Promotion-track record — 2 January 2027

This English document is a translation working draft based on the separate Thai promotion-track manuscript. No new experiment is claimed to have been performed by translating the document.

**Actions still required before submission:** inspect raw logs, source commit, artifact hashes, and denominators; conduct an independent clean-checkout reproduction; verify every reference and DOI; complete claim-to-evidence mapping; distinguish this work's contribution from the other two works; confirm authorship, roles, rights, and resource permissions; and confirm the applicable official promotion criteria.

**Status: ENGLISH TRANSLATION DRAFT 0.1 / HOLD FOR FINAL PROMOTION USE.**


## 7. Experimental design, preregistration, and protocol status
The integrated experiment followed the existing experiment matrix and Amendment 1.1, which specified validation-only OOD threshold selection before the fresh-seed campaign. The run used master seed 20261231, 300 scene families, 1,500 scenes, and family-disjoint partitions of 1,095/190/215 scenes. Threshold selection used known and unknown validation examples and balanced accuracy; the held-out test set was not used to select the threshold. This is an exploratory synthetic campaign, not a field or biological validation study.

## 8. Error and robustness analysis
Principal errors include 16/43 unknown records falsely accepted (0.372), high-illumination macro-F1 of 0.492, and reliance on an oracle simulator instance-mask ROI. Illumination/occlusion slices are descriptive subsets of the same held-out test set, not independent cohorts. Unknown errors and abstentions must remain in the reported denominators.

## 9. Scientific contributions and practical implications
The evidence supports a pipeline for a synthetic appearance-code benchmark, family-disjoint evaluation, and explicit selective/unknown reporting. It does not establish a new field-validated classifier or biological maturity model. Practical implications are limited to methods for constructing and auditing synthetic datasets; there is no evidence of real-orchard grading or harvest use.

## 10. Data availability statement
Prediction bundles and experiment outputs are retained in GitHub Actions artifact 18270791114, with the ZIP SHA-256 documented in the raw-artifact reanalysis report. Further distribution is subject to data, software, and contributor-rights review. No real-orchard dataset was used in this experiment.

## 11. Code availability statement
Source code and protocol are retained in repository branch `promotion/coconut-three-manuscripts-20270102`; experiment runners are under `research/three-volume/tools/`. Public-release status, licensing, and contributor permissions must be confirmed before external distribution.

## 12. Funding, conflict of interest, authorship, and AI-use disclosure
- **Funding:** [Complete from actual records; do not infer that no funding existed.]
- **Conflict of interest:** [All authors to confirm.]
- **Author contributions:** [Enter only actual roles, agreed proportions, evidence, and required certifications.]
- **AI-use disclosure:** Generative AI was used to assist drafting/editing and to support analysis/review within the workflow. Human authors must verify all methods, numbers, citations, and interpretations and remain responsible for the final manuscript. Adapt the statement to the applicable agency/journal policy.

## 13. Appendices and supplementary materials
A. Protocol matrix and Amendment 1.1; B. generator/renderer/label schema and family-split manifest; C. raw predictions, confusion matrices and family-cluster intervals; D. source/test/environment manifests and SHA-256 records; E. figures and nuisance-slice/error analysis; F. claim-to-evidence matrix. Each appendix is considered released only when its exact file, hash, and traceable source are included.


## Supplementary experiment: non-oracle RGB segmentation on the separate 2D renderer
To test object localization without supplying an instance mask to the predictor, an exploratory audit was conducted on a separate 800-image 2D render set using a diagonal Gaussian RGB pixel model and connected components. Masks were used only for supervised training/evaluation; inference received RGB only. The family-disjoint split was 635 train images/127 families, 85 validation/17 families, and 80 test/16 families. The likelihood-ratio threshold (8) and minimum component area (4 pixels) were selected on validation.

Held-out test results were object TP/FP/FN = 80/0/0; object precision/recall/F1 = 1.000/1.000/1.000; pixel IoU = 0.825, pixel precision = 0.825, recall = 1.000, and F1 = 0.904. Perfect object-level detection indicates that the 2D renderer's colours and shapes are too separable; it is not evidence of real-orchard detection capability. This is a supplementary audit of the separate 2D toy renderer only, must not be pooled with the primary 3D V1 results, and does not remove the oracle-ROI limitation in the primary 3D experiment. See `NON_ORACLE_2D_RENDER_AUDIT_20270102.md` and its reproducible script.


## Supplementary visual figure

![Supplementary Figure S1. Synthetic coconut appearance classes, simulator-grounded annotation, and input–prediction–ground-truth review. The illustrated fruit and annotations are procedural examples, not field images or newly measured experimental samples.](../three-volume/figures/promotion_paper1_appearance_visuals.svg)

*Supplementary Figure S1. Synthetic coconut appearance classes, simulator-grounded annotation, and input–prediction–ground-truth review. The illustrated fruit and annotations are procedural examples, not field images or newly measured experimental samples.*

Interpret this figure strictly as synthetic/simulated/conceptual illustration, not field photography or empirical experimental evidence.
