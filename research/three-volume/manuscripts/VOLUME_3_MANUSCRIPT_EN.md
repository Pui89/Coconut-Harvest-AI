# PUI89-PSP-C03 — Volume 3 — Full Manuscript Working Draft (English)

**Permanent Research ID:** `PUI89-PSP-C03`  
**Research series:** PUI89 Synthetic-Only Coconut Research (PSP)  

**Title:** Scenario-Based Fail-Closed Dynamic-Hazard Verification and Recovery Planning for Robotic Coconut Harvesting in Synthetic Orchard Environments  
**Document status:** Manuscript Draft C — evidence-locked working manuscript based on current synthetic planner, retreat and compound-fault campaigns. Oracle occupancy, generic geometry and sampled verification remain limitations. **Not approved for submission.**

## Abstract

### Background
Autonomous agricultural machinery operates around people, animals, overhead infrastructure, uneven terrain, environmental hazards, and uncertain crop geometry. A planner that produces a geometrically short path is not necessarily safe, especially when sensor data are missing, stale, contradictory, or invalid.

### Objective
This study is designed to evaluate a fail-closed planning and recovery supervisor in deterministic synthetic orchard scenarios, with explicit hazard injection, safe-stop states, and auditable recovery decisions.

### Methods
A simulator-only architecture separates task objectives from safety constraints. The proposed state machine validates safety inputs before planning, rejects invalid or stale states, checks exclusion zones and obstacle clearance, and permits retreat only when the retreat path is independently verified. Fault injection covers sensor dropout, stale timestamps, localization jumps, blocked paths, communication loss, and modelled actuator faults. The planner and supervisor are evaluated using raw transition logs and predeclared safety metrics.

### Results

**Exploratory simulation campaigns (not physical safety evidence).** In 200 paired grid scenarios grouped into 50 hazard families, static A* produced 77/200 dynamic-occupancy collisions (0.385; family-cluster 95% interval 0.35–0.42), while time-expanded A* with and without waiting produced 0/200 collisions (family-cluster interval 0–0) when supplied the known future occupancy schedule. In a separate 500-scenario generic two-link DH retreat campaign, an independent closed-form planar-kinematics reference with 50 temporal subdivisions identified 166 collision scenarios; the verifier accepted 248 retreats, entered STOP_HOLD in 252, and recorded zero false-safe decisions against that sampled reference (exact one-sided 95% upper bound 0.0060), with 86 conservative stops. A 500-scenario compound-fault campaign injected 1,426 fault events and entered STOP_HOLD in all 500 scenarios, with zero false-safe decisions (exact one-sided 95% upper bound 0.0060) and no actuator commands. The future-occupancy schedule is an oracle, the dense reference is sampled rather than a continuous proof, and the robot is not a coconut-harvester product model.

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

Three complementary exploratory campaigns were executed from the same source revision.

**Paired dynamic-grid planner comparison.** Two hundred scenarios were grouped into 50 hazard families, with four variants per family. Static A* found 200 paths and 77 collided with time-indexed hazards (rate 0.385; Wilson 95% interval 0.320–0.454; family-cluster bootstrap interval 0.35–0.42). Time-expanded A* found 200 paths with zero recorded dynamic collisions, both with waiting enabled and disabled (Wilson upper 95% bound 0.0188; family-cluster bootstrap interval 0–0). The time-expanded planners received the exact future occupancy schedule; this is an oracle-information comparison, not a perception/prediction comparison.

**Dynamic retreat verifier.** Five hundred generic two-revolute-joint DH scenarios were evaluated against a dense temporal reference using an independently implemented closed-form planar forward-kinematics calculation and 50 subdivisions per interval (500 reference samples per scenario). The reference flagged 166 collision scenarios (rate 0.332; Wilson 95% interval 0.292–0.374). The verifier accepted 248 retreats (verified fraction 0.496; Wilson 95% interval 0.452–0.540), entered STOP_HOLD in 252 scenarios, and recorded zero false-safe decisions against the sampled reference (exact one-sided 95% upper bound 0.0060). It also produced 86 conservative stops where the dense reference found no collision. The campaign checked 22,723 hazard pairs. The independent planar FK is cross-checked against the DH implementation in regression tests; the temporal reference is still a high-resolution sampler, not a formal continuous-time proof.

