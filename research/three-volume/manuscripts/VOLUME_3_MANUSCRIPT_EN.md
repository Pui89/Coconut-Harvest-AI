# PUI89-PSP-C03 — Volume 3 — Full Manuscript Working Draft (English)

**Permanent Research ID:** `PUI89-PSP-C03`  
**Research series:** PUI89 Synthetic-Only Coconut Research (PSP)  

**Title:** Scenario-Based Fail-Closed Dynamic-Hazard Verification and Recovery Planning for Robotic Coconut Harvesting in Synthetic Orchard Environments  
**Document status:** Manuscript Draft D — evidence-locked working manuscript based on current synthetic planner, retreat and compound-fault campaigns. Oracle occupancy, generic geometry and sampled verification remain limitations. **Not approved for submission.**

**International-journal author line (provisional; contribution and author-order confirmation required):** Nuanmanee Phromnil; Olarik Wichai Opanukul.

**Affiliations and CRediT contributions:** Pending direct confirmation from each named author. No affiliation, contribution role, ORCID, funding, or approval is inferred here. This journal-track author line does not apply to the separate promotion-track manuscripts.

## Abstract

### Background
Autonomous agricultural machinery operates around people, animals, overhead infrastructure, uneven terrain, environmental hazards, and uncertain crop geometry. A planner that produces a geometrically short path is not necessarily safe, especially when sensor data are missing, stale, contradictory, or invalid.

### Objective
This study is designed to evaluate a fail-closed planning and recovery supervisor in deterministic synthetic orchard scenarios, with explicit hazard injection, safe-stop states, and auditable recovery decisions.

### Methods
A simulator-only architecture separates task objectives from safety constraints. The proposed state machine validates safety inputs before planning, rejects invalid or stale states, checks exclusion zones and obstacle clearance, and permits retreat only when the retreat path is independently verified. Fault injection covers sensor dropout, stale timestamps, localization jumps, blocked paths, communication loss, and modelled actuator faults. The planner and supervisor are evaluated using raw transition logs and predeclared safety metrics.

### Results

**Fresh synthetic simulation rerun (seed 20261231; not physical safety evidence).** In 200 paired grid scenarios across 50 hazard families, static A* produced 74/200 dynamic-occupancy collisions (0.370; Wilson 95% interval 0.306–0.439; family-cluster interval 0.335–0.405), while time-expanded A* with and without waiting produced 0/200 collisions when supplied exact future occupancy. A 500-scenario generic DH-arm retreat campaign recorded 173 dense-reference collision scenarios, 252 verified retreats, 248 STOP_HOLD outcomes, 75 conservative stops and zero false-safe decisions against a 50-subdivision sampled reference (exact one-sided 95% upper bound 0.00597). A 500-scenario compound-fault campaign injected 1,400 events and entered STOP_HOLD in all 500 scenarios, with zero false-safe scenarios and no actuator commands. A separate 120-scenario grid campaign and 140-scenario fault/recovery campaign also recorded zero collision/unsafe outcomes under their declared synthetic definitions. Oracle occupancy, generic geometry and sampled verification remain decisive limitations.

### Conclusions
The intended contribution is a reproducible simulation protocol for testing fault handling and conservative recovery decisions. It cannot certify a physical machine or establish field safety. A submission requires executable planner/simulator integration, adversarial tests, quantitative results, and a clear comparison with existing agricultural machinery safety principles.

**Keywords:** agricultural robotics; autonomous machinery; safety supervision; fail-closed control; fault injection; recovery planning; synthetic orchard; risk assessment

## 1. Introduction

Agricultural robots work in environments where hazards are not limited to static obstacles. People and animals may enter operating zones; overhead power lines, slopes, unstable ground, wind, foliage, and falling crop loads may alter the risk profile. Perception and localization can fail, and communication or actuation faults may occur during a task. A planner must therefore be supervised by explicit safety constraints and a defined response to uncertainty.

ISO 12100 describes general machinery risk-assessment and risk-reduction principles. The ISO 18497:2024 series addresses design principles, obstacle-protection systems, autonomous operating zones, and verification/validation principles for partially automated, semi-autonomous, and autonomous agricultural machinery. These standards provide engineering context; this simulation study does not demonstrate compliance with them.

