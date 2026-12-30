# International Journal Submission Gap Register — PUI89-PSP-C01/C02/C03

**Review date:** 2026-12-31  
**Branch:** `docs/full-research-article-standard-20261231`  
**Latest code/documentation commit at this register:** `9b2bd11b83af2857b46f5d144dc4e60cae95dcfd`  
**Decision:** <strong>NO-GO FOR JOURNAL SUBMISSION</strong> for all three papers.

The three English manuscripts are full-text, journal-neutral working papers with Thai companion drafts. They are not formatted for a selected journal. Current synthetic evidence is stronger than the previous pilot, but key scientific, provenance, authorship, reference and publication gates remain open.

## 1. Manuscript inventory

| ID | Journal-neutral title | English / Thai draft | Current scientific status |
|---|---|---|---|
| PUI89-PSP-C01 | Family-Disjoint Synthetic Benchmarking of Coconut Appearance-State Recognition with Open-Set Abstention | [EN](manuscripts/VOLUME_1_MANUSCRIPT_EN.md) / [TH](manuscripts/VOLUME_1_MANUSCRIPT_TH.md) | Palette-shortcut sensitivity established; robust appearance recognition NOT established |
| PUI89-PSP-C02 | Family-Disjoint Stress Evaluation of Depth-Only Coconut-Bunch Localization and Pinhole Uncertainty in Synthetic Orchard Scenes | [EN](manuscripts/VOLUME_2_MANUSCRIPT_EN.md) / [TH](manuscripts/VOLUME_2_MANUSCRIPT_TH.md) | Multi-seed synthetic stress evaluation; low precision and raw depth uncertainty remain |
| PUI89-PSP-C03 | Scenario-Based Fail-Closed Dynamic-Hazard Verification and Recovery Planning for Robotic Coconut Harvesting in Synthetic Orchard Environments | [EN](manuscripts/VOLUME_3_MANUSCRIPT_EN.md) / [TH](manuscripts/VOLUME_3_MANUSCRIPT_TH.md) | Oracle/non-oracle planning gap and bounded planar screening documented; no physical safety evidence |

## 2. Updated paper-specific evidence

### C01 — appearance-state recognition

- Primary seed 20261231: 300 families / 1,500 scenes; 43 held-out test families.
- Two additional paired seeds: 180 families each; 29 and 26 held-out test families.
- Histogram macro-F1 with class-correlated hue: 0.507, 0.619 and 0.663.
- Histogram macro-F1 with label-independent hue: 0.140, 0.209 and 0.247.
- Paired family-cluster 95% intervals for the macro-F1 difference: 0.270–0.466, 0.285–0.523 and 0.303–0.526; all exclude zero.
- Primary-seed feature ablation: RGB moments 0.575, histogram 0.507, combined 0.545.
- The result is evidence of a strong class-correlated hue shortcut, not robust visual understanding.

**Still open:** richer and label-independent morphology/texture generation; broader unknown composition; non-oracle target proposal/detection; new confirmatory protocol after renderer redesign; independent third-party reproduction; biological or real-orchard validation if claims ever extend beyond the synthetic-only scope.

### C02 — depth-only localization and uncertainty

- Nominal and stress: 99 held-out families each across three seeds.
- Intermediate: 70 held-out families across two seeds.
- Pooled nominal: precision 0.260 (95% CI 0.243–0.278), recall 0.851, F1 0.399 (0.375–0.422); 472 false proposals.
- Pooled intermediate: precision 0.195 (0.177–0.213), recall 0.849, F1 0.317 (0.291–0.343); 488 false proposals.
- Pooled stress: precision 0.157 (0.145–0.170), recall 0.887, F1 0.267 (0.249–0.286); 926 false proposals.
- Raw marginal z-axis 95% coverage: 0.006 nominal, 0 intermediate, 0.017 stress.
- Validation-only axis-wise correction improves marginal coverage but does not establish joint 3D calibration.
- Product-specific reachability was not computed and remains **UNKNOWN**.

**Still open:** proposal selectivity and operational target association; sensor-specification-grounded noise/calibration; joint 3D uncertainty; range/occlusion/calibration stress beyond current conditions; frozen product robot geometry and independently validated reachability checker.

### C03 — planning, collision screening and fault recovery

