# Coconut Harvest AI — Prototype Release Package (Draft 0.1)

**Date:** 29 December 2026  
**Release decision:** **HOLD — NOT AUTHORISED FOR FABRICATION OR FIELD OPERATION**

## Scope
The first physical article, if later approved, is a non-cutting instrumented bench/ground demonstrator with a dummy bunch-support cradle and instrumented load surrogate. It is not a harvesting machine. No blade or live cutting is included in the first prototype.

20 m remains a feasibility research question. 0–30 m is the image/data research envelope only. The current 20 m cantilever screening case failed; do not release a 20 m vehicle-mounted cantilever.

## Package contents
- C01/C02 specifications and Auto-GT: `docs/C01_C02_RESEARCH_SPECIFICATIONS_V1.0.md`, `tools/coconut_auto_gt.py`.
- Dataset rights audit: `tools/coconut_rights_audit.py`, `reports/COCONUT_REAL_IMAGE_RIGHTS_AUDIT_20261229.json`.
- Mechanical model and screening: `tools/coconut_mechanical_feasibility.py`, `docs/engineering/COCONUT_HARVESTER_20M_FEASIBILITY_SCREENING_20261229.md`.
- 25-line Non-China BOM register: `docs/engineering/COCONUT_HARVESTER_BOM_NON_CHINA_REGISTER_V0.1.csv`.
- Concept CAD: `cad/coconut_harvester_concept.scad`, `cad/coconut_harvester_concept_elevation.svg`.
- Fail-closed planner/pipeline and non-cutting URDF mockup.

## Mandatory release gates
| Gate | Required evidence | Status |
|---|---|---|
| R0 Requirements | operating envelope, orchard geometry, soil, wind, terrain, transport and operator workflow | HOLD |
| R1 Data/rights | original bytes, SHA-256, exact licence, creator, commercial AI/ML rights and split groups | HOLD — 0/5 pass |
| R2 C01 benchmark | valid independent real-image truth and frozen split | BLOCKED |
| R3 C02 calibration | camera/depth calibration and transform uncertainty | NOT STARTED |
| R4 Mechanical | trade study, workspace, collision model, kinematics | HOLD |
| R5 Structure/stability | stress, buckling, deflection, fatigue, wind, dynamic and soil analyses | HOLD — first screen FAIL |
| R6 Electrical/safety | schematics, power budget, independent safety controller, E-stop, brakes, watchdog | NOT STARTED |
| R7 BOM/origin | exact MPN, manufacturing country, origin evidence, datasheet, price, lifecycle | HOLD — all 25 lines TBD |
| R8 Simulation | Gazebo SDF scene/GT source, then ROS 2/Gazebo runtime, fault injection and logs | SDF SOURCE PREPARED + XML PARSE PASS; runtime NOT RUN — unavailable |
| R9 Bench article | non-cutting instrumented build, load surrogate and recovery tests | NOT STARTED |
| R10 Field trial | approved risk assessment, site permission, trained operator and test protocol | NOT STARTED |
| R11 Release review | complete evidence, controlled revisions and acceptance | NOT STARTED |

## Safety acceptance
- No path unless exact-geometry collision checking and FK/IK are validated.
- No AI command to actuators or cutter; independent safety controller and human supervision required.
- Demonstrate E-stop, isolation, brake holding, sensor loss, stale timestamps, communication loss, overload, instability and recovery on guarded non-cutting equipment.
- Validate bunch retention with an instrumented load surrogate before handling live bunches.
- Unknown maturity, occlusion, invalid depth, calibration loss or unknown reachability must result in HOLD/UNKNOWN.
- All hardware and manufacturing inputs must pass PUI89 Non-China origin evidence checks.

## Cost
No verified prototype total exists. All 25 mechanical/electrical BOM lines remain TBD/HOLD. Do not treat unknown prices as zero or combine the vision-bench planning allowance with the mechanical BOM.

This document is an engineering handoff draft only—not an RFQ release, purchase order, manufacturing authorisation, safe-working envelope, conformity declaration or field-operating approval.

## Extended GPT workstreams and current evidence (29 Dec 2026)

- Dataset forensic audit: `tools/coconut_dataset_forensics.py` and `docs/engineering/COCONUT_DATASET_FORENSICS_AND_PROVENANCE_V1.0.md` — source added; not run on approved image bytes.
- Resumable real-image training and encoder export: `tools/coconut_real_image_ssl_v2.py` and `docs/engineering/COCONUT_REAL_IMAGE_TRAINING_PIPELINE_V2.0.md` — source added; training/export not run.
- CPU benchmark: `tools/coconut_edge_benchmark.py` — source added; no checkpoint or measurements.
- C02 3D localisation and uncertainty: `tools/coconut_c02_localisation.py`; synthetic camera Auto-GT: `tools/coconut_c02_synthetic_localisation.py` — source/tests added; not run and no hardware calibration.
- 20 m architecture study: `docs/engineering/COCONUT_20M_ARCHITECTURE_TRADE_STUDY_V0.1.md`; non-cutting test stand concept: `cad/coconut_noncutting_test_stand_v0.1.scad` — concept only, not structurally verified or fabrication-ready.
- Factory role boundary: `docs/engineering/COCONUT_FACTORY_HANDOVER_PACKAGE_DRAFT_V0.2.md` — factory restricted to fabrication, assembly and agreed physical tests after formal engineering release.

All new tests remain unexecuted. The 0/5 image rights gate, 25-line BOM HOLD, failed 20 m cantilever screen, missing physical calibration, missing electrical safety design and no-prototype status remain unchanged. This package is not an RFQ or manufacturing release.

- Non-cutting staged prototype test plan: `docs/engineering/COCONUT_NONCUTTING_PROTOTYPE_TEST_PLAN_V0.1.md` (draft; all test stages HOLD).
- Non-China BOM evidence/COO rules: `docs/engineering/COCONUT_NON_CHINA_BOM_EVIDENCE_RULES_V1.0.md` (requirements only; no part origin is verified).
