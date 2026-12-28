# Active 12-Topic Alignment — Synthetic-Only Coconut Q1 Manuscripts

**Decision date:** 2026-12-28  
**Repository:** `Pui89/Coconut-Harvest-AI`  
**Status:** governing clarification for this research branch  
**Data policy:** synthetic-only; simulator-derived deterministic ground truth; no human annotation, manual correction, or model pseudo-labels as ground truth.

## 1. Governing decision

Two AI Coconut manuscripts remain active as Q1-target research work within the user's canonical 12-topic research programme. They are synthetic-only studies. They are **not** the cancelled real-image research set.

This document confirms the two Coconut manuscript slots only. It does not rename, renumber, add, or remove the other ten canonical topics. Their exact titles and IDs must remain governed by the canonical 12-topic register; do not infer or invent them from this three-volume folder.

## 2. The two active AI Coconut Q1-target manuscripts

| Stable ID | Active manuscript | Source protocol | Synthetic-only ground truth | Claim boundary |
|---|---|---|---|---|
| COC-Q1-01 | **Synthetic-Data-Driven Coconut Appearance-Stage Classification with Deterministic Ground-Truth Generation** | `VOLUME_1_PROTOCOL.md` | Procedural synthetic RGB observations; appearance/material codes and versioned simulator rules | Classifies simulator-defined external appearance only. It does not establish biological maturity, internal quality, harvest readiness, or real-orchard accuracy. |
| COC-Q1-02 | **Deterministic 3D Ground-Truth Generation for Coconut-Bunch Localization and Robotic Harvest Reachability Assessment** | `VOLUME_2_PROTOCOL.md` | Simulator scene graph, exact 3D geometry, virtual sensor calibration and deterministic coordinate transforms | Benchmarks localization/reachability within the declared simulator and robot model only. It does not establish physical robot reach, field localization accuracy, or harvesting performance. |

**Publication status:** Q1 is a target, not a verified current journal ranking or publication outcome. Journal scope, category/year quartile, indexing, article type, and all mandatory/optional fees must be checked for each exact journal and submission route before selection. Neither manuscript is submitted, accepted, or published based on this alignment record.

## 3. Cancelled set — permanently excluded from active scope

The following earlier real-image topics are cancelled and must not be revived, renamed, merged into the active manuscripts, or presented as current work:

1. Real-image AI coconut maturity classification.
2. Real-image computer-vision coconut fruit detection/localization.
3. Real-image AI robotic harvesting planning/integration.

The cancellation is about those real-image research topics and their methodology. It does not cancel the two synthetic-only manuscripts in Section 2.

## 4. Separation from the three original private-repository works

The three original private repositories are preserved as historical/source records for the separate promotion portfolio. Their original names, methods, annotations and history must not be silently rewritten as synthetic-only research. Where their original human/expert annotation methods conflict with the current synthetic-only policy, record the conflict explicitly; do not reuse those labels as synthetic ground truth.

The promotion-portfolio book and three historical-work manuscripts are not the two active synthetic-only Q1 manuscripts. Keep the two tracks separate in titles, evidence registers, datasets, claims and publication planning.

## 5. Volume 3 boundary

`VOLUME_3_PROTOCOL.md` and its simulation-only safety/recovery utilities are preserved as existing technical material. They are **not** one of the two active AI Coconut Q1 manuscripts confirmed here. Do not promote it as a third Coconut Q1 paper or treat it as a substitute for either cancelled real-image topic. Its status in the canonical 12-topic programme remains subject to an explicit topic-ID crosswalk and overlap review before further research claims are made.

## 6. Mandatory synthetic-only controls

- Generate images/scenes and labels from versioned procedural parameters and simulator state.
- Derive appearance labels from simulator material/appearance codes, not from model predictions.
- Derive masks, boxes, 3D coordinates, transforms and geometry from the same deterministic scene graph.
- Preserve seeds, scene-family/tree-family IDs, source/provenance, renderer and calibration versions, split manifests, configs, raw predictions, run logs and SHA-256 hashes.
- Split by scene/tree family and prevent derived views or near-duplicates from crossing train/validation/test.
- Use UNKNOWN/NOT_EVALUABLE/abstention for missing, contradictory, invalid or out-of-domain states; unknown is never zero.
- Do not use real images, human annotation, expert labels, manual correction or pseudo-labels as ground truth in these two manuscripts.
- Do not infer biological maturity or field performance from synthetic appearance classes.
- Apply licence, commercial-use, provenance and ZCOR-6 origin/control checks to every asset, package, model, weight and dependency.

## 7. Release and evidence gates

| Gate | Acceptance evidence | Current status |
|---|---|---|
| Scope alignment | This signed-off-in-chat decision and stable IDs COC-Q1-01/02 | RECORDED |
| Synthetic data contract | `common/SYNTHETIC_DATA_CONTRACT.md` and versioned schemas | IMPLEMENTED; verification pending |
| Deterministic generation/rendering | Fixed-seed rerun, image/mask/depth manifest and hashes | PARTIAL; renderer is a 2D proxy, not calibrated RGB-D |
| Full dataset and leakage audit | Frozen family splits, duplicate audit, class/distribution report | NOT VERIFIED |
| Model training and evaluation | Reproducible training runs, raw predictions, metrics, uncertainty and failure analysis | NOT RUN / NOT VERIFIED |
| 3D localization and reachability | Calibrated virtual sensor, explicit frames, robot kinematics/collision model, held-out errors and false-safe analysis | NOT IMPLEMENTED END-TO-END |
| Independent reproduction | Clean checkout and independent rerun with retained logs | NOT RUN |
| Q1 journal route | Dated official quartile/category, scope fit, indexing and complete fee audit | NOT VERIFIED |
| Submission/publication | Official submission receipt, decision and DOI if applicable | NOT SUBMITTED |

## 8. Change-control rule

Any future edit to these scopes must update this file, the canonical 12-topic register, the relevant protocol, the experiment plan, the Master Completeness Audit and the manuscript claim-to-evidence matrix together. Do not change the two stable IDs or revive the cancelled set through title-only edits.
