# Coconut Harvester — 20 m Reach First-Order Feasibility Screening

**Date:** 29 December 2026  
**Status:** Screening calculation only; not a material selection, structural design, safe-working-load rating, or manufacturing release.

## Critical existing-code findings
The prior `kinematic_solver.py` asserted collision-free for every path, returned a fallback path even if the goal was not reached, and generated random IK solutions. The pipeline also returned a `planned` status and a hard-coded harvest pose. These paths have now been changed to fail closed: no waypoints, no fabricated IK solutions, no actuation authorization. The legacy URDF cutter joint was removed. The URDF remains a two-wheel research mockup with an unverified 8 m mast and is not a validated robot model.

## Illustrative assumptions
Uniform 20 m cantilever square hollow section: 250 mm outside, 10 mm wall; steel-like density 7,850 kg/m³ and Young's modulus 200 GPa; 50 kg tip mass; 800 kg base; 2.0 m outrigger half-span; static gravity only. These are explicit sensitivity assumptions, not selected hardware.

## Calculated 20 m screen
- Boom mass: **1,507.2 kg**
- Base-root bending moment: **157.7 kN·m**
- Nominal linear-elastic bending stress: **213.5 MPa**
- Linear-elastic tip deflection: **0.872 m**
- Base restoring moment: **15.7 kN·m**
- Restoring/overturning ratio: **0.100**, versus screening target 1.5
- Result: **FAIL_SCREENING_ONLY**

Nine-case sweep (10/15/20 m x 250/400/600 mm assumed square hollow sections) is in `reports/COCONUT_HARVESTER_MECHANICAL_SENSITIVITY_20261229.csv`. All nine cases fail the illustrative 1.5 restoring-moment screening target under the same 800 kg base/2 m half-span assumptions.

## Conclusion
A simple long cantilever is not a credible 20 m mobile harvester architecture under these assumptions. This does not prove every 20 m architecture impossible; it shows that extending the current arm is not an acceptable engineering answer. Study a ground-anchored/guyed mast, staged support, larger stabilisation footprint or different harvesting workflow. Each requires a new load path, soil/anchor design, wind/dynamic/fatigue/buckling analysis, structural verification and guarded tests.

The model omits telescopic overlaps, joint flexibility, fatigue, buckling, wind, dynamic amplification, soil compliance, ground slope and manufacturing tolerances. No reach, payload, boom section, base mass, outrigger or actuator rating is released. 30 m machine reach is not analysed or claimed.
