# Coconut Harvest AI — Product Requirements & Engineering Verification Matrix v1.0

**Product ID:** CHA  
**Baseline date:** 10 December 2026  
**Maturity:** Preliminary requirements for a concept and software/architecture engineering track.  
**Product direction:** Local-first coconut maturity perception and human-reviewed harvest planning for a proposed ground-based articulated boom harvester. No tree climbing.  
**Preliminary envelope:** 2,400–2,800 × 1,350–1,600 × 1,650–1,950 mm (L × W × H, boom stowed); 0–30 m is research scope only.

## 1. Purpose and status

This matrix converts the current product concept baseline into traceable requirements and verification plans. It does not claim that a physical product has been built, integrated, tested, field-validated or certified. Dimensions are preliminary targets. Any acceptance values not explicitly quantified here must be baselined through a controlled engineering decision before verification begins.

## 2. Requirements and verification

| Requirement ID | Requirement | Acceptance criteria | Verification method | Required evidence | Current evidence status |
|---|---|---|---|---|---|
| CHA-SYS-001 | Preliminary vehicle envelope | CAD envelope shall record L 2,400–2,800 mm, W 1,350–1,600 mm, H 1,650–1,950 mm with boom stowed; configuration and measurement datums must be explicit. | CAD dimensional inspection against a frozen drawing and revision. | Controlled CAD, dimensioned drawing, inspection record. | Specified; physical dimensions not verified. |
| CHA-AI-001 | Four-class bunch maturity perception | Dataset and classifier interface shall distinguish young/light green, mature/dark green, yellow and brown at bunch level; uncertain/occluded cases must permit abstention. | Expert-labelled holdout evaluation; per-class precision/recall, confusion matrix, calibration and abstention review. | Dataset provenance, label guide, split manifest, evaluation report and error gallery. | Specified; approved training data and model performance not established. |
| CHA-AI-002 | Local-first inference | Core perception and operator review workflow shall function without cloud connectivity; loss of network shall not erase local evidence or silently change model version. | Offline integration test with network disabled; restart and integrity checks. | Test log, software/model hashes, local storage integrity report. | Specified; implementation/test evidence pending. |
| CHA-OPS-001 | Human-reviewed harvest proposal | AI output shall be an advisory proposal containing evidence references, maturity estimate, uncertainty and expiry; operator must approve before any physical harvest action. | Interface/API contract test; negative test for missing approval or expired proposal. | Proposal payloads, approval audit log, negative-test report. | Specified; no physical actuation authority. |
| CHA-MECH-001 | Ground-based no-climb architecture | System concept and operating procedure shall not require a person or robot to climb the coconut tree; access and reach limitations must be recorded. | Design review and task hazard analysis across representative orchard geometry. | Architecture drawing, operating concept, hazard log. | Specified; physical feasibility unvalidated. |
| CHA-REACH-001 | 0–30 m reach research envelope | Reach analysis shall treat 0–30 m as a research parameter; no operational capability claim is allowed without a defined load, wind, stability, deflection and safety envelope. | Kinematic simulation and later instrumented engineering tests across defined load cases; simulation is not physical validation. | Reach study, load-case assumptions, simulation report; later test report. | Proposed research scope; not demonstrated. |
| CHA-SAFE-001 | Independent motion and tool safety | Boom, cutter, lift and mobile-base safety shall be governed by independent safety-rated/hardware controls; AI may not directly issue raw actuator commands. | Architecture review, interface inspection, fault injection and independent safety assessment before physical tests. | Safety architecture, hazard analysis, interface tests, safety validation record. | Specified principle; hardware implementation not established. |

## 3. Common software and AI requirements

| Requirement ID | Requirement | Acceptance criteria | Verification method | Required evidence | Current evidence status |
|---|---|---|---|---|---|
| CHA-CORE-001 | Shared contract compatibility | Product adapter uses versioned Observation, WorldState, ActionProposal and FailureReport contracts; preserves timestamps, provenance, quality, uncertainty and missing/conflicting data. | Schema validation, contract tests and compatibility tests. | Adapter implementation, schema-validation output, compatibility report. | Specified by Shared AI Core; product adapter not yet verified. |
| CHA-CORE-002 | Advisory-only AI boundary | AI may observe, interpret and propose; no direct actuator command or bypass of independent product safety/human authority. | Static/interface audit, negative tests and safety review. | Interface map, negative-test output, hazard review. | Specified principle; product integration not established. |
| CHA-CORE-003 | Offline-first operation | Core status, safety-relevant state and local evidence handling operate without cloud; reconnection never automatically resumes hazardous activity. | Network isolation, reconnect and fault-injection tests. | Test logs, state-transition trace, recovery review. | Specified; product execution not yet verified. |
| CHA-CORE-004 | Abstention and degraded state | Insufficient, stale, invalid or conflicting evidence produces explicit unknown/abstain/degraded state rather than an unsupported confident output. | Negative, stale-data, sensor-loss and conflict tests. | Test fixtures, outputs, error analysis. | Specified; product execution not yet verified. |
| CHA-CORE-005 | Traceable evidence | Every material AI output links to source evidence, model/version, timestamp, quality, uncertainty and operator disposition where applicable. | End-to-end lineage and integrity tests. | Evidence bundle, hash/metadata audit, test report. | Specified; end-to-end product evidence not yet verified. |

## 4. Verification gates

- **V0 — Requirements review:** IDs, assumptions, interfaces, operating domain and measurable acceptance criteria reviewed and approved.
- **V1 — Software verification:** schema, unit, integration, negative, security/privacy and fault-injection tests executed; results retained.
- **V2 — Simulation:** scenario coverage, assumptions, model/version and repeatable results retained. Simulation is not physical validation.
- **V3 — Bench/prototype verification:** calibrated instruments, controlled setup, safety controls and repeatable test records.
- **V4 — Controlled field/closed-course validation:** approved protocol, representative conditions, risk controls, incidents/deviations and independent review.
- **V5 — Compliance/certification:** applicable standards and independent conformity evidence completed where required.

A gate is **not passed** until the required evidence is attached, reviewed and dispositioned. Do not mark a requirement PASS from a proposed design, a document, a generated image or an unexecuted test.

## 5. Change control and ownership

- Requirement IDs are stable; changes require revision history and rationale.
- Product-specific numerical acceptance limits must be approved before a test is considered pass/fail.
- A test record must identify requirement ID, build/commit, hardware and software versions, model/data provenance, setup, operator, date, raw result, deviations and reviewer.
- Safety-critical requirements require independent review; AI model metrics alone cannot establish system safety.
- This matrix is documentation and planning. It does not authorize procurement, hazardous actuation, public-road testing, physical deployment or certification.

## 6. Related baseline

Refer to the product's `PUI89_PRODUCT_CONCEPT_BASELINE_V1.1.md` and the Shared AI Core common contracts and portfolio registry. Keep concept targets, implemented artifacts, test results and validated performance separate.
