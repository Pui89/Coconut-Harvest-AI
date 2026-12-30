# Coconut Harvest AI — GPT Engineering Improvement Package

**Revision:** 1.0  
**Prepared:** 29 December 2026  
**Status:** Engineering implementation package on a working branch; NOT a released design, tested robot, validated AI model, or manufacturing authorization.

## 1. Decisions and scope lock

This package separates two deliverables that must not be conflated:

1. **Coconut AI software (near-term):** local-first appearance analysis, uncertainty/abstention, provenance controls, reproducible CPU evaluation and operator decision support.
2. **Ground-based harvester (long-term):** mobile base, stabilisation, high-reach boom, bunch support/cutting and controlled lowering. It does not climb trees.

The 20 m reach objective is a **feasibility target**. A 30 m image-height research envelope is not a machine reach claim. The machine must not be sized or advertised for either reach until kinematics, structural loads, overturning stability, ground bearing, deflection, wind exposure, retention and guarded tests establish a safe operating envelope.

C01 remains appearance-only. Four visible groups are retained: young_green, mature_green, yellow and brown_aging. Visible colour does not establish biological maturity, internal quality or harvest readiness. Machine-generated labels are pseudo-labels, never independent ground truth. Use UNKNOWN/abstain when evidence is insufficient. No human annotation or manual label correction is part of the locked C01 research method.

## 2. Fix / improve / delete / add decisions

### FIX
- Reconcile older README passages that imply human-reviewed/annotated labels with the locked C01 no-human-annotation method. Human review may approve data rights/provenance and audit system safety, but must not assign or correct C01 class labels.
- Separate historical test reports from current test results; every result must carry date, commit, command, environment, seed and artifact path.
- Correct wording that implies 0–30 m machine reach, validated maturity classification, harvesting capability or proven productivity.
- Mark all candidate sensors, parts, dimensions and performance values as proposed until supported by exact datasheets and calculations.

### IMPROVE
- Add deterministic data manifests, SHA-256 hashes, duplicate/near-duplicate grouping and split leakage checks by orchard/tree/session/source.
- Evaluate four classes and UNKNOWN separately. Report per-class precision/recall/F1, confusion matrix, class counts, abstention coverage/risk, calibration and failure cases. Never publish metrics without a reproducible run.
- Make the vision-to-machine boundary fail-safe: AI proposes; operator confirms; independent safety controller/interlocks govern motion. Loss of timestamp, calibration, localization, communication, sensor health, stability margin or E-stop readiness means safe hold/abort.
- Compare boom concepts using a common requirements matrix before selecting one.

### DELETE / DEPRECATE
- Delete no historical evidence merely because it is old. Retain it with date and status.
- Deprecate unsupported claims, duplicate or contradictory requirements, unused dependencies and unverified component selections only after a traceable review.
- Do not delete research assets, provenance records, test failures or previous design baselines.

### ADD
- A traceable engineering register, feasibility calculations, risk register, verification matrix, non-China BOM evidence and prototype acceptance plan.
- Separate camera/vision calibration from mechanical reachability and safe-cut authorization.
- A controlled bunch-retention/lowering concept; uncontrolled bunch drop is prohibited.
- Service access, inspection intervals, wear parts, field repair, recovery, transport and end-of-life requirements.

### REDUCE
- Reduce custom parts, actuator count, cable complexity, mass, peak power, setup time and tooling only when safety factors and service life remain acceptable.
- Prefer standard non-China-origin components with verified lifecycle and commercial-use rights. Unknown origin is HOLD.
- Keep early tests bench-level and non-cutting; defer expensive tooling and field harvesting until gates pass.

### INCREASE
- Increase verified reach, payload, stability, uptime, throughput and maintainability only through measured engineering evidence.
- Optimize total cost per accepted bunch and per operating hour over service life, not initial purchase price alone.

## 3. Mechanical architecture trade study

Evaluate at least these concepts without prematurely selecting one:

| Concept | Potential advantage | Main risks / evidence required |
|---|---|---|
| Telescopic boom | Compact stowed envelope; potentially long reach | Deflection, buckling, overlap stiffness, cable routing, wind load, tip mass |
| Articulated knuckle boom | Workspace flexibility; can approach bunches around fronds | Joint torque, cumulative deflection, collision/pinch hazards, mass |
| Mast + short articulated head | Potentially lower distal mass | Base height/stability, limited side reach, transport and setup |
| Guyed/stabilised mast | May improve overturning resistance | Anchoring, setup time, orchard soil variability, operator hazards |

Required calculations before architecture freeze:
- 3D workspace and reach envelope from measured tree/bunch positions.
- Static and dynamic load cases including boom self-weight, end-effector, bunch mass, acceleration, braking, wind and emergency stop.
- Joint torque, actuator thermal duty, buckling, bending stress, fatigue and deflection.
- Centre of gravity and tipping margin for every critical boom pose, with outriggers deployed and credible ground slope/soft-soil cases.
- Ground pressure/bearing and mobility on representative orchard terrain.
- Cable/hose routing, pinch/crush zones, guarding and emergency recovery.
- Bunch mass distribution, retention redundancy and controlled lowering path.

Do not assign a rated payload or safe working reach until calculations and staged instrumented tests are complete. No operator may stand beneath a suspended bunch or boom.

## 4. AI, sensing and control architecture

