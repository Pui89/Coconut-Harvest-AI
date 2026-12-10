# Coconut Harvest AI — Hardware & Technical Readiness

**Document status:** SPECIFIED / proposed engineering handover baseline.  
**Product maturity:** Concept and software/architecture work only unless a linked, dated evidence record explicitly proves otherwise.  
**Last updated:** 2026-12-10  
**Owner:** PUI89

> This document prepares a structured engineering discussion. It does not claim a manufactured prototype, integrated hardware, completed physical testing, regulatory approval, certification, production readiness or customer validation.

## 1. Product scope and boundary

Local-first coconut maturity assessment and human-reviewed harvest decision support; later ground-based high-reach boom harvester concept. No tree climbing.

**In scope:** requirements, interface contracts, software integration planning, simulation, bench-test planning, evidence capture, safety analysis and partner co-design.

**Out of scope until separately approved:** production release, unattended operation, safety-critical autonomous actuation, certification claims, manufacturing commitments and any capability not supported by evidence.

## 2. System contract

The product adapter shall use the shared PUI89 contract vocabulary:

- **Observation:** timestamped, source-identified sensor/input record with units, calibration/version, quality flags and provenance.
- **WorldState:** derived state with confidence/uncertainty, freshness, missing-data flags and traceable evidence references.
- **ActionProposal:** advisory proposal with rationale, preconditions, risk class, expiry and required human approval. It is not an actuator command.
- **FailureReport:** fault code, severity, detected-at time, affected component, last safe state, diagnostic evidence and recovery eligibility.

Product-specific mapping:

Observation: orchard RGB/depth imagery, camera calibration, optional weather/context and operator-selected harvest class. WorldState: bunch detections, four visible colour classes (light green, dark green, yellow, brown), 3D position/confidence, occlusion and orchard context. These are visual maturity classes for bunch-level assessment, not cultivar or DNA selection. ActionProposal: ranked review/harvest recommendation only; operator authorises any physical harvest. FailureReport: blur, occlusion, low light, calibration drift, uncertain class, missing depth, comms/power fault.

**Interface requirements:** version every schema; reject malformed, stale or out-of-range values; preserve units and coordinate frames; log schema/model/config versions; fail closed on unknown fields for safety-relevant decisions. The independent hardware safety controller—not the AI model—owns actuator interlocks.

## 3. Architecture and hardware handover

Proposed flow: sensors / operator input → validated Observation → perception and state estimation → WorldState with uncertainty → policy and safety gate → ActionProposal → human approval / independent controller → hardware interface. FailureReport and immutable test logs are available at every stage.

Partner deliverables to define jointly:
- Block diagram, electrical architecture and interface-control document (ICD).
- Mechanical envelope, mounting datums, CAD, tolerances and service clearances.
- BOM with manufacturer, part number, lifecycle status, origin, commercial-use rights and approved alternatives.
- Connector, voltage/current, peak/inrush, grounding, EMC and protection specifications.
- Mass budget, centre of gravity, payload, structural loads and fastener strategy.
- Power budget by operating mode, battery protection and charging requirements.
- Thermal budget, cooling path, ambient limits and derating strategy.
- Sensor placement, field of view, calibration, synchronisation and environmental protection.
- Maintenance, diagnostics, replaceable modules and safe isolation procedure.

### Open engineering register (TBD)

- [ ] Boom reach and geometry (0–30 m is an ambition, not verified)
- [ ] stabiliser/outrigger footprint
- [ ] machine mass and axle loads
- [ ] power/thermal budget
- [ ] arm payload and end-effector forces
- [ ] camera baseline and sensor mounting
- [ ] orchard slope/soil limits
- [ ] tree spacing and basket/bin interfaces
- [ ] emergency stop and guarded cutting design.

No TBD value may be silently converted into a verified specification. Each closure requires owner, rationale, revision, evidence and approval.

## 4. Evidence and verification plan