Recent agricultural robotics research has also advanced collision-free orchard-manipulator planning using RGB-D sensing and Bi-RRT, and risk-aware orchard path planning using separate guidance-cost and safety-uncertainty maps. These studies demonstrate that a basic A* grid planner or a fail-closed state machine alone is not a novel contribution. This study must therefore focus on a reproducible fault-injection and recovery benchmark, explicit treatment of unverified retreat paths, false-safe accounting, and scenario-family separation. The present 2D grid planner is only a software baseline and does not implement a dynamic orchard physics model, 3D swept-volume collision checking, or independent safety validation.

Research on autonomous agricultural-machine risk assessment has also highlighted limitations in relying only on historical failure data for autonomous systems. Therefore, deterministic scenario generation and controlled fault injection can provide useful repeatable tests, provided that their limits are made explicit.

A 2026 review by Wu, Tian, and Ma surveys harvesting-manipulator structures and motion-planning methods, concluding that single-target geometric planning is relatively well validated while motion-constrained trajectories, online replanning, learning-based planning, and multi-arm coordination still have limited field validation. This reinforces two constraints for the present study: a basic grid planner or a generic fail-closed supervisor is not a novelty claim, and simulator results must be reported at their actual validation level. The potential contribution is a reproducible scenario/fault benchmark with independently verified retreat and explicit false-safe accounting, not a safety guarantee.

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

### 1.4 Related work and novelty positioning

Obstacle-aware agricultural harvesting and uncertainty-aware planning are active research areas. Fu et al. (2026) proposed Push-or-Avoid, combining semantic 3D Gaussian-splatting scene representations, uncertainty propagation and dynamic action shielding for orchard harvesting. Zhao et al. (2026) reviewed manipulator path planning under environmental uncertainty, including multi-objective, contact-aware and learning-based methods. ISO 18497-1/-2/-3/-4:2024 separately addresses machine design principles, obstacle-protection systems, autonomous operating zones, and verification/validation principles. Aby et al. (2024) also cautioned that standards compliance alone does not guarantee safe operation of autonomous agricultural machinery. Therefore, this paper does not claim novelty for generic obstacle avoidance, dynamic planning, STOP/HOLD logic, or safety certification. Its narrow contribution hypothesis is a reproducible fail-closed scenario/fault campaign with explicit false-safe accounting and a separately implemented planar-kinematics reference. The current evidence remains synthetic, uses oracle future occupancy in planner comparisons, and relies on a sampled temporal reference; it is not a continuous safety proof or conformity assessment.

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

The experiment compares a nominal planner with a safety-supervised planner. Safety constraints are evaluated independently of task-cost optimization. At minimum, constraints include exclusion zones, collision geometry, minimum clearance, base-stability envelope, operating-zone boundaries, and sensor validity. The planner must not override a STOP state to improve task completion. The current repository includes a 2D grid A* baseline and a time-expanded A* utility that plans over a supplied future dynamic-occupancy schedule, includes a wait action, and enforces a finite planning horizon. The latter assumes that the obstacle schedule is already known; it does not perceive or predict moving hazards.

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

### 2.7 Metrics and trajectory screening

Report collision rate, exclusion-zone violation rate, minimum clearance, constraint-violation count, false-safe rate, fault-detection rate, safe-stop rate, recovery success rate, recovery time, task-completion rate, unnecessary-stop rate, path length, and computation time. False-safe outputs are critical failures and must be reported separately rather than hidden in a composite score. The new joint-trajectory checker interpolates between supplied DH joint waypoints, models links as capsules and obstacles as spheres, and inflates obstacle radii by a declared uncertainty margin. It reports the first sampled collision and checked-configuration count. A sampled-clear outcome is not a continuous swept-volume proof, dynamic-feasibility result, or physical safety validation.

### 2.8 Reproducibility and statistics

Retain scenario seed, hazard configuration, planner configuration, all state transitions, decisions, constraint checks, fault-injection events, and raw metrics. Split scenarios by family to prevent near-identical scenario leakage. Use family-level resampling for uncertainty intervals. Run a clean-checkout reproduction from a pinned commit.

## 3. Results

The fresh integrated rerun used source commit `0c7dd505fb6a7ac3f5e90d6782855ea86c175853`, master seed 20261231 (dynamic-retreat seed 902), and deterministic synthetic scenarios. Results are reported separately by campaign because their scenario definitions and denominators differ.