**Perception layer:** RGB camera with verified optics/exposure; optional stereo/depth only after outdoor sunlight/range testing; illumination where practical; camera calibration target and timestamp health checks.

**Localization layer:** calibrated camera-to-base and camera-to-tool transforms; 3D bunch localization with uncertainty; encoder and IMU fusion for machine pose; independent range/limit sensing near the tool. A detected bunch is not automatically reachable.

**Decision layer:** appearance model returns class probabilities, uncertainty and UNKNOWN; operator selects GREEN, YELLOW, BROWN, MIX or ALL; show evidence and confidence. The command selects a decision-support filter, not an actuator action.

**Motion/safety layer:** separate deterministic controller, hardwired E-stop and power isolation, guarded actuators, limit switches, watchdog, load/stability limits and safe-stop states. AI must never directly command a cutter or bypass an interlock. Any stale/missing/contradictory evidence => HOLD/ABORT.

**Data/compute:** local-first, CPU-capable pipeline; no paid API/cloud/GPU dependency. Use only models, weights, libraries and hardware whose origin, licence and commercial rights are verified and compatible with PUI89 policy.

## 5. Whole-bunch handling rule

Default mechanical research target is whole-bunch handling: support the bunch before cutting its shared attachment, make one controlled cut only after all safety and operator gates pass, then lower/secure it. A shared-stem cut cannot selectively detach chosen individual fruits. Individual-fruit selection requires a distinct individually addressable cutting mechanism and separate safety case. The first physical prototype should use a non-cutting dummy end-effector and instrumented load surrogate.

## 6. Non-China sourcing and rights gate

For every component and manufacturing input record: manufacturer legal name, exact part number, manufacturing country, country of origin evidence, supplier, official datasheet, lifecycle, material, certifications/standards evidence, commercial terms and source URL. Check beneficial ownership/control and manufacturing subcontracting where relevant to PUI89's exclusion policy. Unknown or unverifiable origin = HOLD; do not infer origin from seller location or brand nationality.

For images/models/code/CAD record source, creator, exact licence, commercial AI/ML and derivative rights, attribution, retrieval date and SHA-256. Publicly accessible is not equivalent to commercially reusable. China-origin media may be considered only under the user's file-level rights gate; China-origin models, weights, compute, hardware, sensors, components, cloud and platform dependencies remain prohibited.

## 7. Verification gates

| Gate | Exit evidence | Current status |
|---|---|---|
| G0 Requirements | approved use cases, operating environment, constraints, hazard assumptions | OPEN |
| G1 Data and rights | file-level provenance/rights, hashes, no unresolved licence conflicts | OPEN |
| G2 AI baseline | reproducible CPU run, held-out grouped split, metrics and failure report | NOT VERIFIED |
| G3 Mechanical concept | trade study, workspace, load/stability/deflection calculations | NOT VERIFIED |
| G4 Components and origin | exact non-China BOM with datasheets and origin evidence | NOT VERIFIED |
| G5 Electrical/control | schematics, power budget, safety circuit, watchdog/E-stop evidence | NOT VERIFIED |
| G6 Simulation | versioned scenarios, seeds, automatic GT, fault injection and report | NOT VERIFIED |
| G7 Bench prototype | non-cutting instrumented prototype, guarded tests and recovery plan | NOT STARTED / NOT VERIFIED |
| G8 Field trial | approved risk assessment, controlled site, trained operators, test protocol | NOT STARTED / NOT VERIFIED |

A gate cannot pass from a document statement alone. Attach test logs, calculations, CAD revisions, datasheets or signed review evidence as appropriate.

## 8. Cost and manufacturing strategy

Use free/local tools first: FreeCAD for CAD; OpenSCAD for parametric fixtures where useful; Python/OpenCV and CPU-compatible open-source tooling for vision; ROS 2 and Gazebo/Webots only where they add measurable value. Verify each tool's licence and avoid unnecessary dependencies. Do not use GitHub Actions as the main compute path. Prototype sequence: digital feasibility → benchtop sensor/calibration rig → non-cutting arm/load surrogate → guarded mobile platform → controlled field trial. Do not purchase production tooling or build a cutting system before G0–G6 pass.

Cost model must include purchase/fabrication, transport, setup, energy/fuel, labour, maintenance, consumables, downtime, repairs, replacement parts, training and end-of-life. Report cost per bunch and cost per operating hour only from measured data.

## 9. Immediate implementation order

1. Audit README and Thai README for contradictions; retain historical records but mark superseded statements.
2. Run the existing test suite locally/CPU; record exact command and results. Do not infer tests pass from file presence.
3. Validate data manifest, rights gates, hash/duplicate checks and grouped split with synthetic fixtures.
4. Produce AI baseline only if training/data gate passes; otherwise report BLOCKED with reasons.
5. Build FreeCAD concept alternatives and parametric load cases; no dimensions or payload become released until calculations pass.
6. Build a non-China component shortlist with evidence; no guessed manufacturers or origins.
7. Run simulation with automatic geometric ground truth and injected faults; distinguish simulation from physical proof.
8. Assemble one integrated prototype release package only after all evidence is reconciled.

## 10. Status truth

As of this revision, this package is a proposed implementation plan committed to a working branch. It does not mean tests were run, CAD was created, a BOM was verified, a model was trained, or a prototype was built. The existing repository documents scaffolding and candidate architecture; G1–G8 remain open until evidence is attached.