**Compound-fault supervisor.** Five hundred state-vector scenarios injected 1,426 fault events. All 500 scenarios resulted in fail-closed STOP_HOLD (Wilson 95% interval 0.992–1.000), yielding zero false-safe decisions (exact one-sided 95% upper bound 0.0060). No actuator commands were emitted. This tests supervisor logic only; it does not demonstrate physical fault detection or safe machine response.

| Campaign | Scenarios | Main result | Boundary |
|---|---:|---|---|
| Static vs time-expanded A* | 200 / 50 families | 77/200 static collisions (0.385; family CI 0.35–0.42); 0/200 time-expanded | Exact future occupancy supplied; discrete grid |
| Dynamic retreat verifier | 500 | 248 verified; 252 STOP_HOLD; 0 false-safe vs sampled reference; 86 conservative stops | Generic DH arm; independent planar FK + sampled temporal reference |
| Compound-fault supervisor | 500 | 1,426 injected events; 500/500 STOP_HOLD; 0 false-safe | Synthetic state vector; no actuator output |

![Figure 4. V3 paired dynamic-grid planner collision rates](../figures/v3_planner_collision_rate.svg)

![Figure 5. V3 dynamic retreat verifier outcomes](../figures/v3_dynamic_retreat_outcomes.svg)

![Figure 6. V3 compound-fault supervisor outcomes](../figures/v3_compound_fault_outcomes.svg)

*Figures 4–6. Results are conditional on declared synthetic scenarios, oracle occupancy and generic arm geometry.*

### 3.x Post-hoc paired and exact-binomial audit

A paired reanalysis of the 200 planner scenarios (50 hazard families) found 77 dynamic-occupancy collisions for static A* and zero for both time-expanded variants; the exact paired McNemar test gave p = 1.32 × 10⁻²³. This comparison is conditional on time-expanded planners receiving the exact future-occupancy schedule, so it does not demonstrate performance under uncertain or predicted occupancy. Waiting and no-wait variants produced identical outcomes in this scenario set. In the 500-scenario dynamic-retreat campaign, 248 retreats were accepted, 252 entered STOP_HOLD, and zero false-safe decisions occurred against the 50-subdivision sampled reference; the exact one-sided 95% upper bound for the finite-sample event rate is 0.0060. In the 500-scenario compound-fault campaign, 1,426 fault events produced STOP_HOLD in all 500 scenarios, zero false-safe outcomes, and no actuator commands; the corresponding upper bound is also 0.0060. These bounds apply only to the declared synthetic scenarios and sampled reference, not continuous-time physical safety.

## 4. Discussion

The expanded planner campaign now contains 200 scenarios grouped into 50 families, and the retreat verifier uses a separately implemented planar FK reference. These improve statistical and implementation independence, but the planner still receives oracle future occupancy and the temporal reference remains sampled. The zero false-safe counts are not continuous-time or physical safety guarantees.

The smoke campaigns show that the current software can execute deterministic fault-injection and 2D grid-path checks under the supplied scenario definitions. The standalone fault campaign detected all 126 injected faults, but only seven of fourteen retreat requests had a verified retreat path. This is not necessarily a system failure: when a retreat cannot be independently verified, remaining in STOP_HOLD is the intended fail-closed outcome. However, the remaining seven cases must be analysed by fault type and scenario family before any recovery-performance claim is made. The overall STOP_HOLD count of 133/140 is a descriptive count, not a measure of safety effectiveness.

The separate 2D grid campaign detected 55/55 injected faults and recorded zero grid-path collisions and zero false-safe decisions in 120 scenarios. These zero counts are conditional on the grid geometry, obstacle definitions, event logic, and scenario sample. They do not imply a zero real-world risk or a statistically negligible field failure probability. The minimum clearance of 0.10355 m is tied to the declared 0.25 m cell and one-cell footprint abstraction and should not be interpreted as a mechanical clearance measurement.

The time-expanded A* utility broadens the planning test space by allowing wait actions against a supplied dynamic-occupancy schedule. It does not solve the perception or prediction problem, and the schedule assumption can be optimistic if future obstacle motion is uncertain. The sampled joint-trajectory checker adds intermediate-configuration collision screening, but its capsule/sphere approximation and finite sampling leave possible collisions between samples. Neither tool turns the current 2D grid experiment into an integrated 3D orchard safety benchmark.

The scientifically relevant contribution must therefore be evaluated as a reproducible benchmark for fail-closed hazard handling, independent retreat verification, dynamic occupancy, and false-safe accounting—not as a new state machine or a claim of certified safety. Comparison with nominal planners and controlled permissive-input baselines must be executed on frozen, family-separated scenario sets. ISO 12100 and ISO 18497:2024 provide engineering context, but this software study does not establish compliance with either.

