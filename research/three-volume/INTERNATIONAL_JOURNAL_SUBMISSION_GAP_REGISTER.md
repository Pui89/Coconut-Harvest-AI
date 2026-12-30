# International Journal Submission Gap Register — PUI89-PSP-C01/C02/C03

**Review date:** 2026-12-31

**Latest CI evidence:** [Run 52816427360 — SUCCESS](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52816427360); [evidence artifact 18266864739](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52816427360/artifacts/18266864739). See [Reproducibility CI and Statistical Audit](REPRODUCIBILITY_CI_AND_STATISTICAL_AUDIT_20261231.md).  
**Branch:** `docs/full-research-article-standard-20261231`  
**Purpose:** Control the transition from evidence-bounded English full-text manuscripts to journal-specific submission packages.  
**Decision:** **NO-GO FOR SUBMISSION** for all three papers at this review.

## 1. English manuscript inventory

| ID | Journal-neutral title | English draft | Approx. words | Evidence level |
|---|---|---|---:|---|
| PUI89-PSP-C01 | Family-Disjoint Synthetic Benchmarking of Coconut Appearance-State Recognition with Open-Set Abstention | [VOLUME_1_MANUSCRIPT_EN.md](manuscripts/VOLUME_1_MANUSCRIPT_EN.md) | 4,635 | Exploratory synthetic classification benchmark |
| PUI89-PSP-C02 | Family-Disjoint Stress Evaluation of Depth-Only Coconut-Bunch Localization and Pinhole Uncertainty in Synthetic Orchard Scenes | [VOLUME_2_MANUSCRIPT_EN.md](manuscripts/VOLUME_2_MANUSCRIPT_EN.md) | 4,710 | Exploratory synthetic localization stress/failure analysis |
| PUI89-PSP-C03 | Scenario-Based Fail-Closed Dynamic-Hazard Verification and Recovery Planning for Robotic Coconut Harvesting in Synthetic Orchard Environments | [VOLUME_3_MANUSCRIPT_EN.md](manuscripts/VOLUME_3_MANUSCRIPT_EN.md) | 4,816 | Exploratory synthetic software-verification campaigns |

These are full-text, journal-neutral original-research working manuscripts. They are not formatted for a selected journal, and the word counts do not include all journal-specific front matter, references or supplementary material. Author names, affiliations, ORCIDs and corresponding-author details remain placeholders pending author confirmation.

## 2. Paper-specific scientific gates

### C01 — Appearance-state classification

**Evidence already reported**
- 300 scene families / 1,500 scenes; family-disjoint split 1,060 / 215 / 225; latest CI histogram macro-F1 0.606 (500-resample 95% family interval 0.554–0.647).
- 45 held-out test families; 180 known and 45 unknown records.
- RGB-histogram 7-NN: macro-F1 0.606 (post-hoc 10,000-family-bootstrap 95% interval 0.551–0.654), known coverage 0.889, accepted-known accuracy 0.644.
- Unknown rejection 0.556; false acceptance 0.444.
- Histogram macro-F1 0.748 in low illumination and 0.497 in high illumination.
- Oracle instance-mask ROI; one fruit per scene; low-fidelity 3D point-splat renderer.

**Still required before a strong international submission**
1. Palette/class intervention to quantify shortcut dependence.
2. Multiple independent generator seeds and a frozen confirmatory test protocol.
3. Richer fruit morphology, texture and scene/background variation.
4. Non-oracle target proposal/detection comparison; retain oracle ROI only as an upper-bound condition.
5. Stronger and more diverse unknown/OOD composition.
6. Clean-checkout independent reproduction with raw predictions and figure lineage.

**Claim boundary:** No botanical maturity, harvest readiness, fruit quality, yield, real-orchard accuracy or sim-to-real claim.

### C02 — Depth-only localization and uncertainty

**Evidence already reported**
- 180 synthetic scene families; 29 held-out test families per condition.
- Nominal (5 mm noise / 5% dropout): precision 0.280, recall 0.900, F1 0.427, mean matched-centre error 0.148 m, p95 0.194 m; 139 false proposals.
- Stress (20 mm / 25% dropout): precision 0.160, recall 0.883, F1 0.270, mean error 0.159 m, p95 0.236 m; 279 false proposals.
- Raw marginal 95% depth-axis coverage was zero in both conditions.
- Validation-only axis bias/scale correction improved marginal coverage but did not establish joint 3D calibration.
- Product-specific reachability was disabled and remains UNKNOWN.

**Still required before a strong international submission**
1. Improve proposal selectivity and define an operational target-association method.
2. Add sensor-noise conditions grounded in a declared sensor specification or explicitly maintain the synthetic-only boundary.
3. Evaluate joint 3D uncertainty coverage and correlated calibration errors.
4. Add held-out range, occlusion and calibration perturbation experiments.
5. Freeze a dimensioned product robot model: boom, joints, tool, actuators, stabilizers, mass/CoG, payload, collision geometry and soil-support assumptions.
6. Validate the robot-specific feasibility checker independently; until then, do not report product reachability.

**Claim boundary:** Localization metrics are not reachability metrics. No product reach, harvesting success, physical camera accuracy or field performance claim.

### C03 — Dynamic hazards, retreat screening and fail-closed supervision

