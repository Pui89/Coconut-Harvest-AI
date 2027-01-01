# PUI89-PSP-C03 — Supplementary Materials (working specification)

**Status:** PARTIAL.

## S1. Planner scenario model
- Paired static A* and time-expanded A* comparison.
- 200 scenarios across 50 scenario families.
- Static planner receives static occupancy; time-expanded variants receive exact future occupancy schedule (oracle).
- Grid is discrete; the result does not establish continuous-time or physical collision avoidance.

## S2. 3D hazard schedule
Source: `tools/orchard_hazard_3d.py`.
- Deterministic hazards include person-exclusion, falling-coconut, moving-branch, terrain-obstacle and electrical-exclusion classes.
- Hazard trajectories are generated from seeded synthetic schedules.
- Oracle schedule is explicit in source and must remain explicit in paper interpretation.
- Spherical hazard geometry and simplified motion are not a calibrated model of real hazards.

## S3. Retreat verification
Source: `tools/run_dynamic_retreat_campaign.py`.
- 500 scenarios on a generic two-link DH arm.
- 252 accepted retreat decisions; 248 STOP_HOLD.
- Dense temporal sampler is a finite reference, not a continuous proof.
- Retain the 173 sampled reference-collision count and distinguish conservative stops from collisions.

## S4. Compound-fault supervisor
Source: `tools/run_compound_fault_campaign.py`.
- 500 scenarios, 1,400 injected fault events.
- 500/500 STOP_HOLD; zero false-safe scenarios in this finite synthetic campaign.
- No actuator commands; supervisor logic only.
- No physical E-stop, motor-disable, sensor-fault or communications-fault test is claimed.

## S5. Required visual plates (not yet delivered)
1. Hazard scenario top/side snapshots with labels and time-step.
2. Static A* path with dynamic collision highlighted.
3. Time-expanded path with wait action and oracle occupancy shown.
4. Retreat path accepted by the sampled verifier.
5. STOP_HOLD case with the blocking hazard/constraint identified.
6. Compound-fault timeline with fail-closed state transitions.

## S6. Negative results and limitations
- Static A*: 74/200 dynamic collisions.
- Time-expanded: 0/200 only under exact oracle future occupancy.
- Retreat: 248/500 STOP_HOLD; four failed recovery attempts in the separate 18-attempt event/recovery campaign.
- No continuous-time collision proof, physical robot validation, product geometry, risk reduction study or functional-safety certification.

## S7. Data/code
Scenario JSONL, hazard schedules, trajectories, fault logs, raw summary JSON and source hashes must be frozen and attached before submission.
