# COCONUT-PROMOTION-03
## Safety-Aware Robotic Coconut Harvest Planning and Fault Recovery in Synthetic Orchard Environments

**English manuscript — translated working draft 0.1**  
**Thai source:** `03_SAFETY_AWARE_COCONUT_HARVEST_PLANNING_FAULT_RECOVERY_TH.md`  
**Status:** Technical working draft; not submission-ready. Requires technical review, reference verification, author confirmation, and additional non-oracle and physical validation if real-world claims are intended.

> **Promotion-track separation.** This manuscript belongs to the three-work promotion dossier and is separate from PSP-C01/PSP-C02/PSP-C03 journal planning. It does not establish that the applicant performed every research task or that the work is an official Department of Agriculture output.
>
> **Evidence boundary.** All results are from synthetic scenarios and simulation. They do not certify real machinery, establish field safety, or demonstrate compliance with machinery-safety standards.

## Abstract

### Background
Autonomous agricultural machinery operates near people, animals, overhead structures, slopes, and environmental hazards. A short planned path is not necessarily safe, particularly when sensor inputs are missing, stale, conflicting, or invalid.

### Objective
This study examines a fail-closed planning and recovery-supervisor architecture in deterministic simulated orchard scenarios, with explicit fault injection, defined safe-stop states, and auditable recovery decisions.

### Methods
The simulated architecture separates task objectives from safety constraints. A state machine checks safety inputs before planning, rejects invalid or stale states, enforces exclusion zones and obstacle clearance, and permits retreat only after an independent retreat-path check. Fault injections include sensor dropout, stale timestamps, localization jumps, blocked paths, communication loss, and actuator faults in the model. Planner and supervisor behaviour is evaluated using raw transition logs and predeclared safety metrics.

### Results
In a paired 200-scenario dynamic-grid campaign across 50 hazard families, static A* collided with dynamic occupancy in 74/200 scenarios (0.370; Wilson 95% interval 0.306–0.439; family-cluster interval 0.335–0.405). Time-expanded A* with and without waiting recorded 0/200 collisions when supplied with known future occupancy. In a 500-scenario dynamic-retreat campaign using a generic DH arm, the sampled reference identified 173 collision scenarios; 252 retreats were verified, 248 scenarios entered STOP_HOLD, 75 were conservative stops, and no false-safe decision was observed against the sampled reference (exact one-sided 95% upper bound 0.00597). In a separate compound-fault campaign, 500 scenarios contained 1,400 fault events; all 500 entered STOP_HOLD, no false-safe result was recorded, and no actuator commands were emitted. These results remain limited by oracle occupancy, generic geometry, and sampled verification.

### Conclusion
The work aims to provide a reproducible simulation protocol for fault handling and conservative recovery decisions. It cannot certify physical machinery or field safety. A complete study requires integrated planner/simulator behaviour, adversarial tests, quantitative outcomes, and comparison with applicable agricultural machinery safety principles.

**Keywords:** agricultural robotics; autonomous machinery; safety supervision; fail-closed control; fault injection; recovery planning; synthetic orchard; risk assessment.

## 1. Introduction

Agricultural robots operate in environments where hazards extend beyond static obstacles. People or animals may enter an operating zone; overhead power lines, slopes, unstable ground, wind, leaves, and falling loads may create hazards. Perception and localization may be incorrect, and communication or actuation faults may occur during operation. A planner must therefore operate under explicit safety constraints and respond conservatively to uncertainty.

ISO 12100 establishes general principles for machinery risk assessment and risk reduction. The ISO 18497:2024 series addresses design principles, obstacle-protection systems, autonomous operating zones, and verification/validation principles for partially automated, semi-autonomous, and autonomous agricultural machinery. These standards provide engineering context; this simulation study has not been certified against them.

Recent agricultural-robotics research includes obstacle-aware arm planning in orchards using RGB-D and Bi-RRT, and risk-aware orchard path planning using guidance-cost and safety-uncertainty maps. Such work means that basic grid A* or a generic fail-closed state machine is not a novel contribution by itself. The present work must focus on a reproducible fault-injection and recovery benchmark, explicit treatment of unverified retreat paths, and transparent false-safe accounting. The current 2D grid planner is a software baseline, not a dynamic orchard physics model, 3D swept-volume collision check, or independent safety validation.

