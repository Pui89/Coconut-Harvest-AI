# PUI89-PSP-C01 — Volume 1 — Full Manuscript Working Draft (English)

**Permanent Research ID:** `PUI89-PSP-C01`  
**Research series:** PUI89 Synthetic-Only Coconut Research (PSP)  

**Title:** Family-Disjoint Synthetic Benchmarking of Coconut Appearance-State Recognition with Open-Set Abstention  
**Document status:** Manuscript Draft D — evidence-locked working manuscript based on the current integrated synthetic pilot and current-head CI artifact. Results remain exploratory; independent reproduction and journal-specific review remain open. **Not approved for submission.**

## Abstract

**Background:** Synthetic imagery can provide deterministic labels for agricultural vision experiments, but simulator-internal performance must not be conflated with botanical truth or field validity. Open-set rejection and family-level separation are particularly important when images share scene-generation factors.

**Objective:** This study evaluates a reproducible, family-disjoint synthetic benchmark for four operational coconut-fruit visible-appearance codes, with explicit unknown handling and nuisance-stratified analysis.

**Methods:** A deterministic generator produced 300 scene families and 1,500 low-resolution point-splat scenes. The frozen family-disjoint partitions contained 1,095 training, 190 validation, and 215 test scenes, including 43 held-out test families (172 known and 43 unknown records). A 7-nearest-neighbour classifier with train-only standardization was evaluated using RGB-histogram, RGB-moment, and combined descriptors. Open-set thresholds were selected using known and unknown validation examples only. Uncertainty intervals were estimated by 500 family-cluster bootstrap replicates.

**Results:** RGB moments achieved the highest held-out macro-F1 with abstention penalty (0.575; 95% family-cluster interval 0.494–0.658), with known coverage 0.820 and accepted-known accuracy 0.638. Unknown rejection was 0.628, while unknown false acceptance remained 0.372 (16/43 unknown records). For RGB moments, macro-F1 declined from 0.682 in the low-illumination slice to 0.492 in the high-illumination slice. The pipeline uses simulator-provided instance masks as oracle regions of interest; it therefore does not evaluate end-to-end detection.

**Conclusions:** The results quantify limitations of the current synthetic benchmark rather than demonstrate a deployable coconut classifier. The present renderer, weak unknown rejection, illumination sensitivity, and oracle-ROI assumption preclude claims about botanical maturity, harvest readiness, natural-orchard performance, or sim-to-real transfer. The evidence supports a bounded simulator-internal pilot and identifies the experiments required before submission.

**Keywords:** coconut; agricultural computer vision; synthetic benchmark; family-disjoint evaluation; open-set recognition; abstention; illumination robustness; reproducibility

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

The reported seed-20261231 V1 benchmark uses the dependency-free `coconut_3d_scene` renderer followed by `render_nuisance`, not the legacy 2D orthographic renderer. The benchmark configuration uses an 80 × 60 raster and a pinhole camera with declared focal lengths and principal point. Coconut surfaces are represented by deterministic ellipsoid point samples, transformed by declared Euler rotations and projected into the camera frame. A z-buffer resolves visible samples and produces RGB, depth, and instance-ID arrays. The scene generator also supplies a simplified trunk and seven frond proxies. Each fruit receives a simulator appearance code and a per-object hue centre; known-class hue centres vary around their class priors, while unknown examples draw hue centres across the hue range. The V1 benchmark extracts features only from the simulator instance mask, so this mask is an oracle ROI upper bound.

The nuisance stage applies multiplicative illumination variation, a simple foreground-bar occlusion proxy, and low-amplitude texture perturbation. In the reported run, illumination level was sampled from 0.20–1.00, occlusion fraction from 0–0.24, and texture strength from 0.02–0.20. These factors create controlled simulator perturbations; they are not calibrated distributions of natural orchard lighting, foliage geometry, surface reflectance, or camera noise. The RGB output is a low-fidelity point-splat rendering, not photorealistic imagery. Although the renderer produces a pinhole-projected depth buffer, the V1 classifier uses RGB features and does not claim calibrated RGB-D performance.

