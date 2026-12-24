# Coconut Harvest AI — Rubber Crawler, Stability & Ditch-Crossing Engineering Specification

**Document ID:** PUI89-CHAI-MECH-CRAWLER-001  
**Revision:** 0.1 — concept requirements  
**Status:** PROPOSED / NOT YET VERIFIED  
**Applies to:** Ground-based Coconut Harvest AI mobile harvesting platform

## 1. Design intent

Specify a low-ground-pressure mobile base for wet clay, soft orchard soil and shallow drainage-ditch environments. The harvesting architecture remains ground-based: it does not climb coconut palms. The tracked chassis is intended to carry a high-reach articulated boom, but mobility, boom reach and harvesting stability are separate engineering problems and require separate evidence.

## 2. Candidate architecture

- Two independently driven rubber crawler assemblies with replaceable agricultural tread, guarded rollers and serviceable tensioning.
- Longitudinal track contact length and track width selected from measured gross mass, soil bearing capacity, slope, turning requirements and transport envelope.
- Raised/angled front track approach geometry to reduce snagging on bunds and ditch edges; approach angle is a parameter to be measured from the final geometry, not a current performance claim.
- Battery and primary power components mounted as low as practical within the chassis; heavy components placed symmetrically where feasible.
- High-reach boom mounted near the chassis centreline. Boom slew, extension, payload and wind/environmental limits must be interlocked with stability monitoring.
- Deployable hydraulic or electromechanical outriggers with load sensing and positive stow/deploy confirmation. Outrigger pads must be placed on verified bearing ground and outside unstable ditch shoulders.
- Independent parking/service brake and fail-safe stop state; crawler motor torque alone is not accepted as a parking brake.

## 3. Preliminary dimensional targets — not released specifications

| Parameter | Preliminary target / requirement | Engineering note |
|---|---|---|
| Minimum ground clearance | 350–500 mm target band | High clearance can raise CG and reduce stability. Validate against belly-clearance needs, chassis height and boom loads; do not treat the upper value as mandatory. |
| Track type | Rubber crawler | Select compound, width, pitch and tread after soil and load measurements. |
| Ground pressure | Minimise; calculate from actual loaded mass and effective contact area | First-order static estimate: mass × gravity ÷ total effective track contact area. Include load transfer, sinkage and dynamic effects in validation. |
| Front approach geometry | Upward/rounded leading profile | Record measured approach angle and test on representative bund geometry. |
| CG | Lowest practical; longitudinal and lateral CG documented for every payload/boom configuration | Battery placement alone does not establish system CG. |
| Outriggers | Four-point or engineered equivalent support concept | Final count, spread, stroke, pad area and load rating require structural and geotechnical calculations. |
| Ditch crossing | Shallow/narrow ditch only after measured geometry and test approval | Track contact length does not guarantee bridging. Verify track overhang, belly clearance, ditch-edge strength, slope and tipping margin. |
| Amphibious operation | Research-only / HOLD | No flotation, water propulsion, sealing or submerged operation is specified or validated. |

## 4. Stability and operating interlocks

Before boom deployment, the controller shall confirm: chassis stopped; parking brake engaged; track drives inhibited; outrigger deployment confirmed; each support load within its permitted range; chassis inclination within the approved envelope; boom payload/reach within the current stability map; no support pad near a collapsing ditch edge; and emergency-stop circuit healthy.

During operation, monitor chassis inclination, boom angle/extension, estimated payload, outrigger loads and drive/brake state. If a sensor is missing, stale, contradictory or outside range, transition to SAFE HOLD, inhibit further boom extension/cutting and request operator intervention. Do not automatically retract a loaded boom unless the recovery sequence has been engineered and verified.

## 5. Ditch and soft-soil assessment

Survey ditch width, depth, side slope, water level, shoulder condition, soil type/moisture and available approach/exit geometry. A 300–600 mm ditch is only an example of a shallow-drainage context, not an approved crossing limit. Do not drive onto an unsupported edge or attempt to bridge a ditch based solely on track length. Prefer a verified crossing point, prepared ramp or alternate route. If the crossing geometry or bearing capacity is unknown, stop and reroute.

## 6. Preliminary engineering calculations required