Risk assessment of autonomous agricultural machinery also highlights the limits of relying only on historical failure data when autonomous systems have few operational events. Deterministic scenario generation and controlled fault injection may improve repeatable testing, provided the simulator's limits are explicit.

Wu, Tian, and Ma (2026) review harvesting-arm structures and motion planning. They report that geometric planning for single targets is relatively well studied, while constrained trajectories, online replanning, learning-based methods, and multi-arm coordination have more limited field evaluation. This reinforces two limits of the current study: generic grid planning or a basic fail-closed supervisor is not a novelty claim, and simulator results must be reported at their actual validation level. A potentially defensible contribution is a reproducible hazard/fault benchmark with independent retreat verification and explicit false-safe accounting—not a safety guarantee.

### 1.1 Research question
Can a fail-closed planning and recovery architecture reject unsafe or infeasible harvesting proposals and return to a verified safe state across repeatable simulated orchard hazards and fault scenarios?

### 1.2 Objectives
1. Define a hazard taxonomy and separate task objectives from safety constraints.
2. Develop a simulation-only state machine with conservative input validation.
3. Evaluate planning under static/dynamic obstacles, exclusion zones, and clearance constraints.
4. Inject faults in sensor, localization, communication, route, and actuator models.
5. Measure collisions, constraint violations, false-safe decisions, safe stops, and recovery outcomes.
6. Preserve raw state-transition and decision logs for independent reproduction.

### 1.3 Hypotheses
- H1: Conservative precondition and margin checks reduce simulated constraint violations compared with an unconstrained planner.
- H2: A guarded recovery state machine improves safe-stop and recovery outcomes under controlled faults.
- H3: Missing, invalid, stale, conflicting, or non-finite safety inputs routed to STOP reduce false-safe outputs compared with permissive defaults.

### 1.4 Related work and novelty boundary
Obstacle- and uncertainty-aware robotic harvesting has continued to develop. Fu et al. (2026) proposed Push-or-Avoid using semantic 3D Gaussian splatting, uncertainty propagation, and dynamic action shielding. Zhao et al. (2026) reviewed manipulator planning under environmental uncertainty, including multi-objective, contact-aware, and learning-based planning. ISO 18497-1/-2/-3/-4:2024 addresses machine design principles, obstacle-protection systems, autonomous operating zones, and verification/validation principles. Aby et al. (2024) further note that standards compliance alone does not guarantee autonomous agricultural-machine safety. This manuscript therefore does not claim novelty for generic obstacle avoidance, dynamic planning, STOP/HOLD logic, or safety certification. It limits the possible contribution to a reproducible fail-closed scenario/fault campaign, false-safe accounting, and a planar-kinematics reference implemented separately from the primary DH implementation. Current evidence is simulation-only, uses oracle future occupancy and sampled temporal references, and is not a continuous safety proof or conformity assessment.

## 2. Materials and Methods

### 2.1 Scope and safety boundary
This study is simulation-only. It has no hardware actuator command path and cannot establish physical risk reduction, functional-safety certification, or safe coconut harvesting. Standards are used as design references, not as certification criteria for this software.

### 2.2 Hazard taxonomy
The scenario generator should cover: people or animals entering an exclusion zone; power lines and overhead obstacles; a base on sloped, unstable, or low-traction ground; wind or environmental conditions outside operating limits; trunks, branches, leaves, terrain, and equipment; uncertain or stale target poses; invalid, stale, conflicting, or missing camera/depth/calibration data; localization discontinuities or frame mismatches; communication loss and command timeouts; blocked primary or retreat routes; modelled joint/actuator faults; unavailable or overloaded harvesting mechanisms; and emergency-stop activation.

Severity and likelihood are scenario parameters, not field risk estimates. Any risk score is only an internal simulator prioritization measure.

### 2.3 State machine and fail-closed policy
The nominal simulated sequence is:

`IDLE → ASSESS → PLAN → VERIFY → SUPERVISED_REVIEW → SIMULATED_EXECUTION → COMPLETE`

The fault sequence is:

`FAULT_DETECTED → STOP_HOLD → STABILIZE → SAFE_RETREAT_IF_VERIFIED → REPLAN → SUPERVISED_RESET`

Missing, invalid, stale, conflicting, non-finite, or out-of-range safety inputs must lead to `STOP_HOLD`. Retreat is permitted only when an independent safety check confirms that the retreat path is feasible and safe. If it cannot be confirmed, the system remains stopped. No transition emits a real actuator command.