**Paired dynamic-grid planner comparison.** Two hundred scenarios were grouped into 50 hazard families, with four variants per family. Static A* found 200 paths and collided with time-indexed hazards in 74/200 scenarios (0.370; Wilson 95% interval 0.306–0.439; family-cluster interval 0.335–0.405). Time-expanded A* found 200 paths with zero recorded dynamic collisions, both with waiting enabled and disabled (Wilson upper 95% bound 0.0188; family-cluster interval 0–0). The time-expanded planners received the exact future-occupancy schedule; this remains an oracle-information comparison, not a perception/prediction comparison. The paired exact McNemar test for static versus time-expanded-with-wait gave p = 1.06 × 10⁻²² (74 discordant pairs, none in the reverse direction).

**Grid hazard/fault campaign.** In 120 2D grid scenarios, 42 contained a dynamic hazard; 28 of those ended in STOP_HOLD and the remaining 14 used a verified simulated replanned path. Forty-eight injected faults were all detected (48/48). No grid-path collision, exclusion-zone violation or false-safe decision was recorded; minimum abstract clearance was 0.1036 m. This clearance belongs to the 0.25 m grid-cell and one-cell-footprint abstraction, not a mechanical measurement.

**Fault/recovery campaign.** A separate 140-scenario event campaign recorded 122 injected and detected faults (fault-detection rate 1.0), 126 safe stops, and 18 recovery attempts, of which 14 succeeded (0.778). No collision, exclusion-zone violation or false-safe decision was recorded under the supplied log definitions. The four unsuccessful recovery attempts must remain visible as unsuccessful outcomes; they are not counted as safe recovery.

**Dynamic retreat verifier.** Five hundred generic two-revolute-joint DH scenarios were evaluated against a dense temporal reference using independently implemented closed-form planar forward kinematics and 50 subdivisions per interval (500 reference samples per scenario). The reference flagged 173 collision scenarios (rate 0.346; Wilson 95% interval 0.306–0.389). The verifier accepted 252 retreats (verified fraction 0.504; Wilson 95% interval 0.460–0.548), entered STOP_HOLD in 248 scenarios, and recorded zero false-safe decisions against the sampled reference (exact one-sided 95% upper bound 0.00597). It produced 75 conservative stops where the reference found no collision and checked 22,178 hazard pairs. The temporal reference remains sampled, not a formal continuous-time proof.

**Compound-fault supervisor.** Five hundred state-vector scenarios injected 1,400 fault events. All 500 scenarios resulted in fail-closed STOP_HOLD, with zero false-safe scenarios (exact one-sided 95% upper bound 0.00597). No actuator commands were emitted. This tests supervisor logic only; it does not demonstrate physical fault detection or safe machine response.

**Table 1. Summary of the fresh synthetic safety and recovery campaigns.**

| Campaign | Scenarios | Main result | Boundary |
|---|---:|---|---|
| Static vs time-expanded A* | 200 / 50 families | Static 74/200 collisions (0.370; family CI 0.335–0.405); time-expanded 0/200 | Exact future occupancy supplied; discrete grid |
| Grid hazard/fault | 120 | 48/48 faults detected; 0 collisions; 0 false-safe; 42 hazard scenarios | 2D grid; abstract clearance 0.1036 m |
| Fault/recovery event log | 140 | 122/122 faults detected; 14/18 recovery attempts succeeded; 0 unsafe outcomes | Declared synthetic event definitions |
| Dynamic retreat verifier | 500 | 252 verified; 248 STOP_HOLD; 0 false-safe vs sampled reference; 75 conservative stops | Generic DH arm; sampled temporal reference |
| Compound-fault supervisor | 500 | 1,400 fault events; STOP_HOLD 500/500; 0 false-safe | Synthetic state vector; no actuator output |

![Figure 4. V3 paired dynamic-grid planner collision rates](../figures/v3_planner_collision_rate.svg)

![Figure 5. V3 dynamic retreat verifier outcomes](../figures/v3_dynamic_retreat_outcomes.svg)

![Figure 6. V3 compound-fault supervisor outcomes](../figures/v3_compound_fault_outcomes.svg)

