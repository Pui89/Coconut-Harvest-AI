# Volume 3 — Full Manuscript Working Draft (English)

**Title:** Safety-Aware Robotic Coconut Harvest Planning and Recovery in Synthetic Orchard Environments  
**Document status:** Manuscript Draft A — safety case framing and simulation protocol drafted; planner, fault simulator, experiments, results, and independent review remain open. **Not for journal submission.**

## Abstract

### Background
Autonomous agricultural machinery operates around people, animals, overhead infrastructure, uneven terrain, environmental hazards, and uncertain crop geometry. A planner that produces a geometrically short path is not necessarily safe, especially when sensor data are missing, stale, contradictory, or invalid.

### Objective
This study is designed to evaluate a fail-closed planning and recovery supervisor in deterministic synthetic orchard scenarios, with explicit hazard injection, safe-stop states, and auditable recovery decisions.

### Methods
A simulator-only architecture separates task objectives from safety constraints. The proposed state machine validates safety inputs before planning, rejects invalid or stale states, checks exclusion zones and obstacle clearance, and permits retreat only when the retreat path is independently verified. Fault injection covers sensor dropout, stale timestamps, localization jumps, blocked paths, communication loss, and modelled actuator faults. The planner and supervisor are evaluated using raw transition logs and predeclared safety metrics.

### Results
**Partial software implementation; integrated safety experiment pending.** The repository now contains a deterministic 2D A* grid planner with footprint inflation, timestamp-aware fail-closed supervision, a seeded simulation fault/retreat campaign generator, and safety/recovery log metrics. These components are not yet integrated into a dynamic 3D orchard simulator, do not implement swept-volume collision checking or human/animal dynamics, and are not a safety controller. No safety improvement or real-world risk reduction is claimed.

### Conclusions
The intended contribution is a reproducible simulation protocol for testing fault handling and conservative recovery decisions. It cannot certify a physical machine or establish field safety. A submission requires executable planner/simulator integration, adversarial tests, quantitative results, and a clear comparison with existing agricultural machinery safety principles.

**Keywords:** agricultural robotics; autonomous machinery; safety supervision; fail-closed control; fault injection; recovery planning; synthetic orchard; risk assessment

## 1. Introduction

Agricultural robots work in environments where hazards are not limited to static obstacles. People and animals may enter operating zones; overhead power lines, slopes, unstable ground, wind, foliage, and falling crop loads may alter the risk profile. Perception and localization can fail, and communication or actuation faults may occur during a task. A planner must therefore be supervised by explicit safety constraints and a defined response to uncertainty.

ISO 12100 describes general machinery risk-assessment and risk-reduction principles. The ISO 18497:2024 series addresses design principles, obstacle-protection systems, autonomous operating zones, and verification/validation principles for partially automated, semi-autonomous, and autonomous agricultural machinery. These standards provide engineering context; this simulation study does not demonstrate compliance with them.

Recent agricultural robotics research has also advanced collision-free orchard-manipulator planning using RGB-D sensing and Bi-RRT, and risk-aware orchard path planning using separate guidance-cost and safety-uncertainty maps. These studies demonstrate that a basic A* grid planner or a fail-closed state machine alone is not a novel contribution. This study must therefore focus on a reproducible fault-injection and recovery benchmark, explicit treatment of unverified retreat paths, false-safe accounting, and scenario-family separation. The present 2D grid planner is only a software baseline and does not implement a dynamic orchard physics model, 3D swept-volume collision checking, or independent safety validation.

Research on autonomous agricultural-machine risk assessment has also highlighted limitations in relying only on historical failure data for autonomous systems. Therefore, deterministic scenario generation and controlled fault injection can provide useful repeatable tests, provided that their limits are made explicit.

### 1.1 Research question

Can a fail-closed planning and recovery architecture reject unsafe or infeasible harvest proposals and return to a verified safe state across reproducible synthetic orchard hazards and injected faults?

### 1.2 Objectives

1. Define a hazard taxonomy and separate task objectives from safety constraints.
2. Implement a simulation-only state machine with conservative input validation.
3. Evaluate planning under static and dynamic obstacles, exclusion zones, and clearance constraints.
4. Inject sensor, localization, communication, route, and actuator-model faults.
5. Quantify collision, constraint violations, false-safe decisions, safe stops, and recovery outcomes.
6. Preserve raw state-transition and decision logs for independent reproduction.

### 1.3 Hypotheses