### 2.4 Planner and safety supervisor
Experiments should compare a nominal planner with a safety-supervised planner, evaluating safety constraints separately from task-cost optimization. At minimum, the simulation should include exclusion zones, collision geometry, minimum clearance, base-stability envelope, operating-zone boundaries, and sensor validity. The planner must not override STOP to improve task completion.

### 2.5 Fault injection
Faults are injected at controlled states with deterministic seeds and injection indices. Cases include sensor dropout, stale timestamps, contradictory sensors, NaN/Inf values, frame mismatch, localization jumps, sudden obstacles, blocked retreat, communication loss, modelled actuator faults, and emergency stop. Boundary cases and repeated faults during recovery are required.

### 2.6 Recovery policy
The recovery sequence is: (1) detect and classify the fault; (2) enter STOP_HOLD and inhibit the simulated task; (3) stabilize the simulated state; (4) independently assess the retreat path; (5) retreat only if every condition passes; (6) replan from updated state and hazard information; and (7) require a supervised reset before resuming. A successful safe stop must be distinguished from successful recovery. Remaining in STOP_HOLD is a valid outcome when retreat safety cannot be established.

### 2.7 Metrics
Report collision rate, exclusion-zone violation rate, minimum clearance, constraint violations, false-safe rate, fault-detection rate, safe-stop rate, recovery-success rate, recovery time, task-completion rate, unnecessary-stop rate, path length, and computation time. False-safe outcomes are critical failures and must be reported separately rather than hidden in a composite score.

### 2.8 Reproducibility and statistics
Retain scenario seeds, hazard configuration, planner configuration, state transitions, decisions, constraint checks, fault-injection events, and raw metrics. Split scenarios by family to prevent leakage between similar scenes. Use family-level resampling for uncertainty intervals and conduct a clean-checkout reproduction from a pinned commit.

### 2.9 Time-expanded planning and trajectory verification
Time-expanded A* augments the search state with time and permits waiting actions. It uses a dynamic-occupancy schedule supplied in advance. This schedule is known future information in the simulator, so it is an oracle input, not a perception or prediction model. Results must be reported as a baseline with known-future occupancy and must not be described as obstacle-motion prediction.

The sampled joint-trajectory verifier inserts intermediate configurations along joint-space interpolation and approximates links as capsules and obstacles as spheres, with a declared uncertainty margin. A passing result means no collision was found at the sampled configurations only; it is not a continuous-collision proof or dynamic-feasibility validation. Sample counts, interpolation conventions, geometry approximations, and margins must be reported.

## 3. Results

The integrated rerun used source commit `0c7dd505fb6a7ac3f5e90d6782855ea86c175853`, master seed 20261231 (dynamic-retreat seed 902), and deterministic synthetic scenarios. Results are reported by campaign because scenario definitions and denominators differ.

### 3.1 Paired dynamic-grid planner comparison
Two hundred scenarios were evaluated across 50 hazard families, with four variants per family. Static A* recorded 74/200 dynamic collisions (0.370; Wilson 95% interval 0.306–0.439; family-cluster interval 0.335–0.405). Time-expanded A* recorded 0/200 collisions both with and without waiting (Wilson upper 95% bound 0.0188; family-cluster interval 0–0). All methods found paths in all 200 scenarios. The time-expanded planners were supplied with known future occupancy schedules, so this is an oracle-information comparison rather than a perception/prediction comparison. A paired exact McNemar test comparing static A* with time-expanded A* with waiting yielded p = 1.06 × 10⁻²² (74 discordant pairs in one direction and none in the other).

### 3.2 Grid hazard/fault campaign
A separate 2D-grid campaign included 120 scenarios, of which 42 contained dynamic hazards. Twenty-eight ended in STOP_HOLD; the other 14 used a replanned path checked in the simulator. Forty-eight faults were injected and all 48/48 were detected. No grid-path collision, exclusion-zone violation, or false-safe outcome was recorded. Minimum abstract clearance was 0.1036 m. This value depends on a 0.25 m grid cell and a one-cell footprint; it is not mechanical clearance.

### 3.3 Fault/recovery campaign
A separate event campaign contained 140 scenarios. Faults were injected and detected in 122/122 cases (detection rate 1.0); 126 safe stops and 18 recovery attempts were recorded. Fourteen of 18 recovery attempts succeeded (0.778). No collision, exclusion-zone violation, or false-safe outcome was recorded under the log definitions. The four unsuccessful recoveries must remain reported as unsuccessful outcomes, not be counted as successful recovery.

