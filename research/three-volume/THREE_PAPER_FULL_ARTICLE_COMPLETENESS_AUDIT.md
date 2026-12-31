# PUI89 Three-Paper Full Article Completeness Audit

**Standard:** [PUI89 Full Research Article Standard (FRAS) v1.0](PUI89_FULL_RESEARCH_ARTICLE_STANDARD.md)  
**Scope:** PUI89-PSP-C01 / C02 / C03, English and Thai working manuscripts.  
**Audit basis:** Heading-level inspection of the six manuscript files on the source branch at the time this audit was prepared. This is a structural documentation audit, not a full-text scientific peer review.

## 1. Structural audit

| Required component | C01 EN | C01 TH | C02 EN | C02 TH | C03 EN | C03 TH |
|---|---|---|---|---|---|---|
| Title / identity | DRAFT | DRAFT | DRAFT | DRAFT | DRAFT | DRAFT |
| Abstract | DRAFT | DRAFT | DRAFT | DRAFT | DRAFT | DRAFT |
| Keywords | NOT VERIFIED | NOT VERIFIED | NOT VERIFIED | NOT VERIFIED | NOT VERIFIED | NOT VERIFIED |
| Introduction / problem | DRAFT | DRAFT | DRAFT | DRAFT | DRAFT | DRAFT |
| Related work / literature | DRAFT | DRAFT | DRAFT | DRAFT | DRAFT | DRAFT |
| Research gap / novelty boundaries | DRAFT | DRAFT | DRAFT | DRAFT | DRAFT | DRAFT |
| Objectives / questions / hypotheses | DRAFT | DRAFT | DRAFT | DRAFT | DRAFT | DRAFT |
| Materials and Methods | DRAFT | DRAFT | DRAFT | DRAFT | DRAFT | DRAFT |
| Equipment / hardware actually used | NOT VERIFIED | NOT VERIFIED | NOT VERIFIED | NOT VERIFIED | NOT VERIFIED | NOT VERIFIED |
| Computer / execution environment | NOT VERIFIED | NOT VERIFIED | NOT VERIFIED | NOT VERIFIED | NOT VERIFIED | NOT VERIFIED |
| Software / versions actually used | NOT VERIFIED | NOT VERIFIED | NOT VERIFIED | NOT VERIFIED | NOT VERIFIED | NOT VERIFIED |
| Dataset / provenance / rights | NOT VERIFIED | NOT VERIFIED | NOT VERIFIED | NOT VERIFIED | NOT VERIFIED | NOT VERIFIED |
| Ground-truth validity / label rules | DRAFT | DRAFT | DRAFT | DRAFT | DRAFT | DRAFT |
| Experimental design / procedure | DRAFT | DRAFT | DRAFT | DRAFT | DRAFT | DRAFT |
| Evaluation metrics | DRAFT | DRAFT | DRAFT | DRAFT | DRAFT | DRAFT |
| Statistical analysis | DRAFT | DRAFT | DRAFT | DRAFT | DRAFT | DRAFT |
| Results | DRAFT | DRAFT | DRAFT | DRAFT | DRAFT | DRAFT |
| Figures / tables and traceability | NOT VERIFIED | NOT VERIFIED | NOT VERIFIED | NOT VERIFIED | NOT VERIFIED | NOT VERIFIED |
| Discussion | DRAFT | DRAFT | DRAFT | DRAFT | DRAFT | DRAFT |
| Limitations | DRAFT | DRAFT | DRAFT | DRAFT | DRAFT | DRAFT |
| Conclusion / future work | DRAFT | DRAFT | DRAFT | DRAFT | DRAFT | DRAFT |
| Declarations | DRAFT | DRAFT | DRAFT | DRAFT | DRAFT | DRAFT |
| References / citation audit | NOT VERIFIED | NOT VERIFIED | NOT VERIFIED | NOT VERIFIED | NOT VERIFIED | NOT VERIFIED |
| Supplementary materials | NOT VERIFIED | NOT VERIFIED | NOT VERIFIED | NOT VERIFIED | NOT VERIFIED | NOT VERIFIED |

**Interpretation:** The six manuscripts already contain the main IMRaD sections, results/discussion/limitations/conclusion and a declarations/references area. The heading audit does not establish that the content is complete, accurate or journal compliant. Equipment, exact execution computer, exact software versions, figure/table traceability, reference verification and supplementary package require explicit evidence-level review.

