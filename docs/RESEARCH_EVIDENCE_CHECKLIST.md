# Coconut Harvest AI: Research Evidence Checklist

This checklist defines the minimum evidence needed before making research or product claims. It is a protocol, not evidence that experiments have been completed.

**Mandatory project constraint:** no human image annotation, expert-assigned labels, manual label correction, or pseudo-labels represented as ground truth. For the three-volume synthetic research programme, labels must be generated deterministically from simulator state, geometry and versioned rules. Human review of manuscript quality, code, safety assumptions or research ethics is distinct from annotating/correcting image labels and must never be used to create dataset labels.

## 1. Freeze the evaluation setup

- [ ] Record dataset source, asset provenance, exact usage rights, version and retrieval/generation date.
- [ ] Keep a manifest with sample path, SHA-256, scene/tree/source-group ID, split, seed, generator version, label-rule version and simulator-truth provenance.
- [ ] Split by scene family, tree instance, generator seed family and asset/source group; do not randomly split near-identical scene variants across train and test.
- [ ] Preserve a fixed held-out test set and document exclusions before evaluating.
- [ ] Record model name/version, weights provenance, code commit, environment, hardware and inference settings.
- [ ] Verify all software, assets, models, hardware and critical dependencies against ZCOR-6; unresolved origin/control is excluded.
- [ ] Confirm no Kaggle, paid API, paid cloud/GPU, paid dataset or subscription dependency.

## 2. Establish deterministic simulator-ground-truth baseline

- [ ] Generate reference labels from known simulator parameters, scene graph, geometry and declared deterministic rules.
- [ ] Store the exact source fields and rule version used to derive every label.
- [ ] Generate boxes, masks, coordinates, depth, point clouds, reachability and hazard-state truth only where the simulator provides exact values.
- [ ] Keep appearance categories separate from biological maturity, internal quality and harvest readiness.
- [ ] Preserve `UNKNOWN`, `NOT_EVALUABLE` and invalid-data states; never force labels or replace missing values with zero.
- [ ] Report sample counts, class balance, scene-family composition, exclusions and split composition.
- [ ] Test label determinism by regenerating the same fixed-seed scenes and comparing outputs/hashes.
- [ ] Never report agreement with the generator's own labels as independent real-world accuracy or biological validity.

## 3. Record reproducibility details

For every run, record:

| Field | Value to record |
|---|---|
| Run ID and date | Unique ID and UTC timestamp |
| Dataset version | Manifest, generator, scene seeds and split hashes |
| Ground truth | Simulator version, truth fields and label-rule version |
| Code | Git commit SHA |
| Model | Architecture, checkpoint source and checkpoint hash |
| Environment | OS, Python, framework and dependency versions |
| Hardware | CPU/GPU, memory; state CPU-only where applicable |
| Settings | Input size, thresholds, calibration and solver settings |
| Results | Counts, metrics, runtime, memory, errors and exclusions |

## 4. Test beyond the headline metric

- [ ] Evaluate lighting, occlusion, distance, viewpoint, camera settings, scene density and domain-randomization slices.
- [ ] Evaluate uncertainty, calibration and abstention before using confidence in decisions.
- [ ] Test malformed inputs, empty detections, low-confidence outputs, missing/stale sensors, NaN/Inf and invalid coordinate frames.
- [ ] Audit exact and near-duplicate leakage across splits.
- [ ] Include failure cases, negative results and limitations.
- [ ] Report repeated-seed variability or statistical intervals with the method stated.
- [ ] Run a clean-checkout reproduction using pinned dependencies and committed manifests.

## 5. Keep vision, geometry, planning and physical claims separate

A synthetic detector benchmark does not establish real-orchard accuracy, biological maturity, calibrated physical 3D localization, robot reachability, cutting safety, fruit retention or field reliability. A simulated reachability result is limited to the declared robot model and assumptions. A simulation safety result is not a certified safety system. No research software may directly authorize physical cutting or issue actuator commands.

Before any separate physical trial, require independently reviewed engineering risk assessment, guarded hardware, emergency stop, safe test area, human supervision, validated interlocks and relevant legal approvals. Physical trials are outside the scope of this synthetic-only research programme.

## 6. Application-safe wording

Use wording supported by retained evidence, for example:

> “I developed simulation-first research software and reproducible synthetic benchmarks for coconut appearance classification, 3D localization/reachability assessment and safety-aware harvest planning. The reported results are limited to the declared synthetic environments. Real-orchard generalization and physical harvesting remain unvalidated.”

Update this wording only after the corresponding experiments are completed and evidence is reproducible.

## Completion rule

Do not mark a checklist item complete merely because a script, document or dataset exists. Mark it complete only after the required experiment has run, raw artifacts and hashes are retained, automated tests pass, and an independent clean rerun reproduces the result.