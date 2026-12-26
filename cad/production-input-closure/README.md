# Coconut Harvest AI — CAD input closure v0.1

**Architecture:** Software decision-support first; any physical high-reach whole-bunch harvester is a later, separately gated product.

## Controlled subsystem breakdown
- COCO-100 Base/chassis and orchard mobility
- COCO-200 Boom/reach structure and joints
- COCO-300 End-effector/gripper/cutting interface
- COCO-400 Powertrain and energy storage
- COCO-500 Vision/compute and environmental protection
- COCO-600 Operator controls, guards and emergency stop
- COCO-700 Harness, connectors and service access

## Input closure
See `CAD_INPUT_CLOSURE_REGISTER.csv`. Each row remains HOLD until approved requirements, source datasheets, controlled drawings, calculations or test evidence are attached and reviewed. Run `python validate_cad_inputs.py` to audit closure status.

## Mandatory CAD authority and release controls
- Native FreeCAD `.FCStd` master; STEP AP242 is a derivative from the same approved revision.
- CadQuery may support repeatable parametric parts and geometry checks; KiCad owns PCB/schematic outputs where relevant; ROS 2/URDF/Gazebo only where supported by evidenced mass, inertia, joints and limits. Blender is visualization only.
- Every unique part definition has a stable Part ID; every installed occurrence has a unique instance ID. Reconcile CAD, BOM, assembly register, drawings, wiring and work instructions.
- Record exact manufacturer/MPN, material grade, process, tolerance, finish, mass source, country of origin, manufacturing site, ownership/control screen and evidence for every purchased/manufactured item.
- Exclude China-origin hardware, sensors, compute, components, equipment and manufacturing inputs under PUI89 policy. Unknown origin or ownership = HOLD.
- No dimensions, loads, part quantities, ratings, supplier origins or compliance claims may be invented. Missing values stay TBD/HOLD.
- Gate sequence: requirements/ODD → interfaces/datums → part geometry → assembly/BOM → materials/origin → analysis/safety → drawings/work instructions → prototype → verification/validation → production release.

## Product-specific guardrail
Do not assume a robot arm, reach, bunch load, tractor/base or cutting mechanism is selected. Separate the software-only product from later machinery.

## Status
This increment adds a structured input-closure register and a deterministic gate script only. It does not create or validate product geometry, component selection, a complete BOM, manufacturing drawings, physical prototype or production readiness. Current release decision: **STOP / HOLD**.
