# Coconut Harvest AI — Non-Cutting Prototype Verification Plan v0.1

**Status: TEST PLAN DRAFT / NOT AUTHORISED TO BUILD OR ENERGISE.**
Applies only to a guarded, non-cutting instrumented bench/ground demonstrator with a dummy bunch cradle and calibrated load surrogate. No blade, live tree, autonomous motion or field operation.

## Test governance
Every test requires an approved risk assessment, competent test lead, exclusion zone, calibrated instruments, emergency stop, mechanical restraint where appropriate, and documented stop criteria. Numeric loads, speeds, tolerances and acceptance limits must be derived from the released design calculations and risk assessment; they are intentionally not invented in this draft. If any input is unknown, the test is HOLD.

## Staged test matrix
| ID | Stage | Method / evidence | Acceptance basis | Current state |
|---|---|---|---|---|
| T00 | Design review | Requirements traceability, hazard analysis, released revision set | All critical hazards have controls and owners; no unresolved safety-critical TBD | HOLD |
| T01 | Incoming material | Certificates, MPN, COO, batch/heat traceability, visual inspection | Exact approved BOM, Non-China origin evidence, no substitutions | HOLD |
| T02 | Dimensional inspection | Measure datum geometry, mast alignment, interfaces, fasteners and welds | Released 2D drawings and tolerances | HOLD |
| T03 | Static stability | Instrumented load surrogate at approved positions, measure foot reactions/settlement/tilt | Calculated stability margins and soil/floor bearing limits met | HOLD |
| T04 | Structural proof | Restrained, incremental static loading under independent engineering supervision | Approved proof factor, strain/deflection limits, no permanent set or damage | HOLD |
| T05 | Holding/braking | Power-loss and commanded-stop holding tests on restrained stand | No uncontrolled motion; brake holding limits from released design | HOLD |
| T06 | E-stop / isolation | Hardwired E-stop, energy isolation and restart prevention | Defined safe state, verified stop time/energy isolation and deliberate reset | HOLD |
| T07 | Fault injection | Sensor unplug, invalid depth, stale timestamp, comm loss, watchdog timeout | System enters HOLD/UNKNOWN; no actuator enable or stale command | HOLD |
| T08 | Localisation | Calibrated target at surveyed XYZ positions/orientations; repeated trials | Error and uncertainty coverage meet frozen requirement on independent data | HOLD |
| T09 | Load retention | Dummy bunch/load surrogate through grasp/support/lower cycle | No drop, uncontrolled slip or unsafe release; instrumented force limits met | HOLD |
| T10 | Recovery | Power loss, jam, brake fault simulation and manual recovery | Recovery without entering crush/pinch zone or defeating safety interlocks | HOLD |
| T11 | Thermal/electrical | Sustained duty at defined load, current, temperature and insulation tests | Component datasheet and applicable safety limits met | HOLD |
| T12 | Environmental | Dust, rain/splash, vibration and temperature exposures appropriate to declared use | Declared environmental envelope verified; ingress claims only after test | HOLD |
| T13 | Serviceability | Replace wear items, inspect joints, cable routing, lockout/tagout | Maintenance tasks safe, repeatable and documented | HOLD |
| T14 | Release review | As-built BOM, drawings, deviations, raw logs, calibration certificates and signatures | All critical gates closed; independent review accepted | HOLD |

## Required raw evidence
- Serialised as-built BOM and material certificates with origin traceability.
- Calibrated instrument IDs, calibration validity and measurement uncertainty.
- Test setup drawings, photographs/video, environmental conditions and operator names/roles.
- Raw time-series data, analysis scripts, pass/fail decisions and deviations.
- E-stop, isolation, braking, fault-injection and recovery event logs.
- Non-conformance records and approved engineering dispositions.
- Final revision, maintenance and safe recovery instructions.

## Stop criteria
Stop and make the system safe on unexpected movement, excessive deflection, anchor/foot settlement, loss of load retention, brake slip, smoke/overheating, electrical fault, sensor disagreement, communications loss without safe state, unexpected restart or any person entering the exclusion zone.

## Release boundary
Passing this bench plan does not authorise live harvesting, operation at 20 m, autonomous actuation, operation near people, certification or production. Those require separate design validation, field risk assessment and applicable conformity work.
