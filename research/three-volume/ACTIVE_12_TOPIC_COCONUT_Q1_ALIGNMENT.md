# Active 12-Topic Alignment — Synthetic-Only Coconut Q1 Manuscripts

**Decision date:** 2026-12-28  
**Repository:** Pui89/Coconut-Harvest-AI  
**Data policy:** Synthetic-First + Automatic Ground Truth; deterministic simulator/geometry/physics state; no human annotation, manual correction or model pseudo-labels as ground truth.

## 1. Governing decision

Exactly two AI Coconut manuscripts remain active as Q1-target research within the canonical 12-topic programme:

- **C01 — Automatic Coconut Appearance-Group Classification under Visual Variations**
- **C02 — Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction**

Both are synthetic-only studies. They are not the cancelled real-image research set. The canonical 12-topic register contains two topics for each of six PUI89 products. The complete crosswalk is in [CANONICAL_12_TOPIC_CROSSWALK.md](CANONICAL_12_TOPIC_CROSSWALK.md); this document does not rename or replace the other ten topics.

## 2. The two active AI Coconut Q1-target manuscripts

| Canonical ID | Exact canonical title | Implementation protocol | Synthetic-only ground truth | Claim boundary |
|---|---|---|---|---|
| **C01** | **Automatic Coconut Appearance-Group Classification under Visual Variations** | VOLUME_1_PROTOCOL.md | Procedural synthetic RGB observations; simulator appearance/material codes and versioned deterministic label rules | Classifies simulator-defined external appearance groups only. It does not establish biological maturity, internal quality, harvest readiness or real-orchard accuracy. |
| **C02** | **Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction** | VOLUME_2_PROTOCOL.md | Versioned simulator scene graph, exact 3D geometry, virtual sensor calibration and deterministic coordinate transforms | Benchmarks synthetic 3D localization/reconstruction only. It does not establish field localization accuracy, physical robot reach or harvesting performance. |

The two titles above are the canonical topic titles and must be retained in the 12-topic register. Q1 is a publication target, not a verified current journal ranking or publication outcome. Journal scope, category/year quartile, indexing, article type and all mandatory/optional fees must be checked for each exact submission route. Neither manuscript is submitted, accepted or published based on this record.

## 3. Cancelled set — permanently excluded from active scope

The following earlier real-image topics are cancelled and must not be revived, renamed, merged into C01/C02 or presented as current work:

1. Real-image AI coconut maturity classification.
2. Real-image computer-vision coconut fruit detection/localization.
3. Real-image AI robotic harvesting planning/integration.

The cancellation is about those real-image research topics and their methodology. It does not cancel C01 or C02 because both active topics use synthetic data and deterministic simulator ground truth.

## 4. Separation from the three original private-repository works

The three original private repositories are preserved as historical/source records for the separate promotion portfolio. Their original names, methods, annotations and history must not be silently rewritten as synthetic-only research. Where their original human/expert annotation methods conflict with the current synthetic-only policy, record the conflict explicitly; do not reuse those labels as synthetic ground truth.

The promotion-portfolio book and three historical-work manuscripts are not C01/C02. Keep the two tracks separate in titles, evidence registers, datasets, claims and publication planning.

## 5. Volume 3 boundary

VOLUME_3_PROTOCOL.md and its simulation-only safety/recovery utilities are preserved as technical R&D material. They are **not** a topic in the canonical 12-topic register, not one of the two AI Coconut Q1 manuscripts, and not a third Coconut Q1 paper. Do not use it as a substitute for either cancelled real-image topic. Keep it outside the canonical 12-topic count unless the canonical programme is formally revised.

## 6. Mandatory synthetic-only controls

- Generate scenes/images and labels from versioned procedural parameters and simulator state.
- Derive C01 appearance-group labels from simulator material/appearance codes, not from model predictions.
- Derive C02 masks, coordinates, transforms and geometry from the same deterministic scene graph and declared virtual sensor calibration.
- Preserve seeds, scene-family/tree-family IDs, source/provenance, renderer and calibration versions, split manifests, configs, raw predictions, run logs and SHA-256 hashes.
- Split by scene/tree family and prevent derived views or near-duplicates from crossing train/validation/test.
- Use UNKNOWN/NOT_EVALUABLE/abstention for missing, contradictory, invalid or out-of-domain states; unknown is never zero.
- Do not use real images, human annotation, expert labels, manual correction or pseudo-labels as ground truth in C01/C02.
- Do not infer biological maturity or field performance from synthetic appearance groups.
- Apply licence, commercial-use, provenance and ZCOR-6 origin/control checks to every asset, package, model, weight and dependency.

## 7. Release and evidence gates

| Gate | Acceptance evidence | Current status |
|---|---|---|
| Canonical scope alignment | C01/C02 IDs and exact titles in the 12-topic crosswalk | RECORDED |
| Synthetic data contract | common/SYNTHETIC_DATA_CONTRACT.md and versioned schemas | IMPLEMENTED; verification pending |
| Deterministic generation/rendering | Fixed-seed rerun, image/mask/depth manifest and hashes | PARTIAL; current renderer is a 2D proxy, not calibrated RGB-D |
| Full dataset and leakage audit | Frozen family splits, duplicate audit, class/distribution report | NOT VERIFIED |
| C01 model training/evaluation | Reproducible runs, raw predictions, metrics, uncertainty and failure analysis | NOT RUN / NOT VERIFIED |
| C02 3D localization/reconstruction | Calibrated virtual sensor, explicit frames, 3D representation, held-out errors and reconstruction metrics | NOT IMPLEMENTED END-TO-END |
| Independent reproduction | Clean checkout and independent rerun with retained logs | NOT RUN |
| Q1 journal route | Dated official quartile/category, scope fit, indexing and complete fee audit | NOT VERIFIED |
| Submission/publication | Official submission receipt, decision and DOI if applicable | NOT SUBMITTED |

## 8. Change-control rule

Any future edit to C01/C02 must update this file, CANONICAL_12_TOPIC_CROSSWALK.md, the relevant protocol, experiment plan, Master Completeness Audit and manuscript claim-to-evidence matrix together. Do not change the canonical IDs/titles or revive the cancelled set through title-only edits.
