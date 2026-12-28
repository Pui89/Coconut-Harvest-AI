# PUI89 Master Completeness Register — Coconut Harvest AI

**Status:** CONTROL REGISTER INITIALISED; baseline item-level reconciliation pending  
**Revision:** 1.0 · **Date:** 2026-12-28  
**Branch:** feat/master-completeness-control-20261228  
**Portfolio standard:** [Shared AI Core master completeness control](https://github.com/Pui89/PUI89-Shared-AI-Core/blob/feat/master-completeness-control-20261228/PUI89_MASTER_COMPLETENESS_CONTROL_V1.md)

## 1. Scope and evidence rule

This register governs Coconut Harvest AI. Every applicable requirement, module, interface, document, CAD part, drawing, BOM line, origin/control check, calculation, risk, test, threshold, evidence item, dependency, licence, revision and approval must have its own stable ID and status. No omission is acceptable. Do not mark PASS/complete/validated without direct evidence. Unknown or missing evidence is HOLD / NOT VERIFIED. This register's creation does not mean product implementation or testing is complete.

## 2. Product-level completeness dimensions

Track individually:
1. PRS, stakeholder needs, use cases, operating envelope and measurable acceptance criteria.
2. System architecture, subsystem decomposition, interfaces, data/control flows and failure states.
3. 360° perception and detection: azimuth/elevation coverage, blind spots, overlap, occlusion, range, environmental limits, sensor placement, calibration, time synchronisation, fusion, sensor health and degraded/unknown handling.
4. Perception and intelligence: detection, classification, segmentation, depth/range, 3D localisation, tracking, scene understanding, spatial mapping, temporal prediction, world model, anomaly/OOD, uncertainty, abstention, diagnostics, bounded recovery, predictive maintenance and signal/communications health.
5. Product-specific Shared AI Core adapter: implementation, interface contract, configuration, fault isolation, safety boundary, integration tests and evidence. Core test results alone do not count as product tests.
6. Mechanical CAD, native source files, STEP/STL exports where appropriate, drawings, tolerances, material specs, structural/thermal calculations and service access.
7. Electrical architecture, schematics, PCB, wiring, connectors, power, grounding, EMC/ESD and component datasheets.
8. Embedded software, firmware, AI runtime, versioning, update/rollback, cybersecurity and diagnostics.
9. Complete BOM, manufacturer/PN, datasheet, quantity, COO, production site, ownership/control, upstream provenance, licence, lifecycle, price/source/date and alternatives for every line.
10. Safety engineering: hazard analysis, FMEA/FMECA, fault trees where appropriate, safe state, emergency stop/stop conditions, misuse, human factors, cybersecurity and privacy.
11. Data/model governance: asset-level rights, provenance, SHA-256, synthetic data, deterministic Auto-GT, leakage audit, model/data lineage and reproducibility.
12. Verification: unit, contract, integration, system, simulation, performance, robustness, security, fault injection, environmental, durability, usability and physical tests as applicable.
13. Manufacturing/service: process, assembly sequence, tooling, inspection, calibration, repair, spare parts, maintenance, packaging and end-of-life.
14. Documentation/release: 15 engineering document groups, diagrams, figures, citations, bilingual parity where required, revision history, approvals and release manifest.

## 3. Mandatory engineering document groups

D01 PRS; D02 system architecture; D03 detailed engineering design; D04 mechanical CAD; D05 manufacturing drawings; D06 electrical/electronics; D07 hardware specifications; D08 embedded software/AI; D09 complete BOM; D10 COO/supply-chain/ownership; D11 structural/material calculations; D12 safety/risk analysis; D13 cybersecurity/functional safety; D14 assembly/manufacturing/service instructions; D15 V&V and prototype test plan/report. Decompose each into files and reviewable sub-items.

## 4. Product-specific scope guardrails

PLACEHOLDER



No autonomous cutting or physical harvesting until separately safety-approved and validated; no tree-climbing architecture.

## 5. Supply-chain and toolchain gate

Apply Zero-China-Origin and Zero-China-Control to every hardware/material/subassembly, manufacturing input, software/firmware/SDK/library/binary/model/weight, cloud/API/compute/hosting provider, factory/assembly/testing/warehousing and critical service. Verify beneficial ownership/control, production site, COO and upstream provenance. Unknown = HOLD. Keep asset-level media rights separate; media rights do not authorise China-origin software, models, hardware or infrastructure.

## 6. Register row format

For each item record: stable ID; requirement/source; subsystem; owner; status; revision; implementation path; interface/dependencies; test ID; numeric acceptance threshold approved before test; raw evidence path and SHA-256; origin/rights evidence; risk; approval gate; blocker; next action; reviewer; verification date.

Allowed statuses: NOT_STARTED, SPECIFIED, IN_PROGRESS, IMPLEMENTED_UNTESTED, TESTED_PASS, TESTED_FAIL, VALIDATED, HOLD, NOT_APPLICABLE_WITH_RATIONALE. N/A requires documented rationale and approval.

## 7. Gate model

L1 requirements baselined → L2 design reviewed → L3 engineering verified → L4 manufacturing package released → L5 physical prototype and agreed tests → L6 production readiness. L4 is not certification. A software test cannot establish physical performance, safety, regulatory conformity or manufacturing readiness.

## 8. Baseline and next actions

Initial status is **NOT YET AUDITED ITEM-BY-ITEM**. Populate rows by reconciling the entire repository tree, existing requirements and engineering documents, Core capability registry, product adapter code, tests, BOM and evidence. Prioritise missing implementation and tests, not cosmetic documentation. Record failures and unresolved items; never erase history. Do not trigger paid services, paid compute, or unnecessary Actions runs. No physical actuation or factory release is authorised by this register.

**100% completion rule:** every applicable item must have direct evidence and approved acceptance criteria; every N/A must have approved rationale; no unresolved blocker or untracked required item may remain.