*Figures 4–6. Results are conditional on declared synthetic scenarios, oracle occupancy and generic arm geometry.*

### 3.1 Statistical and safety-metric boundary

For zero false-safe events in 500 scenarios, the exact one-sided 95% binomial upper bound is 0.00597; this is a finite-sample bound for the declared simulator scenarios only. The evaluator now separates false-safe decisions from unsafe outcomes (collision or exclusion-zone violation), and treats a verified replanned path after a dynamic hazard as distinct from a stop decision. Neither the zero counts nor the confidence bounds establish continuous-time collision freedom, physical risk reduction, product safety or certification.

## 4. Discussion

The seed-20261231 rerun contains 200 paired planner scenarios in 50 families: static A* collided in 74/200, while both time-expanded variants recorded 0/200 under oracle future occupancy. The 500-scenario retreat campaign recorded 252 verified retreats, 248 STOP_HOLD outcomes, 173 reference-collision scenarios and 75 conservative stops, with zero false-safe decisions against a 50-subdivision sampled reference. These improve reproducibility and statistical reporting, but oracle occupancy and sampled verification remain; zero false-safe counts are not continuous-time or physical safety guarantees.

The separate 140-scenario fault/recovery log detected all 122 injected faults and recorded 14 successful recoveries from 18 attempts (four unsuccessful attempts remain failures, not successes). It recorded 126 safe stops and no collision, exclusion-zone violation or false-safe decision under the supplied definitions. These counts are descriptive simulator outcomes, not a measure of real-world safety effectiveness.

The separate 120-scenario 2D grid campaign detected all 48 injected faults, with zero grid-path collisions and zero false-safe decisions. Forty-two scenarios contained a dynamic hazard; 28 stopped and 14 used a verified simulated replanned path. The minimum clearance of 0.1036 m is tied to the declared 0.25 m cell and one-cell footprint abstraction and is not a mechanical clearance measurement. Zero counts remain conditional on the synthetic grid and do not imply zero real-world risk.

The time-expanded A* utility broadens the planning test space by allowing wait actions against a supplied dynamic-occupancy schedule. It does not solve the perception or prediction problem, and the schedule assumption can be optimistic if future obstacle motion is uncertain. The sampled joint-trajectory checker adds intermediate-configuration collision screening, but its capsule/sphere approximation and finite sampling leave possible collisions between samples. Neither tool turns the current 2D grid experiment into an integrated 3D orchard safety benchmark.

The scientifically relevant contribution must therefore be evaluated as a reproducible benchmark for fail-closed hazard handling, independent retreat verification, dynamic occupancy, and false-safe accounting—not as a new state machine or a claim of certified safety. Comparison with nominal planners and controlled permissive-input baselines must be executed on frozen, family-separated scenario sets. ISO 12100 and ISO 18497:2024 provide engineering context, but this software study does not establish compliance with either.

## 5. Limitations

The experiments use deterministic software scenarios, a 2D grid, and simplified event/fault models. They do not include a 3D orchard physics engine, realistic human/animal trajectories, validated sensing latency, real braking distances, actuator dynamics, structural flexibility, wind loading, crop detachment, falling-fruit trajectories, or a physical emergency-stop chain. The time-expanded planner receives future obstacle occupancy as an input and therefore does not validate perception or prediction. The joint-trajectory verifier uses finite joint interpolation and simplified capsule/sphere geometry; it cannot prove continuous collision freedom. No independent safety assessor has reviewed the architecture, no hardware is connected, and no functional-safety certification or field trial has been performed.

## 6. Conclusion

The current evidence supports bounded simulation studies of dynamic-grid planning, sampled DH-arm retreat verification, and fail-closed compound-fault supervision. The new planner comparison uses 50 hazard families (74/200 static collisions vs 0/200 time-expanded under oracle occupancy); the retreat verifier reports 252/500 verified paths, 248 STOP_HOLD and 0 false-safe against a sampled reference; the compound-fault supervisor entered STOP_HOLD in 500/500 scenarios after 1,400 injected events. These campaigns still use generic geometry and synthetic hazards. A defensible full paper requires matched-information planner comparisons, uncertainty-aware hazard prediction, product-specific 3D geometry, continuous or conservatively bounded collision analysis, and independent safety review. No physical safety or certification claim is made.