**Evidence already reported**
- Dynamic-grid planner comparison: 200 scenarios / 50 families; static A* had 77/200 dynamic-occupancy collisions (0.385; family-cluster interval 0.35–0.42); time-expanded A* had 0/200 when given exact future occupancy.
- Generic two-link retreat campaign: 500 scenarios; 166 sampled-reference collision scenarios; 248 accepted retreats; 252 STOP_HOLD; zero accepted retreats collided against the 50-subdivision sampled reference; 86 conservative stops.
- Compound-fault campaign: 500 scenarios / 1,426 injected fault events; 500/500 STOP_HOLD; zero false-safe decisions; no actuator commands.

**Still required before a strong international submission**
1. Compare planners under matched information conditions; add uncertain/predicted occupancy rather than only oracle schedules.
2. Add larger/adversarial scenario families and separate nominal, hazard and recovery outcomes.
3. Replace generic two-link fixture with product-specific 3D CAD geometry and validated kinematics.
4. Use conservative continuous collision or formally bounded swept-volume verification; finite temporal sampling is not a proof.
5. Add validated sensor, communication, actuator, stopping-distance and base-stability models.
6. Independent safety-engineering review and appropriately governed physical validation before any machine-level safety claim.

**Claim boundary:** Synthetic software verification only. No physical risk reduction, continuous collision freedom, safety certification, ISO conformity or field reliability claim.

## 3. Cross-paper submission gates

| Gate | Current status | Required closure evidence |
|---|---|---|
| English full-text structure | DRAFTED | Journal-specific author instructions and final editorial pass |
| Scientific evidence | PARTIAL / EXPLORATORY | Paper-specific experiments listed above |
| Raw evidence lineage | PARTIAL | Run-to-commit, configuration, seed, raw-output and table traceability |
| Figure files | FILE PRESENCE VERIFIED | Generation scripts, raw-output mapping and cryptographic checksums |
| Runner/software environment | NOT VERIFIED | Per-run OS/image, CPU/RAM/GPU, Python and package inventory |
| Data/dependency provenance | NOT VERIFIED | Frozen manifests, licences, origin/control review and SHA-256 |
| Independent reproduction | NOT VERIFIED | Clean-checkout rerun by an independent environment/person |
| Literature search | TARGETED ONLY | Reproducible database search strings, screening, citation chaining and independent screening |
| Reference metadata | FIRST-PASS DOI/TITLE AUDIT | Final author/volume/article-number/DOI and in-text citation audit |
| Authorship and affiliation | PENDING AUTHOR CONFIRMATION | Confirmed author order, affiliation, ORCID and corresponding author |
| Funding / conflict / ethics / AI disclosure | PENDING AUTHOR CONFIRMATION | Author-confirmed declarations and target-journal policy |
| Journal selection | NOT SELECTED | Scope, article type, ranking category/year, indexing and editorial-policy audit |
| Zero-cost publication route | NOT APPROVED PER PAPER | Official publisher evidence for no mandatory fees on the selected route |
| Final submission package | NOT BUILT | Journal template, cover letter, highlights, forms, final figures and supplements |

## 4. International journal and zero-cost policy

The three English manuscripts remain journal-neutral. No target journal is selected in this revision. A journal must be chosen independently for each paper after checking the exact article scope, current indexing and ranking category/year, official author instructions, and all mandatory charges. The project’s zero-cost policy excludes any submission or publication route with a mandatory fee unless the author explicitly changes that policy. Optional paid open access must not be selected.

A journal with a free subscription route is not automatically a good scientific fit. The manuscript must meet the journal's novelty, validation and evidence expectations. Quartiles must be stated with the ranking database, subject category and year; no journal rank or acceptance is guaranteed.

## 5. Repository validation status

- The three English manuscripts were rewritten from the verified synthetic campaign descriptions and evidence summaries.
- Methods sections were synchronized to the actual experiment implementations rather than retaining obsolete planned-method text.
- Internal revision logs and editorial checklists were removed from the article body.
- Six linked SVG files were confirmed to exist in the repository and were read back as SVG documents with title metadata. Their plotted-value lineage and checksums remain unverified.
- The manuscript branch is `docs/full-research-article-standard-20261231`; PR #449 is OPEN / DRAFT / NOT MERGED.
- Latest `Coconut Research CI` run 52816427360 completed SUCCESS on commit `1965980cc681722a88abc0e4480170b8df749a19`: 24 + 110 = 134 unit/regression tests passed; 5,000-record split audit, 800-scene render audit, and C01/C02/C03 integrated campaigns completed; artifact SHA-256 `8a7d38f6993cde18a5375971b6bbdfdf0ffbc83b68b42eb214845574d8b62d61`.
- On manuscript commit `6a1532fd5b12b67733135ad6eabc72ca0dcd957b`, five PR checks completed SUCCESS and one duplicate Automated Verification run was CANCELLED. Subsequent documentation-only edits corrected article word counts and synchronized current CI results; no new physical or independent experiment is claimed. The green checks are documentation/security verification, not a scientific reproduction and do not close paper-specific experimental gates.

## 6. Release decision

**Current release: INTERNATIONAL-JOURNAL FULL-TEXT WORKING DRAFT — NOT SUBMISSION READY.**

Do not upload these drafts to a journal system until all mandatory gates for that individual paper are closed and the actual authors approve the exact final manuscript.