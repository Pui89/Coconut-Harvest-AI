# PUI89 Full Research Article Standard (FRAS) — Version 1.0

**Applies to:** PUI89-PSP-C01, PUI89-PSP-C02, PUI89-PSP-C03 and future PUI89 original research manuscripts.  
**Purpose:** A common, journal-adaptable structure for a complete original research article.  
**Rule:** The target journal's current author instructions take precedence over this house standard. This standard defines minimum scientific content, not a guarantee of Q1 acceptance.

## 1. Front matter

1. Full title: specific, searchable, and consistent with the actual study.
2. Author names and order: author-approved only; do not invent authors.
3. Affiliations: verified institutional affiliations only. Do not imply PUI89 is a registered company or an academic institution.
4. Corresponding author and contact: include only when approved and required by the journal; do not publish private contact data in public drafts.
5. Abstract: structured or unstructured according to journal rules. It should state background/problem, objective, methods, actual results with quantitative evidence, and bounded conclusion. Do not place planned results in the Results sentence.
6. Keywords: normally 4–8, adjusted to journal limits.
7. Optional graphical abstract/highlights: only if required by the target journal and supported by evidence.

## 2. Main text — default IMRaD-plus structure

### 1. Introduction
- Context and importance of the problem.
- Specific problem statement and scope.
- Why the problem matters scientifically and practically.
- Research questions and/or hypotheses.
- Objectives.
- Contributions, stated narrowly and supported by evidence.
- Brief article organization only if useful.

### 2. Literature Review / Related Work
- Search sources, databases, search dates, search strings, inclusion/exclusion criteria when a systematic or structured review is claimed.
- Relevant theories, methods, datasets, benchmarks and competing approaches.
- Critical comparison, not a sequence of paper summaries.
- Verified bibliographic metadata and claim-to-citation mapping.
- Explicit distinction between established knowledge and the proposed contribution.
- If the target journal expects a combined Introduction, this section may be integrated there without losing its content.

### 3. Research Gap, Objectives and Contributions
- A gap register linked to verified prior work.
- Research questions and testable hypotheses.
- Primary and secondary objectives.
- Explicit contribution claims and evidence needed for each claim.
- Do not use “first”, “novel”, “state of the art” or superiority claims without a defensible literature comparison.

### 4. Materials and Methods
Describe enough detail for an independent researcher to reproduce the work.

#### 4.1 Study design and scope
- Study type, experimental unit, scope, assumptions and exclusions.
- Synthetic-only / real-data boundary and evidence level.

#### 4.2 Materials, equipment and hardware
- Equipment name, manufacturer/model, part number and relevant specification.
- Sensor type, resolution, calibration, operating range and mounting geometry where applicable.
- Physical equipment actually used versus proposed/future equipment must be separated.
- If no physical equipment was used, state that the study was computational/simulation-only.

#### 4.3 Computer and execution environment
- CPU, RAM, GPU (model and VRAM), storage, OS and architecture.
- Cloud/local execution and resource limits.
- Report the environment actually used for each experiment; do not substitute the founder's available laptop specification for an unverified CI runner or a machine that did not run the experiment.

#### 4.4 Software, libraries and versions
- Operating system, language/runtime, framework/library versions, simulator/renderer versions, compiler/driver where relevant.
- Exact configuration files, command lines and dependency lock/manifest.
- State which packages were actually used in each experiment; distinguish installed, available, planned and used.

#### 4.5 Dataset and provenance
- Source, rights/licence, origin/control review, dataset version, record counts, class distribution, schema, hashes and known exclusions.
- Split unit and leakage prevention.
- For synthetic data, generator, seed, scene-family definition, nuisance parameters and generation procedure.

#### 4.6 Ground truth and label validity
- Exact source of truth (e.g., simulator scene graph/state), label-generation rules and version.
- Coordinate frames, units, transforms, tolerances and invalid/unknown semantics.
- Automated consistency checks between scene state, rendered output and labels.
- State explicitly what simulator truth does not establish (e.g., biological maturity or field truth).

#### 4.7 Model, algorithm and implementation
- Architecture/algorithm, inputs/outputs, preprocessing, parameters and decision thresholds.
- Training/validation/test protocol and model-selection boundary.
- Baselines, ablations and rationale.

#### 4.8 Experimental setup and procedure
- Factors, levels, controls, seeds, repetitions, sample-size rationale and stopping rules.
- Exact run commands/configurations and protocol deviations.
- Pre-registration or protocol freeze when applicable.

#### 4.9 Evaluation metrics
- Metric definitions, units, aggregation method and edge-case handling.
- Primary endpoint distinguished from secondary/exploratory metrics.
- Threshold selection must use validation data, not test data.

#### 4.10 Statistical analysis
- Statistical tests, assumptions, effect sizes, confidence intervals, multiplicity handling and missing-data treatment.
- Resampling unit must match the independent experimental unit (e.g., scene family rather than correlated images).
- Report seeds/repetitions and uncertainty; do not imply independent samples where observations are clustered.