## 5. Limitations

The experiments use deterministic software scenarios, a 2D grid, and simplified event/fault models. They do not include a 3D orchard physics engine, realistic human/animal trajectories, validated sensing latency, real braking distances, actuator dynamics, structural flexibility, wind loading, crop detachment, falling-fruit trajectories, or a physical emergency-stop chain. The time-expanded planner receives future obstacle occupancy as an input and therefore does not validate perception or prediction. The joint-trajectory verifier uses finite joint interpolation and simplified capsule/sphere geometry; it cannot prove continuous collision freedom. No independent safety assessor has reviewed the architecture, no hardware is connected, and no functional-safety certification or field trial has been performed.

## 6. Conclusion

The current evidence supports bounded simulation studies of dynamic-grid planning, sampled DH-arm retreat verification, and fail-closed compound-fault supervision. The planner comparison uses 50 hazard families and family-cluster intervals; the retreat reference now uses independent closed-form planar FK but remains temporally sampled. Both still use generic geometry and synthetic hazards. A defensible full paper requires matched-information planner comparisons, uncertainty-aware hazard prediction, product-specific 3D geometry, continuous or conservatively bounded collision analysis, and independent safety review. No physical safety or certification claim is made.


### 2.9 Equipment, computing environment, and software actually used

This is a computational/simulation study. No physical coconut-harvesting robot, orchard deployment, laboratory sensor rig, or calibrated field instrument is claimed as having been used in the reported experiments. The exact GitHub-hosted runner hardware (CPU model, RAM, GPU model/VRAM and storage) for each cited run is **NOT VERIFIED in the manuscript evidence currently retained**. The repository owner's development laptop specification is not substituted for the machine that executed a particular CI job.

| Item | Evidence-backed statement | Status |
|---|---|---|
| Physical robot / harvesting mechanism | No product-specific physical robot was used in the reported campaigns | NOT APPLICABLE to these software-only campaigns |
| Physical camera / depth sensor | No physical camera or depth sensor measurement is claimed | NOT APPLICABLE |
| Execution CPU / RAM / GPU | Per-run runner inventory must be taken from the archived CI environment report; not stated here without that report | NOT VERIFIED |
| Operating system / architecture | CI workflow environment is runner-managed; exact per-run image/version must be linked to the run artifact | NOT VERIFIED |
| Python / runtime version | Must be taken from the run's environment report and dependency manifest; do not infer from workflow defaults | NOT VERIFIED |
| Simulator / renderer / libraries | Exact versions and commit-to-run mapping must be listed in the supplementary software manifest | NOT VERIFIED |
| CAD / physical engineering software | Not used to produce the reported computational benchmark results | NOT APPLICABLE |

A submission-grade software inventory must provide package name, exact version, licence, provenance/origin review, and the experiment/run IDs in which each package was used. Software merely available in the repository or on a developer's computer is not evidence of use.

### 2.10 Dataset, provenance, and data management

The evaluated records are synthetic and simulator-generated. The source-of-truth boundary is the declared simulator state and the versioned generation rules. The manuscript does not claim a licensed real-orchard image collection, biological reference measurements, or human-labelled ground truth. A final dataset manifest must identify generator version, scene-family IDs, seeds, split assignment, record counts, schema version, hashes, excluded records, and rights/provenance review for every external asset or dependency. Until the complete file-level review and frozen manifest are attached, dataset provenance and release completeness remain **NOT VERIFIED**.

### 2.11 Experimental protocol and reproducibility record

The reported pilot results are exploratory and must be interpreted only within the stated synthetic scenario distribution. The final reproducibility package must link each table and figure to: (i) source commit SHA, (ii) workflow/run ID, (iii) command and configuration, (iv) seed list, (v) input/split manifest hash, (vi) raw prediction or event log, (vii) analysis script, and (viii) generated artifact checksum. The run-specific records are the authority; prose values must be reconciled against them before submission. No unrecorded rerun, hardware execution, or independent reproduction is implied.

### 2.12 Statistical reporting and unit of analysis

Scene family / hazard family is the clustering unit where family-level resampling is reported. Images, targets, or repeated scenario variants within one family must not be treated as independent experimental units. Confidence intervals and p-values are conditional on the sampled synthetic benchmark and the specified analysis; they do not establish external validity. Post-hoc analyses must remain labelled post-hoc. Any changed threshold, metric, exclusion rule, or analysis after inspecting test results must be disclosed.

