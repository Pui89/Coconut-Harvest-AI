# PUI89 Product Pre-Manufacturing Readiness Standard (PMRS)

**Purpose:** final engineering and commercial evidence gate before authorising a production-intent prototype, pilot build or manufacturing release. This is a readiness framework, not evidence that the product has passed it.

**Product:** Coconut Harvest AI
**Current status:** NOT READY / NOT VERIFIED unless an evidence record explicitly demonstrates otherwise.
**Scope boundary:** Software-only first release must be separated from the later physical harvesting machine. No claims of biological maturity, internal quality or harvest readiness from appearance-only classes.

## 1. What “ready before production” means

A product is not production-ready merely because a CAD model, concept render, software demo, BOM draft or test plan exists. Every critical requirement must be measurable, traceable to a controlled design revision, verified by an appropriate method, and supported by retained evidence. Open safety, legal, supply-chain or critical reliability issues block release.

## 2. Mandatory readiness dimensions

| ID | Dimension | Minimum evidence required |
|---|---|---|
| PM-01 | Intended use & users | User groups, use cases, misuse, operating environment, excluded uses, foreseeable misuse and product boundary |
| PM-02 | Size & packaging | Overall dimensions, mass, payload/loads, clearances, envelope, centre of gravity, access, transport/storage and interface drawings |
| PM-03 | Value & usefulness | Validated user problem, measurable user benefit, usability study, competitor/alternative comparison, willingness-to-pay evidence; no unsupported market claims |
| PM-04 | Functional completeness | Requirements-to-function matrix, end-to-end workflows, interfaces, operating modes, degraded modes and acceptance tests |
| PM-05 | Performance | Measurable output, throughput, speed, range, accuracy, latency, efficiency or other product-specific KPIs with test conditions |
| PM-06 | Stability & structural integrity | Load cases, strength, stiffness, fatigue, tip/roll/overturning, vibration, thermal and environmental analysis as applicable |
| PM-07 | Tolerances & fit | Dimensioned drawings, datum scheme, GD&T/tolerance stack, fits/clearances, material/finish specs, assembly allowances and inspection methods |
| PM-08 | Reliability & durability | Mission profile, duty cycle, life targets, cycle tests, wear-out items, environmental ageing, failure-rate evidence and confidence/limitations |
| PM-09 | Fault handling & recovery | FMEA/FMECA or equivalent, fault detection, containment, safe state, manual override, emergency stop where relevant, recovery procedures, backup/restore and post-fault checks |
| PM-10 | Safety & human factors | Hazard analysis, risk reduction, guarding, ergonomics, foreseeable misuse, emergency procedures and residual-risk acceptance by accountable reviewers |
| PM-11 | Cybersecurity & privacy | Threat model, secure boot/update where applicable, access control, data minimisation, retention/deletion, vulnerability handling and privacy controls |
| PM-12 | Serviceability & maintainability | Service access, replaceable modules, tools, maintenance intervals, diagnostics, repair instructions, spare parts, repair time and end-of-life handling |
| PM-13 | Manufacturability & assembly | DFM/DFA review, process flow, tooling/fixtures, assembly sequence, critical process controls, inspection plan, yield/rework assumptions and pilot build plan |
| PM-14 | BOM & supply-chain integrity | Exact manufacturer/part number, revision, material, origin of part and upstream inputs, ownership/control screening, supplier capability, lifecycle status, licence and certificates |
| PM-15 | Quality & configuration control | Approved drawings/specs, revision control, serial/lot traceability, incoming/in-process/final inspection, nonconformance and change control |
| PM-16 | Regulatory & standards | Target markets, product classification, applicable laws/standards, test reports, technical file, labels/manuals and required declarations/approvals |
| PM-17 | Economics & lifecycle value | Quoted BOM, manufacturing labour/overhead, tooling, logistics, warranty, service, energy/consumables, end-of-life cost, target price and margin sensitivity |
| PM-18 | Packaging, logistics & deployment | Shipping protection, storage conditions, installation/commissioning, transport constraints, battery/fuel shipping requirements and field deployment |
| PM-19 | Sustainability & materials | Material declarations where required, repairability, recyclability, hazardous-substance requirements and end-of-life plan |
| PM-20 | Customer & field validation | Representative users, representative environment, acceptance criteria, usability, reliability, feedback closure and limitations statement |

## 3. Requirement and evidence record — required for every critical item

Use one row per requirement. Do not leave acceptance criteria as “good”, “stable”, “fast” or “durable”.

