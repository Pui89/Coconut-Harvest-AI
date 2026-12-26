# Coconut Harvest AI — One-Person Build Package Standard

**Document ID:** P89-OPB-COCONUT-HARVEST-001  
**Version:** 1.0 | **Date:** 26 December 2026  
**Status:** IMPLEMENTED AS CONTROLLED ENGINEERING TEMPLATE — NOT A RELEASED BUILD PACKAGE

## 1. Build objective

A single competent builder must be able to identify every part, quantity, orientation, interface, tool, assembly order, inspection and safety hold point from the controlled package, without guessing or relying on undocumented knowledge. “One-person buildable” means one person can perform the defined prototype assembly safely with appropriate fixtures and lifting aids; it does not mean one person must personally manufacture every specialist component.

## 2. Product-specific scope

Model the ground platform, mast, sensing payload, stability envelope and guarded harvesting interface. Any manipulator/end-effector remains unapproved until reach, overturning, wind, falling-object and human-exclusion hazards are engineered. Do not assume autonomous cutting or load handling.

## 3. Required connected engineering records

1. Native FreeCAD FCStd master assembly with linked part files, named parameters, datums, coordinate frames and controlled revision.
2. STEP AP242 neutral assembly export, generated from the same approved revision.
3. Exploded assembly view with a unique balloon number for every part instance and subassembly.
4. Master BOM in `MASTER_BOM.csv`; distinguish unique part definitions from instance quantities. Include every fastener, washer, nut, insert, bearing, seal, adhesive, connector, wire, cable, fuse, bracket, label and purchased item.
5. Assembly instance register in `ASSEMBLY_INSTANCE_REGISTER.csv`; record parent-child structure, quantity, orientation, installation location, fastener group, tool access, routing and removal path.
6. Dimensioned manufacturing drawings (PDF + editable DXF where applicable), with units, datums, tolerances, material, process, finish, revision and inspection characteristics.
7. Electrical package where applicable: KiCad source, schematic, PCB, ERC/DRC, connector pinout, wire schedule, harness drawing, fuse/protection schedule and electrical BOM.
8. Robotics package where applicable: URDF/Xacro, joint limits, frames, inertial/collision geometry and simulation configuration. Simulation is not physical validation.
9. Numbered build work instructions with part photos/renders, required tools, torque values only when sourced/engineered, sequence, safety warnings and inspection hold points.
10. Inspection and test plan with acceptance criteria, instrument identity/calibration, raw results, configuration and reviewer.
11. Release manifest with SHA-256 for every controlled file.

## 4. Part numbering and quantity rules

- Use stable unique IDs by product and discipline; never reuse an ID for a different physical definition.
- One unique part definition may have multiple assembly instances. The BOM quantity must reconcile to the sum of instances across the product structure.
- Standard hardware is not exempt: exact standard, size, length, grade/material, finish, head/drive, locking method and quantity must be specified.
- Wires and harnesses require gauge/area, insulation, length, endpoints, connector cavities, pinout, protection and routing evidence.
- Bought-out items require exact manufacturer and MPN; a generic description or marketplace listing is not sufficient for release.
- Unknown values stay TBD and status HOLD. Do not infer quantities from a rendering, CAD body count or visual appearance.

## 5. Single-builder ergonomics and safety

- Define assembly sequence so installed parts do not block later fasteners, connectors or service access.
- Check tool approach, hand clearance, connector mating access, cable bend radius, pinch/crush zones and safe temporary support at each step.
- Identify operations that require a fixture, lifting aid, second-person lift, specialist process or external fabrication. Do not force a one-person lift where mass, geometry or risk makes it unsafe.
- Provide keyed connectors, labels, orientation features and mistake-proof interfaces where justified.
- Record torque specifications only from verified fastener/manufacturer or engineering calculations; otherwise HOLD.
- Include lockout/isolation, battery handling, stored energy, hot surfaces, rotating/moving mechanisms and emergency-stop checks as applicable.
- A one-person assembly walkthrough must be observed and recorded before claiming the package is independently buildable.

## 6. CAD-to-BOM reconciliation checks

- Every physical CAD component instance maps to exactly one controlled part ID and BOM line.
- Every BOM line has a CAD location or an explicit non-geometric reason (e.g. wire, adhesive, firmware, label, service consumable).
- No orphan CAD instances, duplicate IDs, unreferenced BOM lines or unexplained quantity differences.
- Assembly mass is calculated only from verified material/density and component mass sources; unknown mass remains unverified.
- Check geometry recompute, valid solids, interference, clearances, tolerance stack, centre of gravity, stability, thermal, electrical isolation and serviceability as applicable.
- Record revision consistency between FCStd, STEP, drawings, BOM, harness and work instructions.

## 7. Sourcing and PUI89 constraints

No China-origin raw materials, components, subassemblies, equipment or manufacturing inputs. Verify actual origin and manufacturing site per BOM line; screen manufacturer, parent/beneficial ownership, controllers, JVs and strategic/manufacturing partners. Brand nationality or seller location is not proof. Unknown origin or ownership = HOLD. Check commercial-use rights. No paid service, purchase, supplier contact or manufacturing order is authorized by this template.

## 8. Mandatory release gates

| Gate | Pass evidence | Missing evidence |
|---|---|---|
| Requirements | Controlled requirements, dimensions, hazards and interfaces | HOLD |
| CAD | Native FCStd, linked dependencies, assembly constraints and revision | NOT VERIFIED |
| Geometry | Recompute, validity, interference/clearance and tolerance report | NOT TESTED |
| BOM | All unique parts, exact instance quantities, MPN/material/process and origin | HOLD |
| Drawings | Approved dimensioned drawings and inspection characteristics | HOLD |
| Electrical/signals | Schematics, harness, pinout, calibration and fault behaviour | NOT TESTED |
| Work instructions | Numbered sequence, tools, safe handling and hold points | NOT VERIFIED |
| One-person walkthrough | Observed build record, time, issues, rework and safety observations | NOT TESTED |
| Prototype | Controlled build configuration and measured dimensions/mass | NOT BUILT |
| Validation | Approved tests, calibrated instruments, raw results and review | NOT VALIDATED |
| Manufacturing release | Complete package, QC, traceability and qualified suppliers | NOT FOR MANUFACTURE |

## 9. Current status

This commit implements the package structure and control rules only. It does not create or certify the actual product CAD, select components, establish hardware quantities, prove origin, create released manufacturing drawings, or validate a physical build. The BOM and assembly register are intentionally seeded with subsystem placeholders; each must be decomposed into real part-level records from approved design evidence. **Current product build-readiness: NOT VERIFIED / HOLD.**