## Declarations

Funding, conflicts, ethics, author contributions, AI-use disclosure, and data/code availability must be completed from actual records and journal-specific rules. Do not invent affiliations, ORCID identifiers, funding, or approvals.

## Related-work update — 2026-12-29

Recent work already addresses dynamic geometry and inter-sample clearance in agricultural robot navigation (Ge et al., 2026), vision-based fault diagnosis and self-recovery in fruit-harvesting robots (Sun et al., 2026), and integrated harvesting-target positioning with robotic-arm obstacle avoidance (Xu, 2026). Orchard manipulator planning and risk-aware planning are also established (Liu et al., 2024; Ma et al., 2024; Wu et al., 2026). Therefore, dynamic hazard screening, motion-bound inflation, fault injection, STOP_HOLD, or a generic recovery state machine are not claimed as novel algorithms. The potential contribution is a frozen, reproducible coconut-orchard hazard/fault benchmark that links hazard timing, planner decisions, independently checked retreat feasibility, and false-safe accounting. The newly implemented DH-arm checker is a generic simulation component; it is not a continuous collision proof, a product-robot safety controller, or evidence of standards compliance.

## References

1. International Organization for Standardization. (2010). *ISO 12100:2010 Safety of machinery — General principles for design — Risk assessment and risk reduction*. https://www.iso.org/standard/51528.html
2. International Organization for Standardization. (2024). *ISO 18497-1:2024 Agricultural machinery and tractors — Safety of partially automated, semi-autonomous and autonomous machinery — Part 1: Machine design principles and vocabulary*. https://www.iso.org/standard/82684.html
3. International Organization for Standardization. (2024). *ISO 18497-2:2024 Agricultural machinery and tractors — Safety of partially automated, semi-autonomous and autonomous machinery — Part 2: Design principles for obstacle protection systems*. https://www.iso.org/standard/82686.html
4. International Organization for Standardization. (2024). *ISO 18497-3:2024 Agricultural machinery and tractors — Safety of partially automated, semi-autonomous and autonomous machinery — Part 3: Autonomous operating zones*. https://www.iso.org/standard/82687.html
5. International Organization for Standardization. (2024). *ISO 18497-4:2024 Agricultural machinery and tractors — Safety of partially automated, semi-autonomous and autonomous machinery — Part 4: Verification methods and validation principles*. https://www.iso.org/standard/82688.html
6. Aby, G. R., Issa, S. F., & Chowdhary, G. (2024). Safety Risk Assessment of an Autonomous Agricultural Machine. *Journal of Agricultural Safety and Health, 30*(1), 1–15. https://doi.org/10.13031/jash.15756
7. Liu, Z., Sampurno, R. M., Abeyrathna, R. M. R. D., Nakaguchi, V. M., & Ahamed, T. (2024). Development of a Collision-Free Path Planning Method for a 6-DoF Orchard Harvesting Manipulator Using RGB-D Camera and Bi-RRT Algorithm. *Sensors, 24*(24), 8113. https://doi.org/10.3390/s24248113
8. Song, L., Bai, Z., Ma, W., Yang, S. X., Hong, S., & Su, L. (2026). Risk-aware Neural Lazy-Theta* path planning for orchard picking robots in complex terrains. *Computers and Electronics in Agriculture, 251*, 112015. https://doi.org/10.1016/j.compag.2026.112015

9. Wu, Y., Tian, Z., & Ma, W. (2026). Research status and challenges of robot arms and motion path planning for ground-based fruit and vegetable harvesting robots. *Agronomy, 16*(19), 1915. https://doi.org/10.3390/agronomy16191915

10. Sun, M., Zhao, C., Yang, L., Liu, H., Hu, S., & Xiong, Y. (2026). Vision-based early fault diagnosis and self-recovery for strawberry harvesting robots. *Artificial Intelligence in Agriculture*, in press, corrected proof (available online 2 June 2026). https://doi.org/10.1016/j.aiia.2026.05.009
11. Ge, Z., Lu, W., Gao, H., & Chen, P. (2026). Morphology-aware model predictive path integral control for agricultural robot navigation. *Frontiers in Robotics and AI, 13*. https://doi.org/10.3389/frobt.2026.2033499
12. Xu, Y. (2026). Harvesting target positioning and robotic arm obstacle avoidance algorithm based on improved YOLOv8 and BIT*. *Frontiers in Mechanical Engineering, 12*, 1741396. https://doi.org/10.3389/fmech.2026.1741396