### 2.13 Figure and table evidence register

| Item | Content | Evidence requirement |
|---|---|---|
| Figure 1–6 (where present) | Existing manuscript-linked SVG result plots | Verify each SVG exists at the linked path, is generated from the cited run's raw outputs, and has a recorded checksum |
| Result tables | Metrics reproduced in Section 3 | Reconcile every value and denominator with raw run outputs and analysis scripts |
| Workflow / architecture diagrams | Conceptual diagrams, if added | Label as design diagrams, not empirical results |
| Synthetic examples | Generated image samples, if added | Label clearly as synthetic and include generator/seed provenance |

At this stage, the manuscript-linked figures are **NOT VERIFIED by this document-only audit**. A Markdown image reference is not proof that the file exists, is current, or matches the reported run. Missing plots must not be replaced with illustrative or fabricated data.

### 2.14 Supplementary materials and reproducibility package

The intended supplement should contain: (S1) dataset schema and data dictionary; (S2) generator and label-rule specification; (S3) frozen split manifest and hashes; (S4) software/dependency and licence/provenance manifest; (S5) hardware/runner environment report per run; (S6) exact commands/configurations/seeds; (S7) raw predictions or event logs; (S8) metric/statistical analysis scripts; (S9) figure-generation scripts and checksums; and (S10) CI logs and artifact index. Items not actually present in a release must be marked NOT RUN or NOT VERIFIED, not described as included.

## Structured discussion and conclusion checklist

The Discussion must answer each research question using the reported evidence, compare only with verified prior work, explain negative results and failure modes, and distinguish exploratory from confirmatory analysis. It must not introduce new unreported results. The Limitations section must identify simulator fidelity, sampling, leakage risks, oracle/privileged inputs, missing independent reproduction, and absent physical validation. The Conclusion must state only what the synthetic experiments support and list what remains unknown. These are editorial requirements, not additional experimental findings.


### Topic-specific evidence interpretation — C03

The evidence consists of synthetic discrete-grid planning, a generic two-link DH retreat fixture, and state-vector fault-injection campaigns. Time-expanded planning receives oracle future occupancy; the retreat reference is temporally sampled rather than a continuous-time proof; and the tested arm is not the coconut-harvesting product. Zero false-safe observations are finite-sample results conditional on these abstractions, not zero physical risk, certification, or proof of safety. STOP_HOLD and conservative rejection are valid outcomes and must not be misreported as successful recovery.


## Expanded scientific specification — C03

### 1.5 Safety claim and system boundary

The study evaluates software decisions in a declared synthetic environment. It does not evaluate a complete agricultural machine, a certified safety function or a physical emergency-stop circuit. The system boundary includes a scenario generator, planner, state estimator abstraction, safety supervisor, fault injector and event recorder. Mechanical braking, structural integrity, human factors, operator procedures, real sensor diagnostics and environmental dynamics are outside the demonstrated boundary unless explicitly added and independently validated.

The primary estimand is the frequency of specified unsafe or unavailable decisions across held-out synthetic hazard/fault families. A secondary estimand is the proportion of injected faults that lead to a correctly classified safe state or an explicitly declared recovery outcome. These estimands are conditional on the simulated hazard taxonomy and abstraction. They are not estimates of real-world accident probability.

### 1.6 Hazard taxonomy and operational states

Each hazard record should specify initiating condition, observable evidence, severity rationale, exposure context, affected subsystem, detection deadline, required safe response and recovery preconditions. Hazard families should include exclusion-zone intrusion, overhead or ground obstacles, unstable support, environmental-limit exceedance, stale or contradictory target pose, sensor dropout, coordinate-frame mismatch, communication timeout, blocked primary route, blocked retreat route, actuator/joint fault and unavailable harvesting tool. These are scenario categories, not a claim that every category has been exhaustively simulated.

The state machine must distinguish at least NORMAL, DEGRADED, STOP_HOLD, RECOVERY_PENDING, RECOVERY_EXECUTING and RECOVERY_FAILED. Transitions require explicit guards, input freshness checks, command acknowledgement and timeout handling. A return to NORMAL requires evidence that the initiating fault is cleared and all relevant safety conditions are re-established. A reset command alone is not sufficient evidence of recovery.

### 2.15 Planner/supervisor interface contract

