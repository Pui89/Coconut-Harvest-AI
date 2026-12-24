# Coconut Harvest AI — Tracked Chassis Engineering Package

**Document ID:** PUI89-CHAI-MECH-PACK-002  
**Revision:** 0.2 — coordinated concept package  
**Product ID:** CHV-000001  
**Status:** PROPOSED / ENGINEERING INPUTS OPEN / NOT RELEASED FOR MANUFACTURE  
**Companion CAD source:** `cad/concept/coconut_harvest_ai_tracked_chassis_concept_v0_1.scad`  
**Interactive viewer:** https://pui89.github.io/coconut-3d.html

## Purpose and evidence boundary

This package coordinates six engineering workstreams for a ground-based coconut-orchard vehicle using two continuous rubber crawler tracks. It is a design-review package, not a completed mechanical design. The parametric OpenSCAD file is a conceptual envelope model only. It is not a dimensionally validated assembly, a load-bearing analysis, a supplier selection, a released drawing, or evidence of a built machine.

Current software-first Coconut Harvest AI remains the active product priority. The physical harvester is a longer-term engineering concept. The machine does not climb trees. AI is advisory and must never directly command a cutter or hazardous motion.

## 1. Crawler running gear — belts, rollers and sprockets

**Proposed architecture:** two independently driven continuous rubber track modules, one per side. Each module conceptually contains a drive sprocket, front idler, lower road rollers, upper return rollers, tension adjustment, guide horns/track guides, guards and replaceable agricultural tread.

Design inputs required before sizing:
- Loaded vehicle mass and front/rear/left/right load distribution for every operating configuration.
- Track manufacturer construction, pitch, allowable tension, minimum sprocket diameter, allowable speed, temperature and chemical exposure.
- Measured soil types, moisture, bearing response, slope, crop residue and turning space.
- Required travel speed, drawbar pull, grade, turning radius, braking and duty cycle.

Calculations and checks:
- Static first-order ground pressure: (p = mg/(2 b L_e)), where (b) is effective width per track and (L_e) is effective contact length. This is only a screening estimate; uneven load share, sinkage, grouser contact, dynamic effects and soil shear require a validated soil/track model and tests.
- Drive torque and sprocket speed from measured drawbar force, sprocket pitch radius, transmission ratio, efficiency and duty cycle.
- Roller/idler shaft loads, bearing life, sprocket tooth/track pitch compatibility, track guide clearance and guard retention.
- Tension range and adjustment travel from the exact track supplier's installation data; do not invent a universal tension value.
- Braking/parking capability on the maximum approved slope, including loss-of-power and one-side fault cases.

**Open:** track make/model, pitch, width selection, sprocket tooth count, roller count/diameter, bearing series, tensioner type, motor/reducer, brake, seals and service interval are TBD.

## 2. Independent drive, steering and tension management

Each side is a separately controlled drive channel. The proposed control architecture includes left/right motor-reducer, encoder, motor controller, independent service brake or validated fail-safe braking, overcurrent/overtemperature protection and diagnostic feedback.

Required behaviour:
- Straight travel uses coordinated left/right speed or torque control.
- Differential steering is allowed only inside a tested surface/turning envelope; counter-rotation on high-grip ground may create excessive track scrub and structural loads.
- Loss of encoder, controller disagreement, overtemperature, overcurrent, communication fault or unexpected track-speed difference causes a controlled stop and SAFE HOLD.
- Parking brake must hold the approved loaded machine on the approved grade without relying on motor torque alone.
- Tension inspection and adjustment must be possible without unsafe access beneath an unsupported machine; define approved lifting/support points and lockout procedure.
- Track guards, pinch-point protection, isolation and emergency stop are required before any powered bench or vehicle test.

**Open:** drive voltage, motor power, reduction ratio, peak/continuous torque, speed, braking torque, controller, encoder resolution, thermal limits and duty cycle are TBD pending mass, grade and mission requirements.

## 3. Chassis, battery and powertrain packaging

Use a torsionally robust central chassis with protected cross-members and replaceable track-module interfaces. Place the battery and heavy powertrain components as low as practical and near the longitudinal centre of gravity, while preserving ground clearance, drainage, service access, cooling and safe isolation. Avoid high-mounted mass that increases the overturning moment during boom extension.

Packaging rules:
- Maintain symmetric mass distribution where practical; calculate actual longitudinal, lateral and vertical centre of gravity rather than assuming symmetry.
- Separate battery enclosure, motor drives, hydraulic/electromechanical power unit, controller enclosure and hot surfaces from debris, water spray and harvesting-tool hazards.
- Define guarded cable/hose routing, strain relief, abrasion protection, connector keying and service disconnect.
- Provide lifting points, tie-downs, jack/support points, drain paths, inspection access and replaceable wear panels.
- Chassis interfaces must define datums, fastener grades, torque method, locating features, weld/joint process and inspection access in released drawings.

**Open:** chassis section sizes, material grades, weld details, battery chemistry/capacity, voltage, BMS, cooling, enclosure rating, mass properties and structural factors remain TBD until mission and load cases are frozen.

## 4. Outriggers and ground-load distribution

Four deployable support legs are a proposed arrangement, not a selected actuator design. The support polygon must be evaluated for boom stow, slew angle, extension, tool/bunch payload, wind and asymmetric support settlement.