**Reference verification note:** confirm standard editions/status and complete article metadata immediately before submission.



13. Fu, H., Li, T., Feng, Q., & Chen, L. (2026). Push-or-Avoid: Deep reinforcement learning of obstacle-aware harvesting for orchard robots. *Agriculture, 16*(6), 670. https://doi.org/10.3390/agriculture16060670
14. Zhao, J., Yu, Y., Wu, G., Chen, L., & Zhu, Q. (2026). Path planning for agricultural harvesting manipulators under environmental uncertainty: Optimization objectives, engineering trade-offs, and learning-based adaptation. *Smart Agricultural Technology, 14*, 102418. https://doi.org/10.1016/j.atech.2026.102418

## Revision B — additional implementation and evidence boundary

This revision incorporates the CPU-first tools added to the research branch: scene-family cluster bootstrap and calibration metrics (Volume 1); sampled joint-grid workspace estimation and first-order pose covariance propagation (Volume 2); time-expanded dynamic-occupancy A* and sampled joint-trajectory collision screening (Volume 3). The focused regression tests are included in the repository's three-volume suite. On commit `7905f7a1f3d6c99b3bec1456fe980acd1e3e744b`, the automatically triggered Coconut Research CI passed 95/95 tests (24 existing tool tests plus 71 three-volume tests) on both push and pull-request events. A subsequent README-only correction is present at commit `cab4ef2e22947a47d7e2fab2d1700828256fb0b3`; its repository-wide workflow rerun must be checked separately. Passing software tests verifies tested code paths and invariants, not the scientific hypotheses or the validity of the simulator as a model of real orchards.


## Revision B2 — experiment protocol and Thai manuscript harmonization — 2026-12-29

The repository now includes the prospective [Three-Volume Experiment Preregistration and Evaluation Matrix](../EXPERIMENT_PREREGISTRATION_AND_EVALUATION_MATRIX.md). It specifies family-level split isolation, deterministic run identity, cluster-aware uncertainty analysis, raw evidence retention, volume-specific factors/baselines/metrics, negative controls and stop/go gates. It is a protocol document; no new confirmatory experiment is claimed.

The Thai companion manuscripts were harmonized to this Draft B evidence boundary in commit `e361ee66bf2ff157d7597d2a3b086cb7c03e8ed2`. All six manuscripts are working drafts. Full scientific benchmark execution, novelty validation, independent reproduction and journal approval remain open. **Submission status: NO-GO.**


## Documentation closeout — 2026-12-29

**GPT documentation status:** complete for the evidence currently available in the repository. This is a full-text, evidence-bounded working manuscript, not a journal-ready or accepted paper.

- Latest verified GitHub Actions evidence: [Coconut Research CI run 52820934589](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52820934589) — successful on tested source commit `0c7dd505fb6a7ac3f5e90d6782855ea86c175853`; [evidence artifact 18270791114](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52820934589/artifacts/18270791114). The run completed 24 standard-library tests and 116 three-volume regression tests (140/140 total), plus fresh-seed integrated synthetic campaigns.
- The tested source commit completed 24 standard-library tool tests and 116 three-volume regression tests (140/140 passed), plus shared-data audit, 800-scene rendering audit, integrated V1/V2/V3 campaigns, dynamic-retreat, compound-fault and artifact-generation steps. All 12 PR workflow checks completed successfully.
- Numerical claims are limited to the declared synthetic pilot and logged denominators. CI success verifies tested software paths and recorded simulator runs; it does not establish external validity, biological truth, real-orchard performance or physical safety.
- Literature positioning is linked from the research README. The search is focused, not systematic/exhaustive, and not every reference has completed a final publisher/Crossref metadata audit.

**Submission remains NO-GO.** Remaining gates require new scientific evidence or author/journal decisions: volume-specific experiments, independent clean-checkout reproduction, complete provenance/licence/origin review, systematic literature screening, final reference audit, target-journal scope/ranking/fee/template checks, and author-confirmed declarations. Do not invent affiliations, funding, ethics approvals, ORCIDs or conflicts.
