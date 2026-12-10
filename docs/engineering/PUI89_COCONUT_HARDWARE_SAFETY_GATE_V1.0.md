# Coconut Harvest AI — Hardware Safety Gate Addendum V1.0

**Status:** SPECIFIED — NOT IMPLEMENTED IN HARDWARE; NOT TESTED; NOT VALIDATED  
**Parent standard:** PUI89 Robotics & Mobile Systems Hardware Safety Gate V1.0

## Product-specific scope
Ground-based coconut bunch assessment and proposed boom/harvesting platform. Tree climbing is out of scope. Image-based maturity assessment and mechanical harvesting are separate verification streams. The 0–30 m reach is a research/design scope, not demonstrated capability or an approved operating envelope.

## Required design checks
- Base stability under boom extension, slew, elevation, emergency stop, wind, uneven ground, and maximum intended supported load. Define a no-go stability envelope and physical outriggers/anchoring where required.
- Boom structural loads, buckling, fatigue, deflection, joint backlash, hose/cable routing, pinch/crush guarding, and safe maintenance lockout.
- Reach envelope and load chart by boom angle, extension, height, and ground slope; prove no operation outside validated combinations. Treat 0–30 m as unverified until instrumented tests demonstrate each approved envelope.
- Bunch mass estimation uncertainty, grasp/support retention, cut-force limits, dropped-load exclusion zone, catcher/bin capacity, and safe failure if a bunch snags or falls.
- Cutting tool guarding, two-step human authorization, physical interlock, safe blade state during jam/recovery, and independent emergency energy isolation.
- Verify one-bunch-per-cycle workflow without assuming reach, cut quality, or throughput before testing.

## Perception and task boundaries
- Distinguish four visual maturity classes (young/light green, mature/dark green, yellow, brown) and preserve UNKNOWN/AMBIGUOUS when occluded or uncertain.
- Image maturity classification must not autonomously trigger a cut. Require human confirmation of target bunch, exclusion zone, support readiness, and cut authorization.
- Validate localization and depth/range independently across lighting, foliage occlusion, weather, camera motion, and variable bunch geometry. Vision confidence is not a mechanical safety rating.

## Controlled-test prerequisites
Use an unoccupied, barricaded test zone; begin with inert payloads and disabled cutting mechanism; progress only through approved staged loads and boom envelopes. No person may stand beneath or within the potential dropped-load/swing envelope. Define wind, slope, ground-bearing, and overhead-clearance limits before any powered boom test.

## Product acceptance evidence
Boom/load/stability calculations reviewed; structural and fatigue evidence; calibrated load/range instruments; E-stop and isolation test; guarding/interlock tests; inert-load retention and drop-zone tests; staged reach envelope results; maturity model confusion/abstention evidence; signed test authorization. All are currently NOT YET VERIFIED.
