# PUI89 Free CAD Master Standard — Coconut Harvest AI

**Document ID:** P89-CAD-COCONUT-HARVEST-001  
**Version:** 1.0  
**Date:** 26 December 2026  
**Status:** ADOPTED AS DESIGN/TOOLING POLICY — NOT A PRODUCT CAD RELEASE

## 1. Product scope

ground-based orchard mobility, mast/camera, optional reach manipulator and end-effector; high overturning/falling-object risk; keep manipulator optional until reach, stability, wind and load cases are calculated.

This document adopts the PUI89 shared CAD toolchain for this product. It does not claim that a complete native CAD model, released drawings, approved BOM, prototype, supplier qualification or physical validation exists.

## 2. Approved zero-cost toolchain

| Engineering purpose | Authoritative free/open-source tool | Use and limits |
|---|---|---|
| Mechanical master CAD | **FreeCAD 26.3** | Native parametric parts/assemblies, datums, drawings, dimensions, mass properties, STEP exchange, CAM/FEM workflows. Master source is FCStd plus all linked dependencies. |
| Scripted parametric geometry / automation | **CadQuery** | Repeatable geometry generation, batch STEP import/inventory, geometry checks and parameter-driven components. Not a substitute for reviewed native assembly intent. |
| Simple code-defined solids | **OpenSCAD** | Fixtures, covers, brackets and configurable CSG parts where script-defined geometry is appropriate. Not the master assembly for complex mechanisms. |
| Electrical / PCB CAD | **KiCad** | Schematics, PCB layout, ERC/DRC, Gerber and electrical BOM. Electrical documents must link to the system BOM and harness drawing. |
| Robot kinematic description | **ROS 2 + URDF/Xacro** | Links, joints, inertial/collision/visual geometry, frames and robot description. URDF is not a manufacturing CAD model. |
| Robotics / environment simulation | **Gazebo** | Sensor, contact, mobility and scenario simulation where applicable. Simulation results are not physical validation. |
| Visualization only | **Blender** | Renderings, animations and communication visuals. Never use Blender mesh as the dimensional master or manufacturing drawing authority. |
| Structural / mechanical analysis | **FreeCAD FEM + Gmsh + CalculiX** | Preliminary FEA after reviewed material, loads, constraints, contacts, mesh convergence and solver settings. Not a certification or replacement for physical testing. |
| Vehicle dynamics (where needed) | **Project Chrono** | Research simulation for vehicle/robot dynamics where a validated model and appropriate solver modules are available. Not a CAD master or homologation tool. |

**Selection decision:** FreeCAD is the single mechanical CAD authority across the six product repositories. No one free program is “most accurate” for every engineering domain. Accuracy depends on correct inputs, units, constraints, tolerances, materials, calibration, solver setup, review and physical verification.

Official project references:
- FreeCAD: https://www.freecad.org/ and https://www.freecad.org/releases/26-3/
- CadQuery: https://cadquery.readthedocs.io/
- OpenSCAD: https://openscad.org/
- KiCad: https://www.kicad.org/ and https://docs.kicad.org/
- ROS 2: https://docs.ros.org/
- Gazebo: https://gazebosim.org/
- Blender: https://www.blender.org/
- Gmsh: https://gmsh.info/
- Project Chrono: https://projectchrono.org/

## 3. File authority and exchange

1. Native mechanical design authority: `.FCStd` with all linked source files, controlled revision and change log.
2. Neutral exchange: STEP AP242 preferred when supported by both sender and recipient; retain native FCStd as authority.
3. 2D manufacturing definition: dimensioned PDF and editable DXF as appropriate; state units, datums, tolerances, material, finish, revision and approval.
4. Mesh: STL/3MF only for mesh/printing use; never replace editable native CAD or STEP B-rep with a mesh-only deliverable.
5. Electrical: native KiCad project, schematic, PCB, ERC/DRC outputs, Gerbers, drill files, BOM, harness and connector pinout.
6. Robotics: URDF/Xacro, meshes, collision geometry, joint limits, inertial parameters, TF/frame convention and simulator configuration.
7. Every release artifact receives SHA-256 and a manifest. Exports must be generated from the same approved revision.

## 4. Geometry and engineering rules