#### 4.11 Reproducibility and quality controls
- Code/version/commit, deterministic settings, random seeds, environment, data/code availability and audit logs.
- Leakage, provenance, integrity and failure-mode checks.
- Record deviations and unresolved risks.

### 5. Results
- Report actual outcomes only, aligned to objectives and predeclared metrics.
- Participant/sample/scene flow and exclusions where applicable.
- Descriptive statistics, primary and secondary metrics, uncertainty intervals and statistical results.
- Baseline and ablation comparisons.
- Error analysis, robustness/stress slices, failures and negative results.
- Distinguish confirmatory, exploratory, post-hoc and smoke-test results.
- Every table/figure must be cited in text; every reported number must trace to a run, dataset, script or analysis artifact.
- If an experiment was not run, write NOT RUN; do not fill the section with expected outcomes.

### 6. Figures, tables and visual evidence
For each figure/table:
- Unique number, informative title/caption, units, legend, sample size and uncertainty definition.
- Source/run ID, generation script and artifact path recorded in the evidence register.
- Axes, scales, colour maps and abbreviations readable and not misleading.
- Representative synthetic examples must be identified as synthetic; diagrams must not be presented as experimental results.
- Include where relevant: study/workflow diagram, simulator/data examples, hardware/sensor setup, model/system architecture, confusion matrix, calibration/reliability plot, performance/uncertainty plots, qualitative error cases, ablation and safety/fault outcomes.
- Do not create illustrative numbers or synthetic-looking plots that could be mistaken for observed results.

### 7. Discussion
- Principal findings, interpreted against each research question/objective.
- Explanation of mechanisms and unexpected outcomes.
- Comparison with verified prior work and differences in datasets/protocols.
- Scientific and practical implications within the tested scope.
- Threats to validity: construct, internal, external and statistical.
- Explain why results do or do not support each hypothesis.
- No new unreported results and no claims beyond the evidence.

### 8. Limitations
- Simulator fidelity and domain boundary.
- Data coverage, sampling, leakage and label validity.
- Model, sensor, geometry, compute and statistical limitations.
- Oracle inputs, assumptions, calibration and untested operating conditions.
- Reproducibility and independent validation gaps.
- Physical/field validation status.

### 9. Conclusion and Future Work
- Direct answer to the research question.
- Main supported findings and contribution.
- Explicit non-claims and boundary of applicability.
- Next experiments needed to close limitations; separate planned work from completed work.

## 3. Back matter / declarations

Include the following in the form required by the journal:
1. Acknowledgements.
2. Funding statement (including “no external funding” only if verified).
3. Author contributions (approved by all authors; use CRediT taxonomy if requested).
4. Conflict of interest / competing interests.
5. Ethics approval and consent statement, or reason not applicable where appropriate.
6. Data availability statement.
7. Code availability statement.
8. Materials/equipment availability where relevant.
9. Generative AI use disclosure where required by the journal.
10. References: complete, verified, consistently formatted, and cited in text.
11. Supplementary materials: protocols, schemas, extended tables/figures, configuration, code, logs and data dictionaries.

## 4. PUI89 synthetic-only research controls

- Synthetic-only policy: no human annotation, manual label correction or pseudo-labels as ground truth.
- Simulator-native labels are valid only for the declared simulator state and tested rendering pipeline; they are not automatically biological or field ground truth.
- Do not claim sim-to-real transfer without a separately approved validation design and evidence.
- Distinguish detection, localization, geometric reachability, planning and safety assurance; one metric cannot stand in for another.
- A generic robot fixture is not the product robot. If product geometry is incomplete, reachability is UNKNOWN.
- Oracle future occupancy, oracle masks or other privileged inputs must be declared; results using them cannot be presented as deployable perception.
- Physical safety, certification and field performance remain NOT VERIFIED until independently tested with the relevant physical system.
- Respect zero-cost/free-only and data/dependency provenance policies.

## 5. Mandatory evidence status vocabulary

Use exactly one status per requirement:
- **COMPLETE** — content exists and its supporting evidence has been checked.
- **DRAFT** — content exists but requires scientific/editorial revision.
- **NOT RUN** — the experiment or procedure has not been executed.
- **NOT VERIFIED** — a claim, source, version, licence, configuration or result lacks sufficient verification.
- **NOT APPLICABLE** — genuinely irrelevant, with a brief reason.

Do not mark a section COMPLETE merely because a heading exists. Separate document completeness from scientific validity and submission readiness.

## 6. Journal adaptation gate

Before submission, select a specific journal and verify its current scope, article type, word/figure/table limits, reference style, mandatory declarations, data policy, AI policy, ethics requirements, fees/APC and waiver terms. Never assume a journal is free or Q1 based on an old ranking. Submission is blocked until author approval, verified references, complete evidence, reproducibility review, and journal-specific compliance are complete.
