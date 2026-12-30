# Coconut Harvest AI — Founder Concept and Engineering Workstream v0.1

**Status:** SOFTWARE-FIRST PRODUCT DIRECTION / GROUND-BASED HIGH-REACH MECHANISM CONCEPT / NOT FOR MANUFACTURE.

## Product direction
Coconut Harvest AI begins with local-first agricultural perception and operator decision support. The longer-term physical product concept is a ground-based mobile orchard platform with an articulated high-reach boom and a guarded cutting/retention end-effector. Tree climbing is out of scope.

The intended cycle is one ground position → reach a suitable bunch → support and secure the bunch → one controlled bunch cut → lower/transfer safely → reposition the boom if required. Whole-bunch handling is a design objective, not an established capability.

## Reach is two different engineering problems
- Visual perception: image collection/research spans height strata up to 30 m. This is not a claim that a robot can mechanically reach 30 m.
- Mechanical reach: evaluate a 15 m baseline against a potential 20 m boom requirement. The 20 m figure is a design investigation target only; it is not a selected boom, validated reach or safe operating height.
- If a 20 m boom is not feasible due to stability, wind, deflection, mass, transport or cost, the product must report the validated lower reach and skip out-of-envelope bunches. No climbing or unsafe extension.

## Architecture workstreams
1. Orchard carrier: ground-bearing chassis, drive, steering, braking, stabilisers/outriggers and transport envelope.
2. Boom: telescopic/articulated sections, slew/elevation, actuators, locks, hydraulic/electric power, deflection sensing and safe stow.
3. End-effector: bunch support, guarded cutter, controlled release, retention and lowering/transfer.
4. Perception: bunch/fruit visual assessment, geometry and reachability estimation, uncertainty and operator confirmation.
5. Compute/control: local edge compute, deterministic motion controller, independent safety controller and diagnostics.
6. Power: engine/electric/hydraulic source options, battery, fuel, thermal and energy budget; exact architecture TBD.
7. Safety: ground stability, soil bearing, slope, wind, overhead clearance, people exclusion zone, falling-bunch path, emergency stop and manual recovery.
8. Workflow: one operator console, supervised commands, traceable harvest records and maintenance.

## CAD decision
No chassis dimensions, mass, wheelbase, boom section lengths, actuator sizes, stabiliser footprint, bunch mass envelope, cutting force or orchard spacing are frozen. A dimensioned 3D boom assembly would therefore invent unsafe load/stability assumptions. The CAD input register is the immediate CAD task; geometry begins after mission and load cases are approved.

## Engineering closure
Survey representative orchard spacing/terrain; define tree height and bunch geometry distribution; choose 15 m vs 20 m reach trade study; estimate bunch mass and centre of gravity; calculate boom bending/deflection, buckling, fatigue, wind load, slew/elevation torque, hydraulic pressure or actuator sizing, base overturning margin, soil bearing, stabiliser reactions, transport/stow envelope, cut force, bunch retention and fall path. Validate with simulation, instrumented bench rigs and controlled field trials.

## BOM / provenance
All carrier, boom, actuators, hydraulic/electrical power, cutter, retention, sensors, compute, battery/fuel, stabilisers, safety devices, cables and fasteners require exact manufacturer/MPN, datasheet, quote, mass, materials, origin, manufacturing site, ownership/control and lifecycle evidence. ZCOR-6 applies. All candidate lines HOLD; no procurement or supplier contact authorized.

## Founder workstream
- Concept/architecture: DOCUMENTED.
- 3D/2D CAD: HOLD pending mission, geometry and load/stability inputs.
- Engineering specifications: PARTIAL; reach/load/stability/soil/wind/cut requirements open.
- BOM/component selection: register created; all lines HOLD.

No physical harvester, autonomous cutting, 20 m reach, productivity gain or field safety performance is claimed.