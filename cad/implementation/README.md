# Coconut Harvest AI — CAD Implementation Track

**Status:** ARCHITECTURE BASELINE DOCUMENTED; component geometry and manufacturing release NOT YET VERIFIED.

## CAD toolchain
- FreeCAD: master parametric mechanical assembly and drawings.
- KiCad: electrical/PCB design when circuits are defined.
- CadQuery: scripted geometry checks and STEP exchange validation.
- OpenSCAD: optional parametric fixtures and guards.
- Blender: visualization only; never the dimensional authority.

## Product-specific CAD breakdown
Model as independently revisioned subassemblies, only after requirements and source dimensions are approved:
1. Main frame, mounting interfaces and stability envelope.
2. Harvesting head / cutting or detachment mechanism — exact operating principle and geometry remain TBD.
3. Reach, positioning and articulation structure — kinematics, working envelope and loads TBD.
4. Powertrain, transmission and braking/holding mechanism — motor/engine selection TBD.
5. Power source, electrical enclosure, wiring and protection.
6. Operator controls, emergency stop, guards and service access.
7. Ground contact, transport and field-service interfaces.
8. Fasteners, bearings, seals, cable routing and protective covers.

## Mandatory CAD/BOM linkage
Every physical instance must map to one unique Part ID, one BOM line and one assembly-register row. Record material/grade, process, tolerances, finish, mass source, exact manufacturer/MPN for bought-out parts, origin, manufacturing site, and evidence. Repeated instances must be counted separately from unique part definitions.

## Release gates
- No invented dimensions, loads, tree/crop assumptions, cutting forces, reach or payload.
- Unknown component, quantity, material, tolerance, origin or supplier = HOLD.
- China-origin hardware, components, equipment and manufacturing inputs are prohibited under PUI89 policy; unknown origin = HOLD.
- Require hazard analysis, guarding, emergency stop, stability, pinch/crush and field-service reviews before prototype release.
- Export native FreeCAD, STEP AP242 where supported, 2D PDF/DXF, BOM, assembly register, electrical package and SHA-256 manifest from one controlled revision.

## Current implementation boundary
This track establishes the product-specific model breakdown and acceptance gates. It does not claim a complete machine, selected hardware, validated kinematics, verified mass, physical prototype or manufacturing-ready drawings. Geometry starts only from approved dimensions and evidence.