The separate 64 × 64 2D orthographic renderer remains a legacy pipeline-integrity fixture and is not the image generator for the seed-20261231 V1 results reported here. Neither renderer establishes botanical truth or sim-to-real validity. The current 3D renderer is a controlled synthetic scene generator only; its geometric and appearance simplifications must remain explicit.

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

The fresh integrated rerun used seed 20261231 and generated 300 scene families (1,500 scenes). Family-disjoint partitions contained 1,095 training, 190 validation and 215 held-out test scenes, corresponding to 43 independent test families (172 known and 43 unknown records). The classifier remained 7-nearest-neighbours with train-only standardization. For each feature ablation, the open-set distance threshold was selected using both known and unknown validation examples by maximizing balanced accuracy; test labels were not used for threshold selection. Family-cluster intervals use 500 bootstrap replicates. Simulator instance masks define an oracle ROI upper bound, not an end-to-end detector.

**Table 1. Held-out appearance classification and open-set metrics by feature ablation.**

| Feature ablation | Known coverage | Accepted-known accuracy | Macro-F1 with abstention penalty (95% family CI) | Unknown rejection | Unknown false acceptance |
|---|---:|---:|---:|---:|---:|
| RGB histogram | 0.785 | 0.578 | 0.507 (0.436–0.584) | 0.651 | 0.349 |
| RGB moments | 0.820 | 0.638 | **0.575 (0.494–0.658)** | 0.628 | 0.372 |
| Combined | 0.785 | 0.622 | 0.545 (0.461–0.621) | 0.651 | 0.349 |

The class-prior reference accuracy was 0.25. RGB moments produced the highest macro-F1, but still falsely accepted 16 of 43 unknown test records (false-acceptance rate 0.372). Histogram and combined features rejected 28 of 43 unknown records (0.651 rejection), but their macro-F1 remained lower. Thus, validation-based calibration improved the protocol but did not make open-set recognition reliable.

For the best macro-F1 feature mode (RGB moments), descriptive nuisance slices gave macro-F1 0.682 under low illumination, 0.530 under mid illumination and 0.492 under high illumination. High- and low-occlusion slices achieved 0.593 and 0.541, respectively. These are overlapping descriptive slices of the same held-out set, not independent cohorts. The renderer still uses simplified illumination, texture and foreground-bar occlusion rather than calibrated natural orchard image formation.

![Figure 1. V1 macro-F1 and family-cluster intervals](../figures/v1_macro_f1_ci.svg)

*Figure 1. Macro-F1 with abstention penalty and 95% family-cluster intervals across 43 held-out scene families.*

### 3.1 Validation-only open-set threshold calibration

The threshold-selection procedure used validation-known and validation-unknown distances, maximizing balanced accuracy between known acceptance and unknown rejection. Validation results were: histogram threshold 1.331 (known acceptance 0.829, unknown rejection 0.711, balanced accuracy 0.770); moments threshold 0.619 (0.868, 0.684, 0.776); and combined threshold 1.577 (0.816, 0.711, 0.763). These calibration rates are not held-out test metrics. The held-out unknown false-acceptance rates above remain the decisive generalization check.

The current result supports a reproducible synthetic appearance benchmark prototype only. It does not validate botanical maturity, harvest readiness, natural orchard imagery, cultivar/season transfer, or field performance. The oracle ROI prevents an end-to-end detection claim, and the persistent unknown false acceptance plus illumination sensitivity keep this paper at **NO-GO for submission**.

## 4. Discussion

The fresh seed-20261231 rerun now contains 43 held-out families. RGB moments achieved macro-F1 0.575 (95% family-cluster interval 0.494–0.658), while unknown false acceptance remained 0.372. High-illumination macro-F1 for the best feature mode was 0.492. Validation-only use of known and unknown examples improved threshold selection, but did not eliminate false acceptance. Oracle ROI and simulator-defined labels remain substantial limitations; this is a benchmark-development result, not a validated appearance classifier.