Required calculations:
- Determine each support reaction for all governing boom/payload configurations, including dynamic and fault cases.
- Size leg, pin, joint, actuator, locking device, chassis attachment and pad for the calculated reactions and applicable design factors.
- Calculate pad bearing pressure against measured soil capacity; assess settlement, punching/shear failure and proximity to ditch edges or slopes.
- Define minimum support footprint, permissible chassis inclination, pad articulation, ground-contact sensing and deployment confirmation.
- Interlock boom extension and slew until every support is confirmed deployed, load is within the approved band, chassis inclination is acceptable, drive is inhibited and emergency-stop circuit is healthy.
- On loss/stale/contradictory support sensing, enter SAFE HOLD and inhibit further extension/cutting. Do not automatically retract a loaded boom without a validated recovery procedure.

**Open:** leg count/final geometry, spread, stroke, actuator, pad dimensions, rated reactions, soil limits and allowable slope are TBD. The preliminary 2,800–3,600 mm support footprint is a study range only.

## 5. Boom reach, load chart and stability envelope

The first reach-sizing study is 8–12 m; it is not an approved operating reach. Longer 0–20 m and 20–30 m ambitions are separate research challenges and must not be represented as current capability.

The load chart must be indexed by boom extension, boom angle, slew angle, tool mass, bunch/payload mass, wind limit, support configuration, chassis level and sensor health. For every cell, calculate:
- Boom self-weight and payload moments about the support polygon.
- Chassis/boom deflection, actuator loads, pin/bearing loads and structural buckling.
- Overturning margin and support reactions for all slew directions and asymmetric support cases.
- Dynamic effects from acceleration, stopping, bunch movement, cutting and lowering.
- Wind area and moment for boom, tool and retained bunch.
- Clearance to trees, power lines, people, structures and the intended exclusion zone.

No reach/payload pair is permitted unless its configuration-specific load chart and safety interlocks have been independently reviewed and verified. AI perception confidence is not a substitute for mechanical stability. A person must not stand beneath the boom or suspended bunch.

**Open:** actual reach, boom sections, extension mechanism, slew range, rated payload, tool mass, bunch retention method, wind limit, allowable deflection and stability margin are TBD.

## 6. BOM, drawings and factory-transfer control

No component is approved for procurement by this concept package. The released BOM must contain at least:

| Field | Required record |
|---|---|
| PUI89 part number | Unique controlled identifier |
| Item / function | Assembly position and engineering function |
| Quantity / unit | Per vehicle and per assembly |
| Manufacturer / exact model | No generic substitute descriptions |
| Revision / datasheet | Controlled supplier document and revision |
| Critical ratings | Load, speed, torque, voltage, current, temperature, ingress, life as applicable |
| Interfaces | Mechanical datum, dimensions, connector, pinout, communication and software |
| Material / process | Exact grade, heat treatment, coating, joining and inspection |
| Origin / provenance | Country of manufacture and traceable source |
| Approved alternatives | Exact models with equivalence evidence and approval |
| Lifecycle / lead time | Active, NRND, EOL and supply risk |
| Verification | Inspection/test method, acceptance criteria and evidence ID |
| Configuration | Drawing, CAD, firmware and assembly revision |

Factory handoff additionally requires approved native CAD plus STEP, dimensioned 2D drawings, tolerance/GD&T scheme, assembly instructions, wiring/hydraulic diagrams, torque table, calibration, inspection plan, end-of-line test, packaging, service manual, spare-parts list, first-article inspection and engineering-change control.

A part must not be substituted based on appearance or nominal dimensions alone. Country-of-origin and commercial-use/provenance checks apply to selected components and software. Missing values remain TBD / NOT RELEASED.

## 7. Verification gates

| Gate | Required evidence | Release condition |
|---|---|---|
| G0 Mission/site | Orchard access, soil/moisture, slopes, ditch geometry, tree spacing, wind and work-cycle measurements | Inputs reviewed and frozen |
| G1 Architecture | Mass budget, track data, drive concept, chassis packaging, boom mission and hazard analysis | Design review approval |
| G2 CAD/calculation | Parametric CAD, mass properties, track/roller loads, CG envelope, outrigger reactions, boom load chart | Independent calculation review |
| G3 Bench | Brake holding, drive fault response, tension adjustment, E-stop, interlocks and sensor diagnostics | All defined criteria pass |
| G4 Controlled mobility | Instrumented travel, turning, braking and prepared-terrain tests | Approved mobility envelope |
| G5 Stability | Outrigger proof/load tests and controlled boom load cases with calibrated instrumentation | Stability envelope verified |
| G6 Orchard pilot | Supervised trial, exclusion zone, recovery plan, measured throughput/damage/safety and maintenance | Product-specific sign-off |
| G7 Manufacturing | First article, process capability, supplier/site qualification and end-of-line evidence | Manufacturing release |

Preserve raw data, failed tests, configuration IDs, calibration, test conditions, reviewer and acceptance decision. Simulation and concept CAD do not satisfy physical test gates.

## 8. Current status

| Workstream | Status |
|---|---|
| Concept geometry / interactive Three.js viewer | IMPLEMENTED as illustrative visualization |
| Parametric OpenSCAD concept source | IMPLEMENTED as editable concept geometry; not dimensionally validated |
| Track running gear calculations | NOT YET VERIFIED |
| Drive sizing / braking | NOT YET VERIFIED |
| Chassis structural analysis / mass properties | NOT YET VERIFIED |
| Outrigger reaction / soil bearing | NOT YET VERIFIED |
| Boom load chart / stability envelope | NOT YET VERIFIED |
| Approved BOM / supplier selection | NOT YET VERIFIED |
| Physical prototype / field testing | NOT YET VERIFIED |
| Amphibious operation | HOLD — not specified or validated |

## 9. Engineering decision rule

Do not fill open values with plausible-looking estimates. Do not convert study ranges into hard specifications. Do not claim load capacity, gradeability, ditch crossing, waterproofing, safety certification, field productivity or manufacturing readiness until the relevant evidence gate passes.