- Default units: mm, degree, kg, N, N·m, V, A, W and °C; every interface/export states units explicitly.
- Define global origin, coordinate frames, datums, mounting interfaces and sign conventions before detailed modeling.
- Fully constrain critical sketches; use named parameters and expressions for controlled dimensions.
- Use unique part IDs, drawing IDs, assembly IDs and revision numbers; no duplicated IDs.
- Record material grade, density source, manufacturing process, tolerance, finish and critical-to-quality characteristics for every manufactured part.
- Do not infer material or mass from appearance. Unknown density means mass is NOT VERIFIED.
- Check recompute, solid validity, gaps, interference, clearance, assembly constraints, fastener access, cable bend radius, serviceability, centre of gravity and inertia.
- Review worst-case tolerance stack-ups at interfaces and moving mechanisms.
- For FEA, record material data source, load cases, constraints, contacts, mesh size/refinement, convergence, solver version and reviewer.
- Never use a simulation PASS as evidence of physical safety or regulatory compliance.

## 5. CAD-to-BOM completeness

The product BOM must reconcile:
- fabricated parts and subassemblies;
- bought-out mechanical components and exact manufacturer part numbers;
- fasteners, inserts, adhesives, seals, bearings and retention features;
- motors, actuators, brakes, transmissions and wheels/tracks as applicable;
- battery, BMS, charging, fuses, disconnects, power conversion and wiring;
- compute, PCBs, connectors, sensors, harnesses and thermal management;
- safety devices, guards, labels, HMI and privacy controls;
- software/firmware/configuration as controlled non-physical deliverables;
- manufacturing fixtures, tooling, inspection instruments, packaging, service parts and test equipment.

Separate unique part definitions from assembly instance quantities. A count of CAD bodies/solids is not a complete BOM and is not necessarily a count of unique manufactured part numbers.

## 6. Signals and physical-system interfaces

CAD must include mounting volumes, field-of-view/occlusion envelopes, cable routing, connector access, thermal and vibration interfaces for selected sensors. Do not model every conceivable sensor as an approved component.

All signal sources use a common interface contract: sensor identity, timestamp/clock domain, frame, units, calibration revision, validity/health, uncertainty, data provenance and fault state. Fusion is downstream of validation and synchronization. Safety-critical stop/inhibit functions remain independent of AI inference; stale, missing, conflicting or out-of-range signals must cause a defined degraded/hold response.

## 7. PUI89 sourcing, licensing and release controls

- No China-origin raw materials, components, subassemblies, equipment or manufacturing inputs. Verify actual origin and manufacturing site at every relevant BOM line; unknown = HOLD.
- Screen manufacturer, manufacturing site, parent/beneficial ownership, controllers, JVs and strategic/manufacturing partners against PUI89 Non-China requirements. Brand nationality or seller location is not origin evidence.
- Check commercial-use rights and dependencies for CAD add-ons, scripts, models, libraries, firmware and datasets. Prefer maintained, documented, open-source tools.
- No paid cloud, paid CAD, paid API, paid GPU or subscription is assumed. Offline/local workflows are preferred.
- Do not install, purchase, contact suppliers or incur costs under this document. Tool adoption is a documented design choice, not permission to buy hardware or commission production.

## 8. Mandatory evidence gates

| Gate | Required evidence | Status rule |
|---|---|---|
| G0 — Requirements | Controlled dimensions, interfaces, hazards, operating envelope | Missing = HOLD |
| G1 — CAD source | Native FCStd, dependencies, revisions, datum and coordinate definitions | Missing = NOT VERIFIED |
| G2 — Geometry | Recompute, solid validity, interference/clearance, tolerance review | No report = NOT TESTED |
| G3 — System BOM | All physical parts, quantities, exact MPNs, materials/processes and origin evidence | Missing lines = HOLD |
| G4 — Electrical / signals | Schematics, harness, pinout, calibration, synchronization and fault handling | No integration evidence = NOT TESTED |
| G5 — Analysis | Reviewed load cases, FEA/dynamics/thermal calculations and sensitivity | Unreviewed = NOT VERIFIED |
| G6 — Prototype | Controlled build records, measured mass/dimensions and configuration | No physical record = NOT BUILT |
| G7 — Validation | Test procedures, instruments, acceptance criteria, results and independent review | No records = NOT VALIDATED |
| G8 — Manufacturing release | Approved drawings, BOM, work instructions, QC, traceability and supplier qualification | Any open critical gap = NOT FOR MANUFACTURE |

## 9. Current implementation boundary

This standard is adopted in documentation. The existence of this standard does not prove installation of the CAD applications, creation of product CAD files, CAD geometry correctness, signal integration, component selection, manufacturing readiness or product validation. Report each state separately as DOCUMENTED / IMPLEMENTED / TESTED / VALIDATED. Unknown remains UNKNOWN or HOLD; do not convert a target into a measured result.