## 2. Per-paper scientific evidence gates

### C01 — Family-Disjoint Synthetic Benchmarking of Coconut Appearance-State Recognition with Open-Set Abstention
- The non-oracle RGB-D detector and the oracle-ROI appearance classifier must be reported as separate components.
- Hue/morphology interventions, ablations, unknown false-acceptance and abstention must be evaluated on five frozen seeds.
- Simulator appearance codes are not botanical maturity labels.
- Physical/field validation is **NOT APPLICABLE to this software-only paper and is not claimed**.

### C02 — Family-Disjoint Stress Evaluation of Depth-Only Coconut-Bunch Localization and Pinhole Uncertainty in Synthetic Orchard Scenes
- Report depth-only and non-oracle RGB-D proposal quality, exact TP/FP/FN, matching tolerance, missed targets and candidate burden.
- Verify camera coordinate frame, units, transform conventions, simulator assumptions and family-disjoint train/validation/test splits.
- Confirmatory uncertainty must follow protocol v1.4: training-only bias estimation, validation-family maximum nonconformity scores, finite-sample family split-conformal thresholds, and missed targets/families counted as uncovered.
- Mechanical reachability, product CAD, actuator geometry, sensor procurement and physical sensor calibration are **OUT OF SCOPE**, not missing engineering deliverables.

### C03 — Scenario-Based Fail-Closed Dynamic-Hazard Verification and Recovery Planning for Robotic Coconut Harvesting in Synthetic Orchard Environments
- Declare predictor inputs, motion assumptions, boundary conditions, oracle future occupancy and all privileged information.
- Compare static, non-oracle and oracle planners on matched scenarios and multiple frozen seeds.
- Distinguish sampled/interval-bounded software collision checks from continuous physical collision proof.
- Report STOP_HOLD outcomes, false-safe analysis, recovery availability and command suppression.
- Physical robot safety, certification, standards conformity and field reliability are **NOT CLAIMED**.

## 3. Required next actions

1. Complete an evidence-backed execution-environment and software-version inventory for every experiment/run; do not infer from the founder's laptop or GitHub runner defaults.
2. Map every figure and table to source data, generating script, run ID, commit and artifact checksum.
3. Finish reference metadata and in-text citation verification.
4. Audit author declarations and author-approved contributions.
5. Verify synthetic data/source-asset rights, dependency licences, provenance and reproducibility package.
6. Conduct full-text scientific review and journal-specific formatting only after the evidence register is complete.

## 4. Release decision

**Document structure:** present in working-draft form.  
**Evidence completeness:** open.  
**Independent reproduction:** NOT VERIFIED.  
**Physical validation:** NOT RUN / NOT VERIFIED as applicable.  
**Journal submission:** **NO-GO**.

This audit intentionally does not convert missing evidence into prose or fabricate equipment, software versions, figures, results, citations, author statements or funding declarations.

## 5. Manuscript expansion implementation — 2026-12-31

All six working manuscripts (C01/C02/C03, English and Thai) were expanded in the documentation branch. Each now includes explicit subsections covering:
- Equipment, computing environment, and software actually used.
- Dataset provenance and data management.
- Run-level reproducibility records and evidence traceability.
- Statistical reporting and family-level unit of analysis.
- Figure/table evidence register and verification requirements.
- Supplementary-materials inventory.
- Topic-specific interpretation and claim boundaries.

**Static readback verification:** all six files were fetched again from the branch. Each contains the six required new subsection headings, a topic-specific evidence interpretation, and its existing Abstract, Results, Discussion, Limitations, Conclusion, Declarations and References sections. This confirms document structure/readback only; it is not a scientific peer review, citation audit, figure-file verification, or runtime test.

**Important unresolved fields were deliberately not fabricated:**
- Actual per-run CPU/RAM/GPU and exact runner image: **NOT VERIFIED** until the corresponding environment reports are attached and mapped to run IDs.
- Exact package/software versions and licence/provenance inventory: **NOT VERIFIED** until the per-run lock/manifest is reconciled.
- Physical robot, camera and field instrumentation: **NOT APPLICABLE** to the scoped software-only campaigns; no physical validation is claimed.
- Figures: Markdown references exist in the manuscripts, but the actual SVG paths, generation scripts, raw-output lineage and checksums still require verification.
- Supplementary materials: the list is a required package specification, not a claim that every item is already attached.
- Funding, author order/contributions, affiliation, corresponding-author details, ethics declarations and AI-use disclosure require author confirmation and journal-specific review.