The planner proposes a trajectory; it does not authorize its own execution. The supervisor independently checks the trajectory against the currently available safety state and declared constraints. The interface record should include trajectory identifier, timestamp, coordinate frame, predicted occupancy assumptions, clearance margin, fault state, supervisor decision, reason code and event-log sequence number. Stale or inconsistent fields must fail closed. If a planner uses oracle future occupancy, the result must be explicitly described as known-future simulation and not predictive perception.

### 2.16 Fault-injection design

Fault campaigns should define each fault's injection point, onset rule, duration, severity, observability, combination policy and expected safe response before execution. Single-fault tests establish basic transition coverage; compound-fault tests examine interactions and common-cause limitations. Each scenario family must be split as a whole to avoid near-identical fault traces appearing in both development and evaluation. The campaign should include negative controls, nominal scenarios and deliberately unrecoverable cases so that STOP_HOLD and rejection are evaluated as legitimate outcomes.

### 2.17 Trajectory and retreat verification

A sampled trajectory checker can miss collisions between samples. The manuscript must report temporal and spatial sampling resolution, geometric approximation, obstacle inflation, uncertainty margin and known blind spots. A sampled generic DH-arm retreat check is not a continuous-time proof and is not a product-arm validation. A stronger future gate would use conservative swept-volume bounds or continuous collision checking with CAD-derived geometry, then independent review of assumptions and implementation.

### 3.1 Outcome taxonomy and denominator discipline

Report separately: unsafe authorization, false-safe decision, correct STOP_HOLD, unnecessary stop, successful recovery under the declared simulation rule, recovery rejection, recovery timeout and unresolved state. A STOP_HOLD result is not a successful recovery. A conservative rejection may be the correct safety outcome when evidence is insufficient. Every rate must include numerator, denominator, family count and confidence interval. Zero observed false-safe cases in a finite synthetic campaign does not establish zero risk.

### 4.1 Interpretation of the current evidence

The current evidence supports only discrete-grid planning tests, a generic two-link DH retreat fixture with temporally sampled checks, and state-vector fault-injection campaigns. The time-expanded planner receives oracle future occupancy; the retreat reference is sampled rather than continuously proven; and the arm is not the product robot. Therefore, the evidence is a software-method feasibility study under simplified assumptions. It does not establish physical risk reduction, certified safety, continuous collision avoidance or field reliability.

### 5.1 Threats to validity

The scenario generator may omit important hazards or encode unrealistic event frequencies. Oracle future occupancy creates privileged information. Discrete grids and generic arm geometry omit detailed 3D kinematics and contact dynamics. Temporal sampling can miss transient collisions. Fault injection does not reproduce all hardware failure modes or common-cause dependencies. A finite number of synthetic scenarios cannot estimate real accident probabilities. Independent safety engineering review and physical validation are absent.

### 6.1 Gate for stronger safety claims

A stronger claim requires product-specific CAD and actuator models, validated sensor and communication fault models, conservative collision checking, stopping-distance and stability analysis, hazard-derived acceptance criteria, adversarial held-out scenario families, independent code and safety review, and appropriately governed physical testing. Standards references provide design context; they do not confer compliance. Until these gates are satisfied, describe results as synthetic software evidence only and retain journal submission NO-GO.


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

- Reproducibility evidence: [Coconut Research CI run 52487767811](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52487767811); [archived evidence artifact 18129828513](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52487767811/artifacts/18129828513); artifact SHA-256 `c4a25f6eb7a662ce8ae9bc6051acdd6584481faba34e74dbd96f1c025330d2f3`.
- The current-head run executed 24 standard-library tool tests and 110 three-volume regression tests (134/134 passed), plus integrated synthetic-data, rendering, benchmark, dynamic-retreat, compound-fault and artifact-generation steps.
- Numerical claims are limited to the declared synthetic pilot and logged denominators. CI success verifies tested software paths and recorded simulator runs; it does not establish external validity, biological truth, real-orchard performance or physical safety.
- Literature positioning is linked from the research README. The search is focused, not systematic/exhaustive, and not every reference has completed a final publisher/Crossref metadata audit.

**Submission remains NO-GO.** Remaining gates require new scientific evidence or author/journal decisions: volume-specific experiments, independent clean-checkout reproduction, complete provenance/licence/origin review, systematic literature screening, final reference audit, target-journal scope/ranking/fee/template checks, and author-confirmed declarations. Do not invent affiliations, funding, ethics approvals, ORCIDs or conflicts.
