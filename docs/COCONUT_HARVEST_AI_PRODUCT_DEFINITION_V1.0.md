# Coconut Harvest AI — Product Definition and Evidence Boundaries


**C01 research title (Founder-approved 13 December 2026):** Automatic Coconut Appearance-Stage Classification Using Visual and Temporal Features.  
**ชื่อภาษาไทย:** การจำแนกระยะลักษณะปรากฏของมะพร้าวโดยอัตโนมัติด้วยคุณลักษณะภาพและข้อมูลตามเวลา.  
**Scope:** appearance-only classification from measurable visual features and temporal observations; no human annotation or expert-assigned labels. Machine-generated labels are pseudo-labels, not independent ground truth. `UNKNOWN` is used when evidence is insufficient. No claim of biological maturity, internal quality or harvest readiness.

**Product:** PUI89 Coconut Harvest AI  
**Version:** 1.0  
**Date:** 2026-12-10  
**Status:** Product definition / engineering proposal. This document does not claim a trained model, approved training dataset, built harvester, or field-validated operation.

## 1. Product positioning

Coconut Harvest AI is structured in two tracks:

1. **Current product track — local-first agricultural computer vision and decision support.** Review locally supplied images, preserve provenance, assess visible coconut appearance, handle uncertainty, and prepare traceable appearance-based harvest-planning records with automatic abstention.
2. **Longer-term engineering track — ground-based harvesting robot.** Research a mobile vehicle with a high-reach articulated boom and controlled bunch handling. This is a concept and simulation/evaluation track, not a built or field-validated machine.

The software track is the first priority. The physical harvesting concept must not be used to imply current harvesting capability.

## 2. Ground-based mechanical concept

Tree climbing is explicitly excluded. The proposed platform is a ground-based mobile vehicle with a high-reach articulated boom.

### Selected mobile-base concept — twin rubber crawler tracks

The proposed mobility architecture is **two independently driven rubber crawler assemblies**, with replaceable agricultural tread, guarded rollers and serviceable tensioning. The battery and primary powertrain are mounted as low as practical. A raised/rounded front track profile is proposed for approach geometry. Deployable outriggers with support-load confirmation are required before high-reach boom operation. Track width, contact length, pitch, tread compound, tension, drawbar pull, turning scrub and ground pressure remain open engineering variables to be calculated from loaded mass, measured soil bearing capacity, slope and orchard access.

The preliminary study envelope is 250–350 mm contact width per track and 350–500 mm ground clearance; neither is a released dimension or verified capability. Higher clearance may raise the centre of gravity. Ditch crossing requires separately measured geometry and approved tests; track length alone does not establish bridging capability. Amphibious operation remains **HOLD** and is not specified.