### 3.4 Dynamic retreat verifier
Five hundred scenarios were evaluated using a generic two-revolute-joint DH arm against a dense temporal reference using independent closed-form planar forward kinematics and 50 subdivisions per interval (500 reference samples per scenario). The reference identified collisions in 173 scenarios (rate 0.346; Wilson 95% interval 0.306–0.389). The verifier accepted 252 retreats (verified fraction 0.504; Wilson 95% interval 0.460–0.548) and entered STOP_HOLD in 248 scenarios. No false-safe result was observed against the sampled reference (exact one-sided 95% upper bound 0.00597). There were 75 conservative stops and 22,178 checked hazard pairs. The temporal reference is sampled, not a formal continuous-time proof.

### 3.5 Compound-fault supervisor
Five hundred state-vector scenarios contained 1,400 fault events. All 500/500 entered fail-closed STOP_HOLD. No false-safe outcome was recorded (exact one-sided 95% upper bound 0.00597), and no actuator commands were emitted. This tests supervisor logic only; it does not prove physical fault detection or machine response.

**Table 1. Summary of simulation campaigns for safety and recovery**

| Campaign | Scenarios | Main result | Boundary |
|---|---:|---|---|
| Static vs time-expanded A* | 200 / 50 families | Static: 74/200 collisions (0.370; family CI 0.335–0.405); time-expanded: 0/200 | Oracle future occupancy; discrete grid |
| Grid hazard/fault | 120 | Faults detected 48/48; collisions 0; false-safe 0; hazards in 42 scenarios | 2D grid; abstract clearance 0.1036 m |
| Fault/recovery event log | 140 | Faults detected 122/122; recovery 14/18; unsafe outcomes 0 | Synthetic event definitions |
| Dynamic retreat verifier | 500 | 252 verified; 248 STOP_HOLD; false-safe 0; 75 conservative stops | Generic DH arm; sampled temporal reference |
| Compound-fault supervisor | 500 | 1,400 fault events; STOP_HOLD 500/500; false-safe 0 | Synthetic state vector; no actuator output |

![Figure 4. Dynamic-grid planner collision rates](../three-volume/figures/v3_planner_collision_rate.svg)

![Figure 5. Dynamic-retreat verifier outcomes](../three-volume/figures/v3_dynamic_retreat_outcomes.svg)

![Figure 6. Compound-fault supervisor outcomes](../three-volume/figures/v3_compound_fault_outcomes.svg)

*Figures 4–6. Results depend on synthetic scenarios, oracle occupancy, and generic arm geometry.*

### 3.6 Statistical and safety-metric boundary
With zero false-safe events in 500 scenarios, the exact one-sided 95% binomial upper bound is 0.00597. This is a finite-sample bound for the specified simulator scenarios only. The evaluator separates false-safe decisions from unsafe outcomes (collision or exclusion-zone violation) and does not treat a verified replanned path after a dynamic hazard as an error merely because the system did not stop. Neither zero observed events nor their confidence bounds establish continuous-time collision freedom, physical risk reduction, product safety, or certification.

## 4. Discussion

In the seed-20261231 planner campaign, static A* collided in 74/200 scenarios, while both time-expanded variants recorded 0/200 under oracle future occupancy. In the 500-scenario retreat campaign, 252 retreats were verified, 248 cases entered STOP_HOLD, the sampled reference identified 173 collision scenarios, and 75 cases were conservative stops; no false-safe result was observed against the sampled reference. However, oracle occupancy and sampled verification remain material limitations. Zero observed events are not a continuous-time guarantee or physical safety evidence.

The campaigns must remain separate because their scenario definitions and denominators differ. The 120-scenario grid hazard/fault campaign, 140-scenario fault/recovery campaign, 500-scenario retreat campaign, and 500-scenario compound-fault campaign are not one pooled sample. Unsuccessful recovery outcomes must be retained. Time-expanded A* must not be presented as deployable prediction because it receives future occupancy in advance.

A generic DH-arm sampled verifier can help test the supervisor's conservative logic, but it does not model actual coconut-harvesting robot dynamics, braking distance, base stability, load shifts, perception error, actuator latency, or human/animal interactions. A physical safety case would require hazard analysis, validated sensors, mechanical stopping performance, continuous/conservative collision analysis, fault-tolerant hardware, and independent verification.