The pilot demonstrates that the repository can generate a fixed number of low-resolution synthetic records, preserve simulator-native labels, and pass a manifest-integrity audit. It does not demonstrate that the image distribution is representative of coconut orchards. The perfect known-class score is therefore evidence of an under-challenging classification problem, not evidence of a highly capable classifier. In particular, a palette-coded renderer can make the class label nearly identical to a colour threshold; such a result cannot support claims about learned visual understanding.

The methodological value that remains worth testing is the combination of a versioned appearance-label contract, family-isolated data splits, explicit unknown handling, calibration reporting, and controlled nuisance-factor evaluation. This contribution must be compared with prior agricultural synthetic-data pipelines, including recent multi-task synthetic benchmarks. A novelty claim should be limited to the exact benchmark design and evidence actually established. The addition of Brier score, ECE, and risk–coverage metrics improves evaluation completeness but is not, by itself, a novel scientific contribution.

The 800-scene pilot has only 74 held-out known-class examples and 16 unknown examples. It is too small and too simple to support narrow confidence intervals or meaningful robustness conclusions. The 13/16 unknown rejection count also leaves three unknown examples accepted by the classifier; those errors require inspection and must not be hidden by reporting known-class accuracy alone. The test set must remain frozen while a materially richer renderer and baselines are developed.

Most importantly, the four labels are operational visual appearance codes. They are not independently validated botanical maturity classes. Without a permitted independent biological reference, the paper must not infer physiological maturity, internal quality, harvest readiness, yield, or real-orchard accuracy. Under the project's synthetic-only and no-human-annotation constraints, the defensible claim is limited to reproducibility and predictive behaviour within a declared simulator domain.

## 5. Limitations

The renderer is a 64×64 2D orthographic proxy with simplified palettes and frond-like lines. It does not provide realistic 3D coconut morphology, physically based materials, calibrated camera geometry, realistic foliage occlusion, or sensor noise. No empirical coconut appearance distribution or independent biological reference has been established. The pilot test set is small, and the perfect known-class score indicates that the current task is too easy. The new calibration evaluator is unit-tested but has not yet been used to report calibration metrics from a full held-out prediction set. No complete baseline comparison, scene-family bootstrap interval, stress-slice analysis, or independent clean-checkout reproduction of the full scientific experiment is available. These gaps prevent a results-complete journal submission.

## 6. Conclusion

The current evidence supports a reproducible synthetic benchmark prototype, not a validated agricultural vision benchmark. Across 43 held-out families, the best feature ablation achieved macro-F1 0.575, while unknown false acceptance remained 0.372 and high-illumination macro-F1 was 0.492. The oracle ROI and simplified renderer prevent end-to-end or field claims. A stronger contribution requires non-oracle detection baselines, richer morphology/texture/background variation, improved open-set rejection, frozen stress evaluation and independent reproduction.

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

- Latest verified GitHub Actions evidence: [Coconut Research CI run 52820934589](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52820934589) — successful on tested source commit `0c7dd505fb6a7ac3f5e90d6782855ea86c175853`; [evidence artifact 18270791114](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52820934589/artifacts/18270791114). The run completed 24 standard-library tests and 116 three-volume regression tests (140/140 total), plus fresh-seed integrated synthetic campaigns.
- The tested source commit completed 24 standard-library tool tests and 116 three-volume regression tests (140/140 passed), plus shared-data audit, 800-scene rendering audit, integrated V1/V2/V3 campaigns, dynamic-retreat, compound-fault and artifact-generation steps. All 12 PR workflow checks completed successfully.
- Numerical claims are limited to the declared synthetic pilot and logged denominators. CI success verifies tested software paths and recorded simulator runs; it does not establish external validity, biological truth, real-orchard performance or physical safety.
- Literature positioning is linked from the research README. The search is focused, not systematic/exhaustive, and not every reference has completed a final publisher/Crossref metadata audit.

**Submission remains NO-GO.** Remaining gates require new scientific evidence or author/journal decisions: volume-specific experiments, independent clean-checkout reproduction, complete provenance/licence/origin review, systematic literature screening, final reference audit, target-journal scope/ranking/fee/template checks, and author-confirmed declarations. Do not invent affiliations, funding, ethics approvals, ORCIDs or conflicts.
