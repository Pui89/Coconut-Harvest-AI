# International Journal Submission Gap Register — PUI89-PSP-C01/C02/C03

**Review date:** 2026-12-31  
**Audited evidence commit:** `e5dcffa7de3d0ecc297df83f68756a5633df0535`  
**Decision:** **NO-GO FOR JOURNAL SUBMISSION** for all three papers.

The English manuscripts are full-text, journal-neutral working papers with Thai companion drafts. The current software and synthetic campaigns have passed their GitHub CI workflows, but scientific validity, independent reproduction, rights, author declarations and journal-specific submission requirements remain open.

## 1. Manuscript inventory

| ID | English / Thai draft | Scientific conclusion |
|---|---|---|
| PUI89-PSP-C01 | [EN](manuscripts/VOLUME_1_MANUSCRIPT_EN.md) / [TH](manuscripts/VOLUME_1_MANUSCRIPT_TH.md) | Class-correlated hue shortcut demonstrated; robust appearance recognition NOT established |
| PUI89-PSP-C02 | [EN](manuscripts/VOLUME_2_MANUSCRIPT_EN.md) / [TH](manuscripts/VOLUME_2_MANUSCRIPT_TH.md) | Multi-seed depth stress evaluated; low precision and raw depth uncertainty remain |
| PUI89-PSP-C03 | [EN](manuscripts/VOLUME_3_MANUSCRIPT_EN.md) / [TH](manuscripts/VOLUME_3_MANUSCRIPT_TH.md) | Oracle/non-oracle gap and bounded planar screening documented; no physical safety evidence |

## 2. Verified software/evidence status

| Gate | Status | Evidence / boundary |
|---|---|---|
| Primary research CI and regression suite | **PASS** | Run [52925257707](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52925257707); **8/8 jobs SUCCESS**, including the exact-head 149-test primary job and fresh-runner replay |
| C01 paired multi-seed palette campaign | **PASS — execution** | Three seeds; all paired intervals exclude zero. Scientific conclusion is shortcut sensitivity, not robust recognition |
| C02 multi-seed noise/dropout campaign | **PASS — execution** | Nominal/stress three seeds; intermediate two seeds. Low precision and raw marginal z coverage remain |
| C03 non-oracle occupancy campaign | **PASS — execution** | Two seeds / 400 scenarios; constant-velocity predictor ties static A* at 37% collision |
| C03 interval-bounded planar screening | **PASS — execution** | Two seeds / 480 scenarios; zero false-certified-clear against a 1,000-step numerical reference; planar scope only |
| C03 compound-fault software campaign | **PASS — execution** | 500 scenarios / 1,400 events; 500/500 STOP_HOLD; zero false-safe; no actuator commands |
| Fresh-runner clean-checkout replay | **PASS — replay only** | Run [52925257707](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52925257707), fresh-runner replay SUCCESS; not independent third-party reproduction |
| Figure raw-output lineage | **PASS — 21/21 hashes** | Seven retained source artifacts; all 21 manifest digests recomputed and matched |
| Six final SVG SHA-256 values | **PASS — 6/6 hashes** | All six committed SVGs read back and hashed independently; see figure register |
| Deterministic figure regeneration | **PASS** | Primary and fresh-runner CI `--check` steps succeeded on audited commit |
| Runner/action provenance | **PASS — paper workflow only** | Pinned action SHAs; Ubuntu 26.04.1, Python 3.11.18 and package inventory captured |
| Reference DOI/title metadata | **PARTIAL PASS** | 26 unique DOI-bearing works checked against publisher/index records; five ISO standards checked against official ISO records; final human sign-off remains open |

## 3. Scientific gates that remain NOT PASS

### C01
- Renderer must break the class-hue dependency and vary morphology/texture independently of labels.
- Add multiple fruits per scene and broader orchard context.
- Replace oracle instance-mask ROI with non-oracle target proposal/detection.
- Expand unknown/OOD composition and freeze a new confirmatory family split after renderer redesign.
- Do not claim botanical maturity, harvest readiness, fruit quality, yield or field generalization.

### C02
- Improve proposal selectivity and operational target association; false-proposal counts remain high.
- Ground depth noise/dropout/calibration in a declared sensor specification.
- Evaluate joint 3D uncertainty, not only axis-wise marginal coverage.
- Expand range, occlusion and calibration perturbations.
- Freeze product robot CAD/geometry and independently validate reachability before changing UNKNOWN.

### C03
- The non-oracle constant-velocity predictor does not improve static A*; a calibrated uncertainty-aware predictor and matched-information baseline are needed.
- Extend collision screening to product-specific 3D geometry and continuous swept-volume analysis.
- Validate sensor/actuator latency, stopping distance, base stability and robot dynamics.
- Obtain independent safety engineering review and governed physical validation.
- No physical safety, risk-reduction, functional-safety, ISO-conformity or field-reliability claim is permitted.

## 4. Cross-cutting publication gates

| Gate | Status | Remaining action |
|---|---|---|
| Independent third-party reproduction | **NOT PASS** | Independent researcher/institution or separately controlled environment must reproduce from clean checkout and raw data |
| Broader dependency SBOM / licence / COO audit | **HOLD** | Root requirements and transitive packages have not been fully audited under ZCOR-6 |
| Generated dataset/figure licence and ownership | **HOLD** | Decide and document rights separately from repository MIT source-code licence |
| Full reference sign-off | **PARTIAL** | Final line-by-line citation coverage, DOI metadata, corrections/retractions and reuse rights |
| Author declarations | **HOLD** | Confirm names/order, affiliations, ORCIDs, corresponding author, funding, conflicts, ethics and AI-use disclosures |
| Journal selection | **NOT STARTED** | Select only after scope, article type, indexing/category/year and no-mandatory-fee route are checked from official sources |
| Journal-specific package | **NOT STARTED** | Formatting, cover letters, highlights, supplements and checklists depend on journal selection |

## 5. Submission decision

**NO-GO for C01, C02 and C03.** Software CI success is not scientific adequacy, peer review, independent reproduction or field validation. Do not submit until the relevant scientific, reproducibility, rights, reference, author and journal gates are supported by evidence.

No Q1/Q2 readiness, journal acceptance, field performance, botanical maturity accuracy, physical safety or standards compliance is claimed.


## Software-only scope clarification — 2027-01-01

For PUI89-PSP-C01/C02/C03, physical prototype, mechanical design, factory engineering, actuator/E-stop integration, physical sensor calibration, product-specific reachability, COO/procurement evidence and field certification are outside the declared software-research scope. They must not be listed as blockers to completion of the software-method manuscripts. The actual journal gates remain: algorithmic validity, appropriate baselines, family-disjoint leakage control, complete and accurate statistical results, software/data provenance, exact run and artifact traceability, verified citations, complete Thai/English manuscripts, author declarations and journal-specific requirements. Simulated sensor/robot parameters must remain explicit assumptions, and no physical safety or field-performance claims may be made.
