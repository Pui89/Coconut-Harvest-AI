# Volume 3 Protocol

## Proposed title

*Safety-Aware Robotic Coconut Harvest Planning and Recovery in Synthetic Orchard Environments*

## Research question and bounded contribution
Can a fail-closed planning and recovery architecture reject unsafe or infeasible harvest proposals and recover to a verified safe state across a reproducible set of synthetic orchard hazards and injected faults?

This is simulation research. It does not certify a machine, authorize cutting, or demonstrate safe physical harvesting.

## Hypotheses to test (not results)
- H1: explicit precondition checks and conservative safety margins reduce simulated constraint violations relative to a nominal planner.
- H2: fault detection and a guarded recovery state machine improve safe-stop/recovery outcomes under injected sensor, localization and path faults.
- H3: treating missing or stale safety inputs as STOP reduces false-safe decisions compared with permissive defaults.

## Hazard and fault catalogue
People/animals in exclusion zones; overhead electrical lines; unstable or sloped base; wind/environmental limits; tree/branch/terrain obstacles; uncertain target pose; invalid/stale camera/depth/calibration; localization jumps; communication loss; blocked path; modelled joint/actuator fault; collection mechanism not ready; unsupported bunch or uncontrolled fall path; emergency-stop activation.

## Safety state machine
`IDLE → ASSESS → PLAN → VERIFY → SUPERVISED_REVIEW → SIMULATED_EXECUTION → COMPLETE`.

Any invalid, missing, stale, contradictory, non-finite or out-of-range safety input transitions to `STOP_HOLD`. Fault handling proceeds through `FAULT_DETECTED → STOP_HOLD → STABILIZE → SAFE_RETREAT_IF_VERIFIED → REPLAN → SUPERVISED_RESET`. Retreat is permitted only when the retreat path is independently checked as safe; otherwise remain stopped. No state produces hardware actuator commands.

## Method
1. Create deterministic orchard and robot-state scenarios with exact hazard locations and state labels.
2. Define task objectives and operational constraints separately from safety constraints.
3. Compare nominal shortest-path planning with constraint-aware planning and a fail-closed safety supervisor.
4. Inject faults at controlled points and record detection, stop, stabilization and recovery transitions.
5. Evaluate collisions, clearance, exclusion-zone violations, unstable configurations, missed faults, false-safe outputs, successful safe stops and recovery completion.
6. Run adversarial and boundary tests: sensor dropout, stale timestamps, contradictory sensors, NaN/Inf, frame mismatch, sudden obstacle, blocked retreat and repeated faults.
7. Repeat across fixed seeds and unseen scenario families; retain every raw state/action/decision log.

## Minimum metrics
Collision rate, exclusion-zone violation rate, minimum obstacle clearance, constraint violation count, false-safe rate, fault detection rate, safe-stop rate, recovery success rate, recovery time, task completion rate, unnecessary stop rate, path length and computation time. A false-safe decision is a critical failure and must be reported explicitly; do not hide it in an aggregate score.

## Baselines and ablations
- Nominal planner vs safety-supervised planner.
- Permissive missing-data default vs fail-closed STOP (as a controlled negative baseline only).
- Recovery disabled vs staged recovery state machine.
- Static vs dynamic obstacles.
- Single fault vs compound fault.
- Fixed vs uncertainty-inflated clearance margins.

## Reproducibility artifacts
Hazard taxonomy, scenario generator, safety constraints, planner implementation, state-machine definition, fault-injection scripts, deterministic scenario seeds, raw decision logs, collision/clearance traces, failure cases, test reports and SHA-256 manifest.

## Publication boundary
Only simulator-defined hazards and tested simulation outcomes may be claimed. No functional-safety certification, real-world risk reduction, field reliability, harvesting success or physical safety claim is permitted without separate engineering verification and supervised physical evidence.


## Joint-trajectory collision screening

For a supplied DH model and joint-space waypoint sequence, interpolate intermediate configurations at a declared maximum per-joint increment. Approximate links as capsules and obstacles as spheres, and inflate obstacle radii by a declared uncertainty margin before checking each sampled configuration. Retain the first collision location, segment fraction, checked-configuration count and model assumptions. A `SAMPLED_CLEAR` result means only that no collision was found at the sampled configurations; it is not a continuous swept-volume proof, dynamic feasibility result, or physical safety validation. See `tools/swept_volume_verifier.py` and `tests/test_swept_volume_verifier.py`.


## 3D hazard/recovery implementation status (2026-12-29)

`tools/orchard_hazard_3d.py` adds deterministic moving spherical hazard schedules and a fail-closed Cartesian segment-to-moving-sphere retreat screen. The future hazard schedule is oracle input. This is not a robot-link swept-volume verifier, a dynamics model, or a physical safety controller. The full V3 3D campaign remains incomplete pending robot geometry, integrated path/hazard timing, an independently implemented retreat verifier and confirmatory family-level experiments.


## Time-aligned 3D robot-link dynamic hazard screening

The new `tools/dynamic_robot_retreat.py` checks a time-aligned DH joint-space retreat against moving spherical hazards. It treats a hazard as active for the entire interval if active at either endpoint, samples each joint segment at a bounded joint increment, and inflates the hazard by an upper bound on robot-link displacement, hazard displacement and a declared uncertainty margin. Missing/wrong-frame/incomplete hazard schedules, joint-limit violations and exhausted sample budgets fail closed to `STOP_HOLD`. The output `RETREAT_VERIFIED_SAMPLED` is limited to this generic capsule/sphere simulation model; it is not a continuous proof, dynamics result or physical safety assurance.

The reproducible pilot runner is `tools/run_dynamic_retreat_campaign.py`. It uses a generic two-revolute-joint fixture, synthetic moving spheres and a separate dense temporal reference sampler. Run with:

```bash
python research/three-volume/tools/run_dynamic_retreat_campaign.py --count 500 --seed 901 --output build/v3-dynamic-retreat-500.json
python -m unittest discover -s research/three-volume/tests -p "test_dynamic_robot_retreat.py" -v
```