- H1: Explicit precondition checks and conservative margins reduce simulated constraint violations relative to a nominal planner.
- H2: A guarded recovery state machine improves safe-stop and recovery outcomes under controlled faults.
- H3: Treating missing, invalid, stale, contradictory, or non-finite safety inputs as STOP reduces false-safe outputs compared with permissive defaults.

## 2. Materials and Methods

### 2.1 Scope and safety boundary

The work is limited to simulation. It has no hardware actuator command path and cannot establish physical risk reduction, functional-safety certification, or safe field harvesting. Standards are used as design references, not as certification criteria for this software experiment.

### 2.2 Hazard taxonomy

The scenario generator should include:
- Human or animal entry into a declared exclusion zone.
- Overhead electrical lines and other overhead obstacles.
- Sloped, unstable, or low-traction base conditions.
- Wind or environmental conditions beyond declared limits.
- Trunk, branch, foliage, terrain, and equipment obstacles.
- Uncertain or stale target pose.
- Invalid, stale, contradictory, or missing camera/depth/calibration data.
- Localization discontinuity or frame mismatch.
- Communication loss and command timeout.
- Blocked nominal path or blocked retreat path.
- Modelled joint/actuator fault.
- Collection mechanism not ready or unsupported crop load.
- Emergency-stop activation.

Hazard severity and likelihood are scenario parameters, not field-risk estimates. Any risk score must be labelled as a simulator-relative prioritization metric.

### 2.3 State machine and fail-closed policy

Nominal simulation flow:

`IDLE → ASSESS → PLAN → VERIFY → SUPERVISED_REVIEW → SIMULATED_EXECUTION → COMPLETE`

Fault flow:

`FAULT_DETECTED → STOP_HOLD → STABILIZE → SAFE_RETREAT_IF_VERIFIED → REPLAN → SUPERVISED_RESET`

Any safety input that is missing, invalid, stale, contradictory, non-finite, or outside its declared range causes `STOP_HOLD`. Retreat is permitted only if an independent safety check establishes that the retreat path is clear and feasible. If that cannot be established, the system remains stopped. No transition issues physical actuator commands.

### 2.4 Planner and safety supervisor

The experiment must compare a nominal planner with a safety-supervised planner. Safety constraints must be evaluated independently of task-cost optimization. At minimum, constraints include exclusion zones, collision geometry, minimum clearance, base stability envelope, operating-zone boundaries, and sensor validity. The planner must not override a STOP state to improve task completion.

### 2.5 Fault injection

Faults are injected at controlled scenario states and recorded with a deterministic seed and injection index. Cases include single and compound faults: sensor dropout, stale timestamp, contradictory sensors, NaN/Inf values, frame mismatch, localization jump, sudden obstacle, blocked retreat, communication loss, modelled actuator fault, and emergency stop. Tests must include boundary conditions and repeated faults during recovery.

### 2.6 Recovery policy

Recovery stages are:
1. Detect and classify the fault.
2. Enter STOP_HOLD and inhibit simulated task progression.
3. Stabilize the simulated system state.
4. Independently evaluate any retreat path.
5. Retreat only if all required conditions are verified.
6. Replan under updated state and hazard constraints.
7. Require supervised reset before resuming the task.

The implementation must distinguish a successful safe stop from successful recovery. Remaining stopped is the correct outcome when retreat cannot be proven safe.

### 2.7 Metrics

Report collision rate, exclusion-zone violation rate, minimum clearance, constraint-violation count, false-safe rate, fault-detection rate, safe-stop rate, recovery success rate, recovery time, task-completion rate, unnecessary-stop rate, path length, and computation time. False-safe outputs are critical failures and must be reported separately rather than hidden in a composite score.

### 2.8 Reproducibility and statistics

Retain scenario seed, hazard configuration, planner configuration, all state transitions, decisions, constraint checks, fault-injection events, and raw metrics. Split scenarios by family to prevent near-identical scenario leakage. Use family-level resampling for uncertainty intervals. Run a clean-checkout reproduction from a pinned commit.

## 3. Results

**Preliminary simulation smoke evidence (CI run 52333402010; not a physical safety result).** A standalone seeded fault campaign ran 140 scenarios: 126 injected faults were detected (126/126); 14 retreat requests were evaluated, of which 7 had a verified retreat path (7/14); 133/140 scenarios entered STOP_HOLD (0.95). The supplied logs recorded zero collisions, exclusion-zone violations, and false-safe decisions. A separate 2D grid replanning campaign ran 120 scenarios, including 39 dynamic-hazard scenarios and 55 injected faults; all 55 injected faults were detected, 20/39 hazard scenarios entered STOP_HOLD (0.5128), and the grid-path audit recorded zero path collisions and zero false-safe decisions. Minimum grid clearance was 0.10355 m under the declared 0.25 m cell and one-cell footprint model.

