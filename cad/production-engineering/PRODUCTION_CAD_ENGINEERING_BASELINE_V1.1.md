# Coconut Harvest AI — Production CAD Engineering Baseline v1.1

**Configuration ID:** CHA-CAD-BASELINE-2026-12-26  
**Maturity:** Engineering baseline implemented; component geometry and production release NOT YET VERIFIED.

## Product scope
Software decision-support first; ground-based high-reach whole-bunch harvesting is a later physical-product direction; no tree climbing.

## CAD authority
- FreeCAD native `.FCStd` is the mechanical master with linked dependencies and controlled revision.
- STEP AP242 is an exchange derivative from the same reviewed revision, never the sole design authority.
- CadQuery supports parametric geometry, repeatable STEP import/export and geometry checks.
- KiCad owns schematics/PCB where applicable; its BOM and harness IDs reconcile to the system BOM.
- ROS 2 / URDF / Xacro / Gazebo apply only where relevant and only after mass, inertia, joints, limits and contact parameters have evidence.
- Blender is visualization only, not dimensional authority.

## Product-specific subassembly architecture
- CHA-100 Mobile base and stabilisation
- CHA-200 Boom/reach
- CHA-300 End-effector and bunch retention
- CHA-400 Powertrain
- CHA-500 Vision and compute
- CHA-600 Operator controls and safety
- CHA-700 Harness/guards/service.

All dimensions, part counts, masses, CAD source files and released revisions remain TBD until supported by controlled source evidence.

## Design-input closure register
| Input | Required closure evidence | Status |
|---|---|---|
| Product requirements and operating domain | Approved product boundary, users, environment, exclusions, measurable acceptance criteria | DOCUMENTED / OPEN |
| Geometry and interfaces | Dimensioned datums, coordinate frames, envelopes, interfaces and tolerances | HOLD |
| Kinematics and loads | Joint axes/ranges, load cases, duty cycles and boundary conditions where applicable | HOLD |
| Mass properties | Complete part-level mass, payload states, CoG and inertia | HOLD |
| Power and thermal | Electrical architecture, battery, protection, cooling, duty and thermal limits | HOLD |
| Sensors and controls | Datasheets, placement, FOV, blind spots, calibration and human interface | HOLD |
| Safety and cybersecurity | Hazard analysis, safe states, guards, E-stop, misuse and security review | HOLD |
| Manufacturing | Material, process, tolerance, finish, inspection and service access | HOLD |

## Part, BOM and assembly-instance rules
Every unique physical part receives one permanent Part ID. Every installed occurrence receives a unique instance ID, parent assembly, quantity, orientation, installation location, fastener group, tool access and removal path. Include fasteners, washers, nuts, inserts, bearings, seals, adhesives, connectors, wires, cables, fuses, labels, covers and purchased modules. Distinguish unique part definitions from repeated installed instances. Unknown part, quantity, MPN, material, tolerance, mass or geometry remains TBD / HOLD.

## Manufacturing traceability
Each item requires material/grade, density source, process, tolerance, finish, critical-to-quality features, inspection method, mass evidence, manufacturer and exact MPN for bought-out parts, country of origin, manufacturing site, ownership/control screening and evidence link. China-origin hardware, sensors, compute, components, equipment and manufacturing inputs are excluded under PUI89 policy; unknown origin remains HOLD.

## Mandatory CAD release gates
| Gate | Evidence required | Status |
|---|---|---|
| G0 Scope/ODD | Product boundary, users, operating domain and exclusions | DOCUMENTED / verify |
| G1 Requirements | Unique IDs, measurable limits, units, acceptance criteria | HOLD |
| G2 Geometry | Approved datums, frames, dimensions, interfaces, tolerances | HOLD |
| G3 Complete BOM | Every CAD instance reconciled to part definition and BOM | HOLD |
| G4 Materials/process | Approved grades, processes, finishes, tolerances, inspection | HOLD |
| G5 Origin/rights | Origin, manufacturing site, ownership, licence/provenance | HOLD |
| G6 Analysis | Structural, fatigue, stability, thermal, electrical, kinematic analysis as applicable | HOLD |
| G7 Safety/security | Hazard analysis, safe states, guards, E-stop, cybersecurity | HOLD |
| G8 Simulation | Reproducible model, evidenced parameters, boundary conditions | HOLD |
| G9 Drawings/assembly | 2D drawings, exploded views, assembly/service/inspection instructions | HOLD |
| G10 Prototype | Controlled build record and as-built configuration | NOT YET VERIFIED |
| G11 Verification | Procedures, calibrated instruments, raw results, failures/CAPA | NOT YET VERIFIED |
| G12 Validation/compliance | Intended-use validation, regulatory review, independent sign-off | NOT YET VERIFIED |
| G13 Production release | Complete package, qualified suppliers, process controls, change control | NOT YET VERIFIED |

## Required production handoff
Native CAD and linked files; STEP AP242; dimensioned PDF/DXF drawings; exploded assembly; complete BOM and instance register; schematics/PCB/harness/pinouts as applicable; material/process specifications; inspection plan; analysis and safety reports; assembly, commissioning, maintenance and service instructions; test and validation records; deviations/CAPA; SHA-256 manifest. All must share a compatible approved configuration revision.

**Release decision: STOP / HOLD.** This baseline is an engineering control and architecture implementation, not a claim of complete CAD, validated product, qualified supplier, certified design or manufacturing readiness.