Interactive concept preview: [Coconut Harvest AI rubber-crawler 3D model](https://pui89.github.io/coconut-3d.html). The model is illustrative only and does not validate stability, traction, reach, load capacity or safety.

### Preliminary stowed envelope

| Dimension | Preliminary target |
|---|---:|
| Length | 2,400–2,800 mm |
| Width | 1,350–1,600 mm |
| Height | 1,650–1,950 mm |

These are packaging targets only, not released dimensions, a validated transport envelope, or a load/stability rating. They require CAD packaging, transport/access review, mass and centre-of-gravity calculations, boom-load analysis, ground-bearing assessment, and physical verification.

### Intended operating cycle

**One ground setup position → reach a suitable bunch → one lift → one controlled bunch cut → lower/secure the bunch → reposition as needed.**

The platform may serve multiple nearby trees from one setup position only when actual boom geometry, orchard spacing, ground conditions, stability, clearances, and the verified safe workspace permit. No multi-tree productivity claim is established.

### Whole-bunch cut versus selective fruit cut

These are mechanically different tasks:

- **Whole-bunch harvesting:** a cut at the shared bunch attachment releases the entire bunch. The bunch must be supported and its release/landing or lowering path controlled.
- **Selective individual-fruit harvesting:** each selected fruit requires an individually addressable cut at its own stalk/peduncle. Non-selected fruit must remain attached.

A single shared-stem cut cannot selectively detach only chosen fruits. The product's five operator commands define visual selection intent; they do not make an incompatible cutting mechanism selective.

### Collection and safety envelope

Candidate collection concepts include a basket or a controlled release into a verified clear landing zone. Reach, payload, retention, stability, cutting, and collection are all proposed and unvalidated. No uncontrolled fall is acceptable in a future physical system.

## 3. 0–30 m research scope

The 0–30 m range is a long-term image-collection and engineering research envelope, **not** a proven robot reach or operational height. Divide collection planning into six strata:

| Stratum | Tree height |
|---|---|
| H0 | 0–<5 m |
| H1 | 5–<10 m |
| H2 | 10–<15 m |
| H3 | 15–<20 m |
| H4 | 20–<25 m |
| H5 | 25–30 m inclusive |

Record unknown-height images separately as `height_unknown`. Do not infer height from apparent image size or perspective alone. Keep image visibility, 3D localization, mechanical reachability, and safe harvesting as separate evidence questions. A model detecting a bunch at a given height does not mean the machine can reach it.

The existing collection protocol remains the detailed authority for source metadata, views, height evidence, and six-stratum sampling: [COCONUT_0_30M_REAL_IMAGE_COLLECTION_SPEC.md](COCONUT_0_30M_REAL_IMAGE_COLLECTION_SPEC.md).

## 4. Four visible classes and five operator commands

The software uses four visible appearance labels:

1. `young_green` — Young Green / Light Green
2. `mature_green` — Mature Green / Dark Green
3. `yellow` — Yellow
4. `brown_aging` — Brown

Visible colour is an observation. It is not, by itself, proof of biological maturity, internal quality, or harvest suitability. C01 uses these as appearance groups only. No human assigns or corrects labels. Automatic rules/features must be reproducible; UNKNOWN is used when visible evidence cannot separate groups reliably.

The operator interface specifies five commands:

| Command | Selection meaning |
|---|---|
| `GREEN` | Young Green + Mature Green |
| `YELLOW` | Yellow |
| `BROWN` | Brown |
| `MIX` | Operator-defined subset of the four classes |
| `ALL` | All four classes |

`MIX` is not equivalent to `ALL`. Uncertain, occluded, low-quality, or otherwise ambiguous cases must be withheld from automatic selection and assigned UNKNOWN and withheld from automatic selection. These commands specify decision-support behaviour; they do not authorize actuation.

## 5. Local-first AI and software architecture

The software architecture prioritizes local image review, CPU-oriented evaluation, automated appearance analysis with explicit uncertainty/abstention, reproducibility, and data governance.

Existing repository scaffolding includes:

- Local image ingestion, feature extraction and automatic pseudo-label utilities (human annotation is excluded from C01).
- Dataset provenance, rights, manifest, quality, and leakage-validation tools.
- Maturity assessment and evaluation scripts.
- Optional vision/model adapter integration points, including DINOv2 and Anomalib; their presence as optional adapters is not evidence that weights are installed, approved, trained, or benchmarked.
- A generated harvester URDF, ROS 2 bridge/scaffolding, Gazebo world/scenario scaffolding, and simulation evaluation tools.

These components have different maturity levels. A file, adapter, package reference, generated model, or simulation scenario is not proof of an integrated or validated product. No paid cloud/GPU service is required by this product definition.

## 6. Evidence gates before model training and physical trials

The project must preserve the following sequence:

1. **Source rights and provenance:** verify the exact source asset, creator, licence/permission, commercial-use and derivative-work rights, attribution, retrieval record, and file hash. Public visibility alone is not permission.
2. **Human label quality:** review labels at native resolution, define class boundaries with qualified domain input, and retain disagreement/uncertainty rather than forcing labels.
3. **Leakage-safe data splits:** group by orchard, tree, capture session, and near-duplicates so related images do not leak across train/validation/test.
4. **Reproducible software evaluation:** run a documented local/CPU baseline and report sample counts, per-class precision/recall/F1, confusion matrix, abstention/uncertainty results, failure cases, runtime, and memory. Do not report metrics before the run.
5. **Simulation verification:** record scenario definitions, seeds, software versions, expected/observed outcomes, failures, and limitations. Simulation is not physical proof.
6. **Physical engineering review:** before any elevated or cutting trial, require mechanical design review, hazard analysis, rated retention, guarded non-cutting fixture, independent emergency stop/power isolation, exclusion zones, staged instrumented tests, and a documented recovery plan.

### Current dataset status

The repository's latest dated dataset-readiness snapshot states that **0 candidates were approved for training** at the time of that snapshot. It is a dated record, not a live count. Re-run the current rights, annotation, and promotion gates before claiming any data is training-ready.

## 7. Safety and decision boundary

- AI output is advisory and human-reviewed.
- Colour match alone must never authorize a cut.
- No cut if target identity, maturity, localization, reachability, stability, collision clearance, sensor health, capture readiness, communication, or emergency-stop state is missing, stale, contradictory, or uncertain.
- Unknown or unsafe states must resolve to review, safe hold, or abort; never default to cut.
- A human confirmation does not replace independent mechanical interlocks or safety controls.
- No autonomous physical harvesting, tree climbing, 0–30 m reach, field productivity, or safe cutting capability is claimed.

## 8. Status summary

| Area | Status |
|---|---|
| Local-first project structure and software/evaluation scaffolding | **IMPLEMENTED / PRESENT IN REPOSITORY**; individual components require their own tests |
| Four visible classes and five operator commands | **SPECIFIED** |
| Dataset rights and label QA | **GATED; current approval must be rechecked** |
| Trained, validated coconut maturity model | **NOT YET VERIFIED** |
| Leakage-safe split tooling | **IMPLEMENTED**; current dataset must still pass the gate |
| Generated URDF / ROS 2 / Gazebo scaffolding | **PRESENT; simulation and integration status must be reported separately** |
| Preliminary ground-vehicle envelope | **PROPOSED** |
| High-reach boom, one-lift/one-cut and controlled bunch collection | **PROPOSED / NOT PHYSICALLY VALIDATED** |
| 0–30 m operational reach | **NOT VALIDATED; research scope only** |
| Physical harvesting robot and field trials | **NOT YET BUILT / NOT FIELD-VALIDATED** |

**Product principle:** Prove the local AI decision-support product with traceable data and reproducible evaluation first. Advance the ground-based harvester only through separate mechanical, safety, simulation, and physical evidence gates.
