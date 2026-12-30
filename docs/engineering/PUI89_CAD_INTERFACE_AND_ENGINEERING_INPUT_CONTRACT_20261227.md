# Coconut Harvest AI — CAD Interface & Engineering Input Contract

**Revision:** 0.1 · **Date:** 2026-12-27 · **Status:** IMPLEMENTED DOCUMENT / NOT ENGINEERING-APPROVED

## 1. Purpose
Define the minimum controlled information required before a parametric CAD assembly is treated as a product design rather than a visual placeholder. This workstream follows PUI89 360° Engineering: Research → Design → Simulation → Prototype → Testing → Manufacturing → Maintenance → End of Life. P0 priorities are Safety-by-Design and Cybersecurity-by-Design.

## 2. Product baseline
0–20 m product scope only; not proven mechanical reach. All physical dimensions, mass, stability and payload TBD.

All dimensions and mass values above are planning constraints only. They are not measured geometry, verified payload, allowable loads, performance results or manufacturing dimensions. Preserve the source, revision, units, uncertainty and approval state for every value.

## 3. Coordinate system and datum rules
- Units: mm, kg, N, N·m, V, A, W and degrees.
- Global axes: X = width/transverse; Y = length/depth/longitudinal (forward direction must be explicitly marked); Z = vertical up.
- Proposed origin: ground-plane projection of nominal product centreline at primary structural datum. Do not freeze until architecture review.
- Provisional datums: A = primary structural mounting plane; B = longitudinal centre plane; C = transverse reference plane.
- Every interface records parent datum, XYZ offset, orientation, mounting pattern, tolerance, fastener specification, design load, keep-out volume, service-removal direction and evidence reference.
- No guessed holes, brackets, motors, batteries, sensors, joints or load-bearing solids. Use labelled reference geometry until exact part data is approved.

## 4. Product-specific interface map
mobility base; mast/reach stages; guarded cutter; bunch capture/lowering; power routing; height/pose sensors; operator station; E-stop

## 5. Mandatory component input register
Each physical component requires a unique Component_ID and subsystem; manufacturer and exact MPN; controlled datasheet revision and page; native CAD/STEP/drawing revision and SHA-256; verified dimensions/mass/tolerances; mounting pattern and mechanical loads; electrical voltage/current/connectors/polarity; torque/speed/power/efficiency or sensor range/accuracy as applicable; thermal, ingress, vibration and shock limits; manufacturing country/site evidence; ownership/control review; commercial-use/modification/AI-training rights where applicable; and disposition (PROPOSED, DISCOVERED, SCREENED, APPROVED, REJECTED or HOLD).

**Missing or conflicting mandatory field = HOLD. Do not freeze CAD or BOM.**

## 6. CAD assembly structure
Create independently suppressible subsystem groups:
1. 00_REFERENCE_DATUMS
2. 01_PRIMARY_STRUCTURE
3. 02_MOBILITY_OR_RUNNING_GEAR
4. 03_POWER_AND_ENERGY
5. 04_COMPUTE_AND_CONTROL
6. 05_SENSORS_AND_USER_INTERFACES
7. 06_HARNESS_AND_CONNECTORS
8. 07_ENCLOSURES_AND_SERVICE
9. 08_SAFETY_SYSTEMS
10. 99_KEEP_OUT_AND_SERVICE_VOLUMES

Every CAD object must carry Component_ID, Evidence_Ref, Source_Revision, Design_Status, Mass_Source and Approval_State (or equivalent metadata). Reference-only geometry must be labelled REFERENCE_ONLY_NOT_FOR_MANUFACTURE. Never use an illustrative placeholder in a mass-properties or manufacturing BOM calculation.

## 7. Verification gates
- G1 coordinate system and envelope reconciled against controlled native CAD/drawing.
- G2 complete datasheets and origin, ownership/control and rights evidence.
- G3 interference, clearance, tolerance-stack and service-removal review.
- G4 mass properties, centre of gravity and load paths calculated from actual components.
- G5 structural strength, fatigue, vibration and impact assessment appropriate to product.
- G6 electrical protection, thermal management, ingress and EMC/EMI review.
- G7 hazard analysis, fail-safe states, emergency isolation and human authority.
- G8 manufacturing, assembly, repairability and lifecycle review.
- G9 independent verification with test procedure, raw data, calibration and signed result.

Documentation alone does not pass a gate. Missing evidence = NOT VERIFIED.

## 8. Product-specific stop conditions
Reachability NOT VERIFIED. Missing or uncertain pose, height, stability, clearance, sensor health or approval means SURVEY_ONLY / SAFE_HOLD / ABORT_NO_CUT.

Across all products, missing, stale, contradictory or out-of-range safety-critical inputs must produce safe hold or abort. AI inference cannot override physical interlocks or human authority.

## 9. Next engineering deliverables
- Controlled native CAD and neutral STEP exports generated only from verified source inputs.
- Interface Control Drawing with datums and tolerances.
- Completed component register with evidence references and SHA-256.
- Mass-properties and centre-of-gravity report based on actual components.
- Interference/clearance and serviceability report.
- Hazard log and verification matrix with objective evidence.
- Change log linking each changed parameter to source and approval.

## 10. Evidence declaration
**Implemented:** this product-specific interface contract and input requirements are committed on a review branch.

**Not yet verified:** native assembly generation, CAD execution, component fit, mass properties, simulation, tests, prototype, performance, manufacturing, certification and field validation.

No paid services, purchases, cloud compute or GitHub Actions are required or triggered by this documentation change.