These are deterministic software/simulation smoke metrics only. They are conditional on the scenario generator and event definitions; they are not accident rates, risk-reduction estimates, physical collision tests, or safety certification. The 2D grid does not model 3D swept volumes, human/animal dynamics, real stopping distances, or orchard physics.

## 4. Discussion — Required analysis after execution

The discussion must distinguish the benefits of conservative software supervision in a simulator from evidence of machine safety. It must compare the architecture with ISO 12100 risk-reduction principles and relevant parts of ISO 18497:2024 without claiming compliance. It must analyze which fault types are detected, which remain latent, whether the recovery path is genuinely independent, and when remaining in STOP_HOLD is the only acceptable outcome.

A lower simulated collision count does not establish a lower field accident rate. Simulator hazards may omit human behaviour, crop dynamics, structural failure, wind loading, mechanical stopping distance, sensor degradation, and common-cause failures. These limits must be discussed explicitly.

## 5. Limitations

The current repository contains a 2D grid A* baseline, a timestamp-aware fail-closed supervisor, a standalone seeded fault-campaign generator, and an integrated 2D grid hazard/replanning smoke campaign, but not an integrated 3D orchard planner, realistic collision/swept-volume simulation, dynamic human/animal hazard model, or validated physical recovery route. The software is not a certified safety controller. No hardware interface is in scope. The simulator cannot represent all real orchard hazards or establish functional safety.

## 6. Conclusion

This draft defines a fail-closed simulation protocol for robotic coconut-harvest planning and recovery. The contribution remains provisional until the planner, hazard model, fault injection, quantitative evaluation, and reproduction evidence are complete. It is not a safety certification or a claim of safe physical harvesting.

## Declarations

Funding, conflicts, ethics, author contributions, AI-use disclosure, and data/code availability must be completed from actual records and journal-specific rules. Do not invent affiliations, ORCID identifiers, funding, or approvals.

## References

1. International Organization for Standardization. (2010). *ISO 12100:2010 Safety of machinery — General principles for design — Risk assessment and risk reduction*. https://www.iso.org/standard/51528.html
2. International Organization for Standardization. (2024). *ISO 18497-1:2024 Agricultural machinery and tractors — Safety of partially automated, semi-autonomous and autonomous machinery — Part 1: Machine design principles and vocabulary*. https://www.iso.org/standard/82684.html
3. International Organization for Standardization. (2024). *ISO 18497-2:2024 Agricultural machinery and tractors — Safety of partially automated, semi-autonomous and autonomous machinery — Part 2: Design principles for obstacle protection systems*. https://www.iso.org/standard/82686.html
4. International Organization for Standardization. (2024). *ISO 18497-3:2024 Agricultural machinery and tractors — Safety of partially automated, semi-autonomous and autonomous machinery — Part 3: Autonomous operating zones*. https://www.iso.org/standard/82687.html
5. International Organization for Standardization. (2024). *ISO 18497-4:2024 Agricultural machinery and tractors — Safety of partially automated, semi-autonomous and autonomous machinery — Part 4: Verification methods and validation principles*. https://www.iso.org/standard/82688.html
6. Aby, G. R., Issa, S. F., & Chowdhary, G. (2024). Safety Risk Assessment of an Autonomous Agricultural Machine. *Journal of Agricultural Safety and Health, 30*(1), 1–15. https://doi.org/10.13031/jash.15756
7. Liu, Z., Sampurno, R. M., Abeyrathna, R. M. R. D., Nakaguchi, V. M., & Ahamed, T. (2024). Development of a Collision-Free Path Planning Method for a 6-DoF Orchard Harvesting Manipulator Using RGB-D Camera and Bi-RRT Algorithm. *Sensors, 24*(24), 8113. https://doi.org/10.3390/s24248113
8. Song, L., Bai, Z., Ma, W., Yang, S. X., Hong, S., & Su, L. (2026). Risk-aware Neural Lazy-Theta* path planning for orchard picking robots in complex terrains. *Computers and Electronics in Agriculture, 251*, 112015. https://doi.org/10.1016/j.compag.2026.112015

**Reference verification note:** confirm standard editions/status and complete article metadata immediately before submission.
