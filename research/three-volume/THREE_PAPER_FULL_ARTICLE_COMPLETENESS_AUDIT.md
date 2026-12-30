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

### C01 — Appearance-state recognition
- Simulator appearance codes must not be described as botanical maturity labels.
- Report actual generator/renderer versions, image and scene-family counts, split manifest, baseline configurations and test run IDs.
- Explicitly disclose simulator instance-mask/oracle ROI use and renderer fidelity limitations.
- Track open-set rejection, illumination sensitivity, calibration and family-level uncertainty.
- Physical/field and biological validation: **NOT VERIFIED**.

### C02 — 3D localization and reachability
- Separate localization accuracy, uncertainty calibration and robot-specific reachability.
- Report coordinate frames, units, camera intrinsics/noise/dropout and scene-truth extraction.
- A generic arm fixture is not the coconut harvesting product; product-specific reachability remains **UNKNOWN** until complete robot geometry, joint limits, tool, payload, stabilizer, collision and clearance constraints are verified.
- Disclose oracle masks or privileged inputs in each relevant result.
- Physical/field validation: **NOT RUN**.

### C03 — Safety and recovery
- Declare hazard prediction inputs, oracle future occupancy and all privileged information.
- Distinguish sampled trajectory checks from continuous-time collision proof.
- Report fail-closed/STOP_HOLD outcomes, false-safe analysis, recovery availability and command suppression.
- A simulation result is not a safety certification or proof of physical robot safety.
- Physical/field validation: **NOT RUN**.

## 3. Required next actions

1. Complete an evidence-backed equipment, computer and software inventory separately for every experiment/run; do not infer from the founder's laptop or GitHub runner defaults.
2. Map every figure and table to source data, generating script, run ID, commit and artifact checksum.
3. Finish reference metadata and in-text citation verification.
4. Audit all declarations and author-approved contributions.
5. Verify dataset/source rights, dependency provenance and reproducibility package.
6. Conduct full-text scientific review and journal-specific formatting only after the evidence register is complete.

## 4. Release decision

**Document structure:** present in working-draft form.  
**Evidence completeness:** open.  
**Independent reproduction:** NOT VERIFIED.  
**Physical validation:** NOT RUN / NOT VERIFIED as applicable.  
**Journal submission:** **NO-GO**.

This audit intentionally does not convert missing evidence into prose or fabricate equipment, software versions, figures, results, citations, author statements or funding declarations.