Four-class maturity confusion matrix and per-class precision/recall; mixed-bunch and ambiguous-colour abstention; bunch detection/counting; calibrated 3D localisation error; day/shade/backlight/rain/dust; grass/weed and occlusion; camera/depth dropout; calibration drift; operator confirmation; offline capture/inference/logging; simulated reach/collision envelopes. Physical cutting/collection tests require separately approved guarded test rig and qualified supervision.

Every test record must include: test ID; requirement ID; date; hardware/software/model/config revision; dataset and licence/provenance where applicable; environment; procedure; sample count; raw results; metrics; failures and exclusions; operator/reviewer; limitations; reproducibility instructions.

**Evidence labels**
- **SPECIFIED:** requirement or interface documented.
- **PROPOSED:** candidate design or test plan, not executed.
- **SIMULATED:** simulation only; identify simulator, assumptions and version.
- **IMPLEMENTED:** code or configuration exists; not proof of correctness.
- **TESTED:** execution evidence exists; state test level and result.
- **VALIDATED:** acceptance criteria and independent review satisfied for the stated scope.
- **CERTIFIED:** only when a named competent body has issued applicable certification.
- **NOT YET VERIFIED:** no adequate evidence supplied.

Never report a metric without its dataset, split, sample count, calculation method and run identifier. Keep training, validation and final test sets separated by source/subject/site/time as appropriate; prevent near-duplicate leakage. Unknown origin, licence or commercial-use status means HOLD, not permission.

## 5. Safety, privacy and fault handling

No climbing; no autonomous cutting. AI proposes, operator confirms; independent safety controller owns actuator interlocks, emergency stop, safe hold and restart. Cutting tool must remain disabled on uncertainty, sensor fault, human presence in exclusion zone, unstable base or lost comms. No restart solely because connectivity returns.

Minimum state machine: **NORMAL → DEGRADED → SAFE HOLD / ABSTAIN → HUMAN INSPECTION → MANUAL RESET → CONTROLLED RESTART**. No automatic restart after safety-relevant fault, E-stop, actuator fault or communications recovery. Record the cause and require explicit authorised reset.

Fault injection must cover sensor missing/stuck/noisy/out-of-range, timestamp drift, stale data, conflicting sensors, compute overload, storage full, low voltage, thermal limit, communication loss, corrupted message and model/config mismatch. Verify safe outputs and diagnostic completeness.

Privacy controls: data minimisation, explicit purpose and zone permissions, local-first processing where feasible, retention limits, access control, encryption where applicable, and documented deletion. No covert capture or remote activation outside explicit user-authorised operation.

## 6. Offline readiness — OFF-01 to OFF-15

| ID | Scenario | Required expected behaviour | Status |
|---|---|---|---|
| OFF-01 | Cold start without internet | Local startup or explicit unavailable state | NOT YET VERIFIED |
| OFF-02 | Inference without cloud | Local path only; no hidden network dependency | NOT YET VERIFIED |
| OFF-03 | DNS/network unavailable | No crash; bounded retry / clear status | NOT YET VERIFIED |
| OFF-04 | Network lost mid-task | Safe hold / advisory-only fallback | NOT YET VERIFIED |
| OFF-05 | Network restored | No automatic hazardous resume | NOT YET VERIFIED |
| OFF-06 | Missing optional sensor | Mark missing; degrade or abstain | NOT YET VERIFIED |
| OFF-07 | Required sensor missing | Block dependent decision | NOT YET VERIFIED |
| OFF-08 | Stale/out-of-order samples | Reject or quarantine with reason | NOT YET VERIFIED |
| OFF-09 | Low battery / power interruption | Preserve safe state and logs where possible | NOT YET VERIFIED |
| OFF-10 | Storage full | Controlled stop; no silent evidence loss | NOT YET VERIFIED |
| OFF-11 | Process restart | Restore only verified safe configuration | NOT YET VERIFIED |
| OFF-12 | Model/config unavailable | No unapproved substitute model | NOT YET VERIFIED |
| OFF-13 | Clock/time unavailable | Mark uncertain time; preserve monotonic ordering | NOT YET VERIFIED |
| OFF-14 | Corrupt input/log | Reject, report and preserve diagnostics | NOT YET VERIFIED |
| OFF-15 | Recovery after fault | Human-authorised reset and controlled restart | NOT YET VERIFIED |