**Current document status:** expanded full working drafts, not submission-ready manuscripts. **Journal submission remains NO-GO.**


## 6. Expanded scientific specification implementation — 2026-12-31

A topic-specific scientific expansion was inserted into all six language manuscripts (C01/C02/C03, English and Thai), before Declarations. The additions formalize the construct/estimand, data or system contracts, experimental controls, denominator discipline, interpretation of current pilot evidence, threats to validity, and gates for stronger claims. The additions are methodological and interpretive text; they do not create new experimental results or close any evidence gate.

| Manuscript | Added scientific specification | Evidence boundary |
|---|---|---|
| C01 English/Thai | Operational appearance-code construct; family-level estimand; shortcut diagnostics; split/model protocol; robustness experiments; pilot denominator interpretation | No botanical maturity or field-validity claim |
| C02 English/Thai | Software localization estimand; camera-frame contract; baseline fairness; train-only bias and family split-conformal uncertainty | No physical reachability or sensor-calibration claim |
| C03 English/Thai | Safety system boundary; hazard/state definitions; planner-supervisor contract; fault campaign; trajectory/retreat verification; outcome taxonomy | Synthetic software evidence only; no physical safety or certification claim |

Static readback verified the added section exists in all six files, appears before Declarations, and each manuscript remains readable from the target branch. This is a document-structure/readback check only. It is not a scientific peer review, citation verification, runtime experiment, independent reproduction, or journal-readiness approval. Journal submission remains NO-GO pending the evidence gates already listed in this audit.

## 7. International journal full-text review — 2026-12-31

The three English manuscripts were restructured as journal-neutral full-text working papers. Each now has a structured abstract, research questions/objectives, related-work positioning, experiment-specific Materials and Methods, evidence-backed Results, Discussion, Limitations, Conclusion, Declarations and References. The 2.9–2.14 equipment/environment, provenance, reproducibility, statistics, figure register and supplement sections were moved into the Methods sequence. Internal revision logs and editorial checklists were removed from the article body.

Static readback confirms the section hierarchy and that each manuscript's Results, Discussion, Limitations, Conclusion, Declarations and References remain present. Six linked SVG files exist in the repository and were read back as SVG documents with title metadata. The raw-output-to-figure lineage and cryptographic checksums remain NOT VERIFIED.

The English manuscripts are journal-neutral and not submission-ready. The Thai companion manuscripts remain working drafts and require harmonization with the latest English versions. Author names, affiliations, ORCIDs, corresponding author, author order, funding, conflicts, ethics and journal-specific AI-use declarations remain subject to author confirmation. See [International Journal Submission Gap Register](INTERNATIONAL_JOURNAL_SUBMISSION_GAP_REGISTER.md) for the per-paper gates.


## 8. Software-only research scope clarification — 2027-01-01

The three-paper portfolio is a software research and development program conducted within the user's information-technology/software capability scope, not a mechanical engineering or factory-development program. The evidence target is algorithm design, software implementation, synthetic data/simulation, reproducible experiments, statistical evaluation, source/test integrity and documented limitations.

- C01: image-based appearance-code classification, open-set abstention and non-oracle detection software.
- C02: depth/RGB-D processing, 3D localization, uncertainty estimation and software-level geometric feasibility analysis.
- C03: dynamic-hazard prediction, software planning, collision-screening algorithms, supervisory state logic and recovery simulation.

No physical robot, mechanical product geometry, factory process, hardware integration, field deployment or safety certification is claimed. Hardware/COO/procurement/physical tests are not blockers for the scoped software-only papers. Where sensor properties or robot geometry are simulated, they must be labelled as assumptions and the conclusions limited to those assumptions. Software correctness, statistical validity, fair baselines, independent-family testing, leakage controls, uncertainty calibration and reproducibility remain mandatory gates. This scope clarification does not waive the need for credible algorithmic results or independent scientific review.