## 5. Limitations

The work is simulation-only and does not include hardware actuator commands. The planner comparison uses a discrete grid and oracle future occupancy. The retreat verifier uses generic arm geometry, spherical hazards, and sampled rather than continuous-time collision checks. The supervisor campaign uses synthetic state-vector faults. No real robot, physical braking, stability, payload, human/animal interaction, orchard trial, or certification assessment has been performed. Results must not be described as proof of real-world safety or standards compliance.

## 6. Conclusion

The retained evidence supports a reproducible simulation protocol for fail-closed fault handling and conservative retreat decisions, not a safe real-world harvesting system. Static A* collided in 74/200 dynamic-grid scenarios, while time-expanded A* recorded 0/200 under oracle future occupancy. The dynamic-retreat verifier accepted 252 of 500 scenarios and held 248; the compound-fault supervisor entered STOP_HOLD in 500/500 scenarios with no actuator commands. All zero-false-safe results are bounded to the sampled synthetic campaigns. Physical safety, continuous collision freedom, and certification remain unestablished.

## Declarations

- **Funding:** Confirm from actual records.
- **Conflict of interest:** Pending author confirmation.
- **Ethics:** This is a computational study; final wording must reflect actual procedures and applicable requirements.
- **Data and code availability:** Pin the source commit, artifact, and hashes before release.
- **Author contributions:** Include only actual and evidenced contributions.
- **AI-use disclosure:** Follow the applicable policy and describe actual use.

## Literature-review update (29 December 2026)

Recent work studies time-varying geometry and clearance-aware sampling for agricultural robots (Ge et al., 2026), fault diagnosis and self-recovery for fruit-harvesting robots (Sun et al., 2026), and target localization with obstacle avoidance for harvesting arms (Xu, 2026). Orchard-arm planning and risk-aware planning have also been reported (Liu et al., 2024; Ma et al., 2024; Wu et al., 2026). Therefore, dynamic-hazard screening, motion-bound inflation, fault injection, STOP_HOLD, and generic state machines are not novel algorithms by themselves. A potentially defensible contribution is a deterministic, repeatable coconut-orchard hazard/fault benchmark connecting hazard timing, planner decisions, independent retreat checking, and false-safe accounting. The added DH-arm verifier is a generic simulation component, not a continuous collision proof, real-robot safety controller, or standards certification.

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
10. Sun, M., Zhao, C., Yang, L., Liu, H., Hu, S., & Xiong, Y. (2026). Vision-based early fault diagnosis and self-recovery for strawberry harvesting robots. *Artificial Intelligence in Agriculture, 16*(3), 1552–1566. https://doi.org/10.1016/j.aiia.2026.05.009
11. Ge, Z., Lu, W., Gao, H., & Chen, P. (2026). Morphology-aware model predictive path integral control for agricultural robot navigation. *Frontiers in Robotics and AI, 13*. https://doi.org/10.3389/frobt.2026.2033499
12. Xu, Y. (2026). Harvesting target positioning and robotic arm obstacle avoidance algorithm based on improved YOLOv8 and BIT*. *Frontiers in Mechanical Engineering, 12*, 1741396. https://doi.org/10.3389/fmech.2026.1741396
13. Fu, H., Li, T., Feng, Q., & Chen, L. (2026). Push-or-Avoid: Deep reinforcement learning of obstacle-aware harvesting for orchard robots. *Agriculture, 16*(6), 670. https://doi.org/10.3390/agriculture16060670
14. Zhao, J., Yu, Y., Wu, G., Chen, L., & Zhu, Q. (2026). Path planning for agricultural harvesting manipulators under environmental uncertainty: Optimization objectives, engineering trade-offs, and learning-based adaptation. *Smart Agricultural Technology, 14*, 102418. https://doi.org/10.1016/j.atech.2026.102418

**Reference note:** Verify standard editions/status and every article's DOI, author list, title, year, volume, issue, and article number against the publisher or DOI registry before submission. This English translation preserves the Thai source list and does not certify its metadata.

## Promotion-track record — 2 January 2027

This English document is a translation working draft based on the separate Thai promotion manuscript. Translation does not create new experimental evidence.

**Actions required before submission:** inspect raw logs and hashes; conduct an independent clean-checkout reproduction; verify each reference; complete claim-to-evidence mapping; confirm actual author roles, rights, and permissions; and obtain the current DOA position-specific requirements. Physical validation is required for any real-world safety claim.