1. **Ground pressure:** loaded vehicle mass, effective contact patch per track, soil bearing capacity and sinkage measurement.
2. **CG envelope:** chassis, battery, boom, tool, maximum permitted payload and any carried bunch; calculate longitudinal, lateral and vertical CG for boom stow, slew and extension states.
3. **Tip-over margin:** support polygon, slope, boom moment, payload dynamics, wind load and worst-case asymmetric support conditions.
4. **Outrigger sizing:** reaction loads, cylinder/actuator force, structural buckling, pad bearing pressure, ground settlement and ditch-edge setback.
5. **Crawler traction:** drawbar pull, gradeability, turning scrub, track tension, roller loads and braking distance on wet clay.
6. **Crossing geometry:** ditch span, track contact length, approach/departure angles, belly clearance and dynamic load factors.

No numerical safety factor, maximum ditch width, maximum slope, allowable wind, boom payload or certified operating limit is assigned in this concept revision. Values must come from qualified calculations, component data and controlled tests.

## 7. Amphibious concept boundary

Amphibious capability is a separate future architecture decision, not an automatic extension of rubber tracks. It would require buoyancy and reserve-buoyancy calculations, centre-of-buoyancy/centre-of-gravity analysis, stability in water, propulsion and steering, water-ingress protection, electrical isolation, drainage, recovery provisions and applicable regulatory review. Until these are designed and tested, the vehicle is **not amphibious**, must not enter water intentionally and must not be described as waterproof or flood-capable.

## 8. Verification plan and evidence gates

- **G0 — Site data:** record representative orchard soil, moisture, ditch geometry, bund geometry and slope.
- **G1 — CAD/calculation:** publish chassis/track geometry, mass properties, CG envelope, ground-pressure model, support reactions and risk assessment.
- **G2 — Bench:** verify brake holding, track tension, actuator limits, sensor diagnostics and emergency-stop behavior without a harvesting cutter.
- **G3 — Controlled mobility:** instrumented low-speed trials on a closed test area using representative dry/wet soil and prepared shallow crossings; no people in the vehicle path or boom/fall zone.
- **G4 — Outrigger/stability:** static proof and controlled boom-load tests with engineered exclusion zone, calibrated load measurement and independent review.
- **G5 — Field pilot:** only after G0–G4 pass, with approved operating envelope, trained operator, recovery plan and documented sign-off.

Record hardware revision, loaded mass, track dimensions, soil moisture/condition, slope, ditch geometry, sensor calibration, test method, raw measurements, failures, reviewer and pass/fail criteria. Simulation results, CAD and concept images are not physical validation.

## 9. Current status

- Rubber crawler architecture: **PROPOSED**
- Low-mounted battery/powertrain: **DESIGN REQUIREMENT**
- 350–500 mm ground-clearance band: **PRELIMINARY TARGET — TRADE-OFF REVIEW REQUIRED**
- Outriggers and stability interlocks: **PROPOSED**
- Shallow-ditch crossing: **NOT YET VERIFIED**
- Amphibious operation: **HOLD / NOT SPECIFIED**
- Physical prototype, soil tests, stability tests and field operation: **NOT YET VERIFIED**

**Related visual:** [Interactive rubber-crawler 3D concept preview](https://pui89.github.io/coconut-3d.html). The geometry is illustrative and must not be used to infer dimensions, ground pressure, stability margin, ditch-crossing ability or operating limits.

This document is an engineering concept specification, not a released manufacturing drawing, safety certification or evidence of a working robot.


## 10. Coordinated subsystem engineering package (revision 0.2)

The six workstreams are controlled in [Tracked Chassis Engineering Package v0.2](COCONUT_TRACKED_CHASSIS_ENGINEERING_PACKAGE_V0.2.md): (1) continuous track belt, drive sprocket, idler and road/return rollers; (2) independent left/right drive, steering, brakes and supplier-defined tensioning; (3) chassis structure and low-mounted battery/powertrain packaging; (4) outrigger reactions, pad bearing pressure and deployment interlocks; (5) configuration-specific boom load chart and stability envelope; and (6) traceable BOM, CAD/drawing and factory-transfer controls.

The editable [OpenSCAD concept source](../cad/concept/coconut_harvest_ai_tracked_chassis_concept_v0_1.scad) communicates packaging only. Its parameters are illustrative and must not be treated as approved dimensions or load-bearing geometry. Track torque, ground pressure, CG, support reactions, structural strength, boom payload/reach and all operating limits remain TBD until measured inputs, qualified calculations and controlled tests exist.
