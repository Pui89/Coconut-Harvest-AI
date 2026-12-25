# Coconut Harvest AI — 360° Engineering Implementation

**Date:** 26 December 2026 | **Status:** DOCUMENTED; physical implementation NOT YET VERIFIED  
**Architecture:** ground-based high-reach harvesting concept; it must not climb the tree. Local-first visual decision support.  
**Research lock:** C01 appearance-group classification; C02 occlusion-aware 3D localization/reconstruction. No biological maturity, internal quality, harvest-readiness or safe-harvesting claim.

## Product-specific sensor baseline (candidates, not selected parts)
RGB global-shutter camera and calibrated lens; controlled illumination/light sensor; stereo/depth or calibrated multi-view cameras; ToF/short-range ranging for end-effector clearance; joint encoders; IMU; force/torque or load sensing; inductive proximity and limit switches; motor current/temperature sensing; guarded emergency stop and actuator-disable circuit. Exact selection depends on datasheet, outdoor-light, range, payload and safety evidence.

## Seven mandatory gates
1. **Component & datasheet verification:** exact manufacturer/part number and official datasheet for cameras, optics, illumination, depth/range, encoders, IMU, force/load cells, actuators, drivers, compute, battery/BMS, connectors, limit switches and E-stop. Verify FOV, resolution, shutter, frame rate, depth error/range, sunlight limits, force range, encoder resolution, ingress, vibration, temperature, voltage/current, interfaces and lifecycle. Category names are not approvals.
2. **Origin & rights:** apply PUI89 non-China sourcing rules to sensors, cameras, actuators, robotics, compute, electronics and components. Verify factory/country and supplier evidence; unknown origin = HOLD. Check commercial/redistribution rights for CAD, firmware, libraries, datasets and models. Real orchard data from any country (including China) may be considered only after per-file lawful use, commercial/AI-training rights, privacy and provenance checks. Record SHA-256.
3. **Circuit & PCB:** separate compute/camera/sensor, actuator power and safety domains. Calculate peak/stall current, battery protection, fusing, transient protection, grounding, EMI, thermal and emergency-stop chain. Deliver schematic, PCB, BOM, ERC/DRC and power budget before fabrication.
4. **CAD integration:** integrate camera/depth FOV, illumination, arm joints, end-effector, cable carriers, encoders, limit switches, guards and service access. Calculate reach only from verified kinematics; assess payload, tipping moment, centre of gravity over arm poses, deflection, joint loads, cable bend, pinch/crush zones and orchard access. Preserve ground-based non-climbing architecture.
5. **Firmware integration:** camera calibration/capture, synchronized timestamps, encoder/IMU/force drivers, limit handling, actuator diagnostics, watchdog, communication-loss response, motor protection, safe disable and logs. AI may suggest targets; harvesting/cutting requires operator confirmation until separately validated.
6. **Simulation & testing:** use known 3D geometry/transforms, camera calibration and rendered depth as automatic GT for C01/C02. Test appearance-group classification only within visual scope; evaluate localization error, occlusion, multi-view consistency, calibration drift and uncertainty. Simulate arm kinematics, load, deflection, stability, collisions and injected sensor/actuator faults. Record seeds/configuration/hash.
7. **Physical validation:** bench-calibrate sensors, then guarded unloaded mechanism tests; payload tests only after structural/safety review. Measure outdoor imaging/depth error, localization repeatability, arm deflection, motor current/temperature, limit/E-stop response and stability. Harvesting trials require a separately approved risk assessment and controlled site.

## Acceptance evidence
Vision calibration and visibility; depth/localization error; manipulator kinematics/load/deflection; full power/thermal budget; guarding/E-stop; reproducible firmware build; simulation report; controlled physical test report.

## Initial status
G1–G7: **NOT YET VERIFIED**. This record documents requirements and candidate architecture only; no exact part, supplier, origin clearance, PCB, CAD integration, firmware, simulation or successful harvest is claimed.

**Change control:** changes to camera/depth method, arm geometry, end-effector, payload or stability envelope require impact review. Synthetic simulator geometry/state may provide GT; AI pseudo-labels and manual label correction are not GT.