| Field | Required content |
|---|---|
| Requirement ID | Stable unique identifier |
| Requirement | One testable statement, with units and operating conditions |
| Criticality | Safety / legal / critical function / major / minor |
| Source | User need, regulation, standard, interface or engineering analysis |
| Design reference | CAD/drawing/software/BOM revision |
| Verification method | Inspection / analysis / demonstration / test |
| Acceptance criteria | Numeric or objectively observable pass/fail condition approved before testing |
| Test conditions | Setup, environment, load, sample count, duration, instruments and calibration |
| Result | PASS / FAIL / NOT TESTED / NOT APPLICABLE with rationale |
| Evidence | Raw data, photographs, logs, report, instrument calibration and SHA-256 |
| Owner & reviewer | Responsible engineer and independent reviewer |
| Deviation / corrective action | Defect, containment, root cause, corrective action and retest |

## 4. Mandatory engineering analyses

Complete the applicable analyses before design freeze: dimensional and tolerance stack-up; mass/centre-of-gravity and load budget; structural and fatigue load cases; thermal and energy/power budget; electrical protection; stability/traction/braking; environmental sealing; human factors; FMEA/FMECA; cybersecurity threat analysis; serviceability; DFM/DFA; and costed BOM. Mark genuinely inapplicable analyses with a reason and reviewer.

## 5. Verification, validation and production gates

- **G0 — Product definition:** intended users, use cases, operating envelope, market, legal classification and exclusions approved.
- **G1 — Requirements baseline:** measurable requirements, KPIs, acceptance criteria, risk register and traceability matrix approved.
- **G2 — Design freeze candidate:** controlled CAD/drawings, tolerance scheme, architecture, software baseline, material specifications and costed BOM complete.
- **G3 — Engineering verification:** analysis and component/subsystem/system tests pass; failures closed or formally dispositioned without unacceptable residual risk.
- **G4 — Product validation:** representative users and environments demonstrate intended use, value, usability, reliability and recovery performance.
- **G5 — Production readiness:** pilot build, process validation, supplier qualification, inspection/control plan, traceability, manuals, service/spares, packaging, regulatory technical file and change control complete.

**Release rule:** G0–G5 must be signed off by accountable competent reviewers. No unresolved unacceptable safety risk, legal blocker, critical requirement failure, unknown critical material origin, unapproved critical supplier or uncontained cybersecurity vulnerability. A paper checklist alone cannot pass a gate.

## 6. PUI89 supply-chain and cost constraints

- Zero-cost/open-source engineering tools are preferred during development; no paid API/cloud/subscription is assumed.
- No debt or purchase commitment is implied by this plan.
- Chinese-origin materials, components, parts, subassemblies, equipment and manufacturing inputs are prohibited under PUI89 policy. Also screen ownership/beneficial control, parent entities, joint ventures and strategic/manufacturing partnerships.
- Country-of-origin claims require evidence and upstream traceability. Unknown or incomplete provenance = HOLD / NOT VERIFIED. A complete document set is only eligible for human review; it is not automatic supplier approval.
- Require commercial-use rights and lawful licences for software, models, datasets and design assets.

## 7. Status vocabulary

PROPOSED → DOCUMENTED → IMPLEMENTED → TESTED → VERIFIED → VALIDATED → RELEASED.
Use NOT VERIFIED where evidence is absent. Never promote status based only on a plan, simulation, concept render or unexecuted test source.

## 8. Product-specific acceptance programme

1. Software-only first release must be separated from the later physical harvesting machine. No claims of biological maturity, internal quality or harvest readiness from appearance-only classes.
2. For the future ground-based boom: validate reach/workspace across orchard geometry, ground bearing pressure, slope limits, stabilisation loads, wind limits, bunch mass envelope, controlled cutting/lowering, exclusion zones, guarding, emergency stop and operator visibility.
3. Field validation must cover varieties, lighting, weather, occlusion, mixed stages, camera variation and domain shift. Low-confidence or unknown cases must abstain and request human review.
4. Before any physical release: validate boom loads/deflection/fatigue, overturning, dropped-load hazards, tool guarding, transport stability and safe maintenance.

## 9. Current release disposition

**Manufacturing release: NOT AUTHORISED.** This document creates the checklist and evidence structure only. It does not establish final dimensions, tolerances, performance, cost, safety, certification, customer demand, supplier approval or production readiness. All unknown numeric limits remain TBD until requirements, benchmark evidence, calculations and competent review establish them.