- Static A*: 74/200 dynamic-grid collisions (37%).
- Oracle time-expanded A*: 0/200 only when supplied exact future occupancy.
- Non-oracle constant-velocity predictor: 148/400 collisions (37%), identical to static A*; oracle comparator 0/400. Mean forecast error 2.147 cells.
- Adaptive interval-bounded planar two-link screening: 480 cases; 298 COLLISION, 182 CERTIFIED_CLEAR, 0 UNCERTAIN_STOP and zero false-certified-clear outcomes against a separate 1,000-step dense numerical reference.
- Generic-arm retreat: 500 cases; 252 accepted, 248 STOP_HOLD, 75 conservative stops, zero false-safe against a sampled reference.
- Compound-fault supervisor: 500 scenarios / 1,400 injected fault events; 500/500 STOP_HOLD, zero false-safe and no actuator commands.

**Still open:** a calibrated predictor with uncertainty bounds and matched-information baselines; product-specific 3D CAD geometry; continuous swept-volume proof for the actual robot; validated sensor/actuator/stopping-distance/base-stability models; independent safety engineering review; physical validation. No risk-reduction, functional-safety, ISO-conformity or field-reliability claim is permitted.

## 3. Cross-cutting publication gates

| Gate | Status | Evidence / remaining action |
|---|---|---|
| Full-text English and Thai manuscripts | <badge color="success">PARTIAL PASS</badge> | Six full-text drafts revised; still require final editorial and journal-style review |
| Software regression and synthetic CI | <badge color="warning">RUN PENDING</badge> | Latest run [52828322332](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52828322332) was in progress at last check; record final conclusion before claiming PASS |
| Fresh-runner clean-checkout replay | <badge color="warning">RUN PENDING</badge> | Previous failure was a workflow cleanliness check that counted generated report files; guard corrected to inspect tracked source only |
| Independent third-party reproduction | <badge color="danger">NOT PASS</badge> | No independent researcher or independently controlled environment has reproduced the results |
| C01/C02/C03 scientific adequacy | <badge color="warning">PARTIAL</badge> | Additional experiments completed, but each paper still has the specific scientific gaps listed above |
| Figure raw-output lineage and SHA-256 | <badge color="danger">HOLD</badge> | Six SVGs exist; deterministic source-to-SVG generation/checksum chain is not yet closed; see [figure register](FIGURE_LINEAGE_AND_CHECKSUM_REGISTER_20261231.md) |
| Data/dependency provenance | <badge color="warning">PARTIAL</badge> | Synthetic data lineage and standard-library campaign imports documented; repo-wide dependencies, SBOM, runner inventory, artifact licence and origin/control audit remain open; see [provenance register](RESEARCH_DATA_DEPENDENCY_PROVENANCE_REGISTER_20261231.md) |
| Licence / dataset and figure rights | <badge color="danger">HOLD</badge> | Repository MIT file identified; separate generated dataset/figure rights and author ownership declarations not confirmed |
| COO / ownership / control | <badge color="danger">HOLD</badge> | No hardware is used in these papers; repository-wide software/transitive runner origin-control review is incomplete under ZCOR-6 |
| DOI and reference audit | <badge color="warning">PARTIAL</badge> | 26 DOI/title records had targeted spot-checks; full publisher/Crossref metadata, citation-to-reference coverage and final bibliography sign-off remain open; see [reference audit](REFERENCE_AUDIT_LOG.md) |
| Author declarations | <badge color="danger">HOLD</badge> | Author names/order, affiliations, ORCIDs, corresponding author, funding, conflicts, ethics and AI-use declarations require author confirmation |
| Journal selection and fee route | <badge color="danger">NOT STARTED</badge> | No journal selected; verify current scope, article type, indexing/category/year and a no-mandatory-fee subscription route consistent with PUI89 zero-cost policy |
| Journal-specific submission package | <badge color="danger">NOT STARTED</badge> | Formatting, cover letters, highlights, supplementary files and submission checklists depend on journal selection |

## 4. Submission decision

**NO-GO for all three papers.** Passing software tests and synthetic campaigns does not equal scientific validation or journal readiness. Do not submit until the relevant scientific experiments, independent reproduction, figure lineage, provenance/licence review, references, author declarations and journal-specific requirements are closed with evidence.

No journal acceptance, Q1 readiness, field performance, botanical maturity accuracy, physical safety or standards compliance is claimed.