## 7. Standards and regulatory planning

Create a market-specific applicability matrix with standard title, edition, jurisdiction, product classification, relevant clauses, responsible compliance owner, evidence required and competent assessment body. Candidate frameworks may include ISO 12100 (machinery risk assessment), IEC 60204-1 (electrical equipment of machinery), ISO 13849-1 / IEC 62061 (safety-related control systems), ISO 21448 / ISO 26262 / UN vehicle regulations where applicable to road vehicles, ISO 27001 / IEC 62443 where applicable to information/industrial cybersecurity, and ISO/IEC 23894 / NIST AI RMF for AI risk management. Applicability must be determined by qualified specialists; listing a standard is not evidence of compliance.

## 8. Partner discussion and IP controls

**Requested partner contribution:** review architecture and requirements; identify feasibility gaps; propose CAD/electrical/mechanical design; estimate prototype scope, lead time, test equipment and costs; define validation plan and acceptance criteria. No purchase, cloud service, paid compute or manufacturing commitment is authorised by this document.

Before exchanging confidential design files, agree written scope, background IP, foreground IP ownership, licences, permitted use, confidentiality, data rights, publication, export controls, security, costs, deliverables, change control and termination. PUI89 retains its brand and core technology/IP unless a separately signed agreement expressly states otherwise. No implied assignment or exclusivity.

## 9. Partner handover checklist

- [ ] One-page product brief and intended use agreed.
- [ ] System block diagram and interface contract reviewed.
- [ ] Mechanical/electrical envelope and TBD register reviewed.
- [ ] Mass, power, thermal and sensor budgets assigned owners.
- [ ] Hazard analysis and safety boundary reviewed by competent engineer.
- [ ] Verification plan, test fixtures and acceptance criteria agreed.
- [ ] Dataset/model/software provenance and commercial rights checked.
- [ ] Offline and fault-injection plan agreed.
- [ ] Serviceability, diagnostics, maintenance and training requirements reviewed.
- [ ] IP, confidentiality, cost and change-control terms signed.
- [ ] Prototype scope and stop/go gate approved in writing.

## 10. Current readiness snapshot

| Area | Current status |
|---|---|
| Product scope / concept | SPECIFIED (subject to product baseline) |
| Hardware architecture / detailed CAD | NOT YET VERIFIED unless linked evidence exists |
| Mass / power / thermal budgets | TBD / NOT YET VERIFIED |
| Interface contract | SPECIFIED here; implementation requires verification |
| Software tests / benchmarks | Only claim with linked run evidence |
| Physical prototype / bench tests | NOT CLAIMED by this document |
| Safety analysis / independent controller | Requirements specified; implementation NOT YET VERIFIED |
| Offline OFF-01–OFF-15 | Test plan specified; all NOT YET VERIFIED |
| Certification / regulatory approval | NOT CLAIMED |

## 11. Change control

Record each change with issue/requirement ID, author, date, rationale, affected interfaces, safety impact, evidence impact and reviewer approval. Changes to intended use, actuator authority, sensor type, operating envelope or safety boundary require renewed hazard review. This document is a living baseline; product-specific approved requirements take precedence only when formally versioned and reviewed.

**Related standard:** [PUI89 Shared AI Core — Hardware & Technical Readiness Standard](https://github.com/Pui89/PUI89-Shared-AI-Core/blob/main/docs/HARDWARE-TECHNICAL-READINESS-STANDARD.md)
