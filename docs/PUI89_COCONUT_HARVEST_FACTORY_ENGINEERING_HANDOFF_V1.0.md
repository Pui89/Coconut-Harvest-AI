# PUI89 Coconut Harvest AI — Factory Engineering Feasibility & Handoff

**ID:** PUI89-CH-FACTORY-001 | **Version:** 1.0 | **Status:** PRELIMINARY — FEASIBILITY / ENGINEERING RFQ ONLY

## 1. Factory request
Assess the feasibility of a ground-based mobile high-reach coconut bunch harvesting machine. Return a proposed architecture, missing-input list, engineering work plan, non-binding NRE/prototype/tooling/test quotation and schedule. This is not a production release or purchase order.

## 2. Product boundary
Two separate tracks must not be confused:
- Near-term software: local-first coconut visible-appearance assessment and harvest-planning decision support. It does not control a robot or authorise a cut.
- Longer-term machine: ground-based mobile platform with an articulated high-reach boom. **It must not climb the tree.** One ground position may serve adjacent trees only if the measured reach, stability, clearance and safe operating envelope permit it.

The intended harvest unit is one whole bunch per cut unless a separately engineered individual-fruit system is proposed. A common-stem cut cannot selectively detach only selected fruits. No unattended cutting.

Appearance classes (Light Green, Dark Green, Yellow, Brown) are visual observations only; uncertain/occluded cases are UNKNOWN. They do not prove biological maturity or harvest suitability.

## 3. Proposed machine subsystems
- Mobile base: wheeled or tracked architecture selected from orchard access, soil, slope, rut, mud and ground-pressure analysis.
- Stabilisation: low centre of gravity; engineered outriggers/supports if required; load-moment protection and interlocks.
- Boom: articulated/telescopic or justified alternative; define stowed envelope, working envelope, deflection, fatigue, wind limits and load chart.
- End effector: bunch support/retention plus guarded cutting mechanism, fail-safe hold/release and controlled lowering.
- Power: compare petrol, battery-electric or hybrid from duty-cycle, energy, thermal, noise, emissions and service analysis. No topology selected.
- Operator controls: hold-to-run/dead-man control, emergency stop, safe state, manual recovery and independent safety circuit.
- Sensors: camera/ranging for operator assistance only; perception cannot replace physical limits or safety interlocks.

## 4. Inputs required before CAD freeze
Factory and PUI89 must define orchard row spacing; tree/canopy geometry; ground slope and bearing; access width; overhead hazards; wind/weather; target bunch mass/dimensions/attachment geometry; acceptable fruit damage; reach and duty cycle; transport envelope; ground pressure; turning radius; boom kinematics and joint loads; cutting force; retention load; exclusion zone; power budget; thermal limits; corrosion/ingress exposure; service intervals and operator ergonomics.

Calculate and document boom buckling/deflection/fatigue, machine overturning margin, support reactions, chassis loads, cutter forces, retention loads, dropped-object hazards and emergency recovery. Do not invent dimensions, reach, payload, productivity or fuel-consumption ratings. The 0–30 m ambition is a research challenge, not a released specification.

## 5. Required factory deliverables
1. Site/mission questionnaire and ODD proposal.
2. At least two architecture options and a documented trade study.
3. Full CAD/native assembly, STEP, dimensioned PDF/DXF drawings, datums, tolerances and GD&T as required.
4. Kinematic, structural, stability, boom-load, fatigue and thermal calculations.
5. Preliminary hazard analysis and safety-function concept.
6. Electrical schematics, wiring, connectors/pinouts, power budget and control architecture.
7. Draft BOM with exact manufacturer, MPN, material grade, quantity, datasheet, lifecycle status, actual country of origin, manufacturing site and sub-tier traceability.
8. Prototype build plan, tooling/fixtures, assembly work instructions, inspection plan and non-binding quotation.
9. Requirements-linked verification plan with instruments, proposed acceptance criteria, sample sizes and report templates.
10. Service/maintenance plan, wear parts, spare parts and operator training requirements.

## 6. Safety and staged testing
Analyse overturning, boom failure, dropped bunch, cutting injury, pinch/crush, unintended motion, loss of power/communications, emergency stop, operator visibility, transport and environmental exposure. Test component bench → unloaded kinematics → restrained load → dummy bunch retention/cutting → supervised orchard pilot. Define exclusion zones and stop criteria before testing.

## 7. China-free procurement
No China-origin raw materials, metals, polymers, components, subassemblies, machinery, tooling, production inputs or critical consumables. Verify actual manufacturer and origin at line-item/sub-tier level; exporter location or relabelling is not origin evidence. Missing evidence = HOLD / NOT VERIFIED. No substitution without written engineering approval.

## 8. RFQ reply
Return scope, assumptions/questions, proposed architecture, deliverable schedule, engineering/NRE, prototype quantity and price, tooling, test costs, lead time, warranty/service, origin-evidence plan and exclusions. Separate design, parts, fabrication, assembly, software, testing, certification and shipping.

**Release boundary:** feasibility and engineering-services RFQ only. No fabrication release, part purchase, field operation or performance claim until requirements, site inputs, CAD/calculations, safety review, BOM and test plan are approved.

**Thai:** เอกสารนี้ให้โรงงานประเมินความเป็นไปได้เท่านั้น ต้องสำรวจสวนและคำนวณระยะเอื้อม น้ำหนักทะลาย ความมั่นคงของบูม แรงตัด ระบบยึดทะลาย และความปลอดภัยก่อนผลิต ห้ามเดาค่าหรือเปลี่ยนชิ้นส่วนเอง

**STOP — DO NOT GUESS:** raise a Technical Query for every missing or conflicting value.