**Status: ENGLISH TRANSLATION DRAFT 0.1 / HOLD FOR FINAL PROMOTION USE.**


## 7. Experimental design, preregistration, and protocol status
The experiment followed the existing protocol matrix and Amendment 1.1, which specified separate false-safe and unsafe-outcome metrics, deterministic family splits, and fresh seeds before the integrated CI campaign. Separate campaigns comprised dynamic grid (200 scenarios), grid hazard/fault (120), fault/recovery (140), dynamic retreat (500), and compound fault (500). Denominators must not be pooled across campaigns.

## 8. Error and robustness analysis
Static A* collided in 74/200 dynamic scenarios; time-expanded A* recorded 0/200 but received known future occupancy in advance. The fault/recovery campaign had four unsuccessful recovery attempts out of 18. Dynamic retreat produced 248 STOP_HOLD outcomes and 75 conservative stops. A zero observed false-safe count in synthetic scenarios is not a zero-risk guarantee or a continuous-time safety proof.

## 9. Scientific contributions and practical implications
Current evidence supports a simulation protocol for fail-closed state handling and conservative recovery accounting. It is not a safety case for a real robot and does not validate braking, dynamics, actuator latency, stability, payload, human/animal interaction, or certification.

## 10. Data availability statement
Per-scenario logs and summaries are retained in artifact 18270791114; hashes and aggregation checks are documented in `RAW_ARTIFACT_REANALYSIS_20270102.md`. Release of raw scenario logs is subject to rights and licence review.

## 11. Code availability statement
Planner, supervisor, fault-injection and retreat-verification tools are retained under `research/three-volume/tools/`. Public release and contributor permissions must be confirmed before external distribution.

## 12. Funding, conflict of interest, authorship, and AI-use disclosure
- **Funding:** [Confirm from actual records.]
- **Conflict of interest:** [All authors to confirm.]
- **Author contributions:** [Enter only actual roles and agreed proportions, with evidence and signatures.]
- **AI-use disclosure:** Generative AI was used to assist drafting/editing and support analysis/review within the workflow. Human authors must verify results, standards, references and conclusions and remain responsible for the final manuscript under applicable policy.

## 13. Appendices and supplementary materials
A. Hazard taxonomy and state-machine specification; B. planner/supervisor configurations; C. per-scenario logs including unsuccessful recovery outcomes; D. retreat-verifier settings and sampled-reference limitations; E. compound-fault event logs; F. ISO standards mapping and claim-to-evidence matrix.


## Supplementary observable dynamic-hazard prediction benchmark
A separate 20×20 grid benchmark was added. The predictor received only two obstacle observations at t−1=(10,0) and t=0=(10,1), extrapolated constant velocity, and inflated predicted occupancy with a Chebyshev radius selected on validation. The benchmark comprised 50 scenario families × 4 motion patterns = 200 scenarios; 10 validation families/40 scenarios and 40 held-out test families/160 scenarios. The shortest radius with zero validation collisions was 2 cells.

Held-out test: static A* collided in 88/160 scenarios (0.550; Wilson 95% interval 0.473–0.625; mean path 17 steps); predicted time-expanded A* collided in 0/160 (Wilson 95% 0–0.023; exact one-sided 95% upper bound 0.01855; mean path 22 steps); oracle time-expanded A* collided in 0/160 (mean path 17.55 steps). Prediction RMSE was 6.59 grid cells, maximum error 19 cells. This shows a conservative prediction/path-length trade-off in a small controlled grid only. The oracle baseline receives true future occupancy and is not deployable. Validation and test are family-disjoint but share the same four motion-pattern types and turn-time range. This is not orchard, robot, or physical safety validation. See `DYNAMIC_HAZARD_PREDICTION_BENCHMARK_20270102.md`.


## Supplementary visual figure

![Supplementary Figure S3. Conceptual comparison of static and dynamic route planning, predicted hazard envelopes, and a supervisory stop/recovery sequence. This diagram is not a validated safety-control design.](../three-volume/figures/promotion_paper3_safety_planning_visuals.svg)

*Supplementary Figure S3. Conceptual comparison of static and dynamic route planning, predicted hazard envelopes, and a supervisory stop/recovery sequence. This diagram is not a validated safety-control design.*

Interpret this figure strictly as synthetic/simulated/conceptual illustration, not field photography or empirical experimental evidence.
