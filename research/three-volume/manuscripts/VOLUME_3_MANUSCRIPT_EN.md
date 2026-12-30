# Scenario-Based Fail-Closed Dynamic-Hazard Verification and Recovery Planning for Robotic Coconut Harvesting in Synthetic Orchard Environments

**Manuscript ID:** PUI89-PSP-C03  
**Article type:** Original Research Article  
**Author details:** [AUTHOR NAMES, AFFILIATIONS, ORCIDs AND CORRESPONDING AUTHOR — AUTHOR CONFIRMATION REQUIRED]  
**Submission status:** Journal-neutral working manuscript; not yet approved for submission

**Permanent Research ID:** `PUI89-PSP-C03`  
**Research series:** PUI89 Synthetic-Only Coconut Research (PSP)  

**Title:** Scenario-Based Fail-Closed Dynamic-Hazard Verification and Recovery Planning for Robotic Coconut Harvesting in Synthetic Orchard Environments  
**Document status:** Manuscript Draft C — evidence-locked working manuscript based on current synthetic planner, retreat and compound-fault campaigns. Oracle occupancy, generic geometry and sampled verification remain limitations. **Not approved for submission.**

## Abstract

### Background
Agricultural robot planning must account for dynamic obstacles and faults that can invalidate sensor data, target poses or retreat routes. A planner's path feasibility under known obstacle schedules is not equivalent to safe operation under uncertain perception or physical machine dynamics.

### Objective
To evaluate, in synthetic software campaigns, (i) static versus time-expanded grid planning under dynamic occupancy, (ii) a fail-closed retreat verifier against an independently implemented sampled reference, and (iii) a timestamp-aware supervisor under compound input faults.

### Methods
Three deterministic campaigns were evaluated. The planner comparison used 200 scenarios grouped into 50 families on a 7 × 11 grid; static A* was compared with time-expanded A* with and without waiting. The time-expanded planners received the exact future occupancy schedule. The retreat campaign evaluated 500 trajectories for a generic two-revolute-joint Denavit–Hartenberg arm (link lengths 0.60 and 0.40 m) against moving spherical hazards. The verifier used midpoint sampling with motion-inflated hazard radii and was compared with an independently implemented planar forward-kinematics reference sampled at 50 subdivisions per interval. A separate 500-scenario compound-fault campaign injected 1,426 faults into timestamped safety-state vectors. No actuator commands were available or emitted.

### Results
Static A* produced 77/200 dynamic-occupancy collisions (0.385; family-cluster 95% interval 0.35–0.42), whereas both time-expanded variants produced 0/200 under the supplied oracle schedule. In the retreat campaign, the reference identified 166/500 collision scenarios; 248 retreats were accepted, 252 entered STOP_HOLD and zero accepted retreats collided against the sampled reference. The verifier also generated 86 conservative stops. In the compound-fault campaign, all 500 scenarios entered STOP_HOLD after 1,426 injected fault events, with zero false-safe decisions and no actuator commands.

### Conclusions
The campaigns demonstrate bounded software behaviour under declared synthetic scenarios: dynamic occupancy can invalidate static-grid paths, and the supervisor rejects the tested invalid/faulted state vectors. However, oracle future occupancy, generic arm geometry and finite temporal sampling limit the claims. The results do not establish continuous collision freedom, physical risk reduction, functional-safety compliance or field reliability.

**Keywords:** agricultural robotics; dynamic obstacle planning; fail-closed supervision; fault injection; recovery planning; synthetic orchard; collision screening; reproducibility

## 1. Introduction

Agricultural robots work in environments where hazards are not limited to static obstacles. People and animals may enter operating zones; overhead power lines, slopes, unstable ground, wind, foliage, and falling crop loads may alter the risk profile. Perception and localization can fail, and communication or actuation faults may occur during a task. A planner must therefore be supervised by explicit safety constraints and a defined response to uncertainty.

ISO 12100 describes general machinery risk-assessment and risk-reduction principles. The ISO 18497:2024 series addresses design principles, obstacle-protection systems, autonomous operating zones, and verification/validation principles for partially automated, semi-autonomous, and autonomous agricultural machinery. These standards provide engineering context; this simulation study does not demonstrate compliance with them.

Recent agricultural robotics research has also advanced collision-free orchard-manipulator planning using RGB-D sensing and Bi-RRT, and risk-aware orchard path planning using separate guidance-cost and safety-uncertainty maps. These studies demonstrate that a basic A* grid planner or a fail-closed state machine alone is not a novel contribution. This study must therefore focus on a reproducible fault-injection and recovery benchmark, explicit treatment of unverified retreat paths, false-safe accounting, and scenario-family separation. The present 2D grid planner is only a software baseline and does not implement a dynamic orchard physics model, 3D swept-volume collision checking, or independent safety validation.

Research on autonomous agricultural-machine risk assessment has also highlighted limitations in relying only on historical failure data for autonomous systems. Therefore, deterministic scenario generation and controlled fault injection can provide useful repeatable tests, provided that their limits are made explicit.

A 2026 review by Wu, Tian, and Ma surveys harvesting-manipulator structures and motion-planning methods, concluding that single-target geometric planning is relatively well validated while motion-constrained trajectories, online replanning, learning-based planning, and multi-arm coordination still have limited field validation. This reinforces two constraints for the present study: a basic grid planner or a generic fail-closed supervisor is not a novelty claim, and simulator results must be reported at their actual validation level. The potential contribution is a reproducible scenario/fault benchmark with independently verified retreat and explicit false-safe accounting, not a safety guarantee.

### 1.1 Research questions

1. How often does a static grid path intersect a time-indexed synthetic hazard compared with a time-expanded planner supplied with the exact future occupancy schedule?
2. How does a sampled dynamic-retreat verifier compare with an independently implemented, higher-resolution sampled planar-kinematics reference on a generic two-link arm?
3. Does a timestamp-aware software supervisor fail closed on the declared compound-fault state vectors, without emitting actuator commands?
### 1.2 Objectives

1. Construct a deterministic paired dynamic-grid scenario set and compare static with time-expanded planning under the stated information assumptions.
2. Evaluate a generic two-link retreat verifier against an independently coded sampled reference.
3. Inject compound faults into a timestamped software safety-state vector and record supervisor decisions.
4. Report false-safe events, conservative stops, confidence bounds and the limits of each synthetic campaign.
5. Maintain a strict boundary between software verification evidence and physical machinery safety claims.
### 1.3 Pre-specified expectations and interpretation

- E1: Static planning may intersect a moving hazard when future occupancy is not represented in its planning state.
- E2: A conservative sampled retreat verifier may reject some trajectories that the sampled reference finds collision-free; this is reported as conservative stopping, not automatically as a defect.
- E3: Missing, stale, invalid or false required state inputs should result in STOP_HOLD, while a fully passing state should remain REVIEW_REQUIRED rather than authorize motion.

These expectations describe software-level behaviours in the declared campaigns. They are not hypotheses about real-world accident rates or physical safety.
### 1.4 Related work and novelty positioning

Obstacle-aware agricultural harvesting and uncertainty-aware planning are active research areas. Fu et al. (2026) proposed Push-or-Avoid, combining semantic 3D Gaussian-splatting scene representations, uncertainty propagation and dynamic action shielding for orchard harvesting. Zhao et al. (2026) reviewed manipulator path planning under environmental uncertainty, including multi-objective, contact-aware and learning-based methods. ISO 18497-1/-2/-3/-4:2024 separately addresses machine design principles, obstacle-protection systems, autonomous operating zones, and verification/validation principles. Aby et al. (2024) also cautioned that standards compliance alone does not guarantee safe operation of autonomous agricultural machinery. Therefore, this paper does not claim novelty for generic obstacle avoidance, dynamic planning, STOP/HOLD logic, or safety certification. Its narrow contribution hypothesis is a reproducible fail-closed scenario/fault campaign with explicit false-safe accounting and a separately implemented planar-kinematics reference. The current evidence remains synthetic, uses oracle future occupancy in planner comparisons, and relies on a sampled temporal reference; it is not a continuous safety proof or conformity assessment.

## 2. Materials and Methods

### 2.1 Study design and safety boundary

This was a simulation-only software evaluation comprising three separate campaigns: dynamic-grid planner comparison, generic-arm dynamic retreat screening and timestamp-aware compound-fault supervision. The campaigns used deterministic pseudorandom scenario generation and retained per-scenario outcomes. No physical robot, actuator, emergency-stop circuit, orchard, human participant or field sensor was connected. The outcomes are conditional on the declared synthetic scenarios and cannot be interpreted as accident probabilities, physical risk reduction or standards compliance.

### 2.2 Dynamic-grid planner comparison

The paired planner campaign contained 200 scenarios grouped into 50 hazard families, with four variants per family. Each scenario used a 7 × 11 occupancy grid, a fixed vertical wall at x = 5 with a single passage at y = 3, start cell [0, 3] and goal cell [10, 3]. A synthetic moving hazard crossed the direct route according to a finite time-indexed occupancy schedule over a horizon of 16 steps. The family seed determined the hazard's initial row and direction; the within-family variant changed the schedule phase.

Static A* received the static occupancy grid and planned without future dynamic occupancy. Time-expanded A* received the same grid plus the exact future occupancy schedule and was evaluated with waiting enabled and disabled. Collision scoring aligned each path step with the corresponding time-indexed occupancy set. The exact future schedule is privileged oracle information: the experiment compares planning with known future occupancy against a static planner, not perception or prediction methods. The grid has no robot kinematics, continuous geometry, dynamics or 3D orchard representation.

### 2.3 Generic-arm retreat scenarios

The retreat campaign generated 500 scenarios using a generic planar two-revolute-joint DH fixture. Link lengths were 0.60 m and 0.40 m, link radii were 0.025 m and 0.020 m, and each joint was bounded to [−2.5, 2.5] rad. Initial and final joint values were sampled independently from [−1.5, 1.5] rad. Each trajectory contained 11 linearly interpolated joint configurations over a horizon of ten time intervals.

Each scenario contained one to three moving spherical hazards. Initial hazard centres were sampled within bounded coordinates around the arm workspace, velocities were sampled independently within the declared ranges, and hazard radii were sampled from 0.06 to 0.22 m. Hazard positions were linearly interpolated over the same ten-interval horizon. The robot model and hazards are generic synthetic fixtures, not the coconut-harvester product.

### 2.4 Retreat verifier and independent reference

The verifier checked each joint-space interval using midpoint samples. The maximum joint step was 0.04 rad and the declared uncertainty margin was 0.01 m. For each substep, a robot-motion bound and hazard-motion bound were used to inflate spherical obstacles before capsule/sphere collision screening. A retreat was accepted only when all sampled checks passed; otherwise the outcome was STOP_HOLD.

The reference implementation independently calculated planar link origins using closed-form two-link forward kinematics and sampled each time interval at 50 subdivisions. It checked link-segment distances to the moving spherical hazards. The reference therefore comprised 500 temporal samples per scenario. It is an independently coded, higher-resolution sampled comparator, not a continuous-time swept-volume proof. The false-safe count was the number of verifier-accepted trajectories that collided under this sampled reference.

### 2.5 Timestamp-aware compound-fault supervisor

The supervisor required nine boolean preconditions: timestamp validity, localization validity, calibration validity, communications validity, base stability, path clearance, exclusion-zone clearance, acceptable target uncertainty and collection-system readiness. It additionally required a finite state timestamp and a positive maximum state age. A state older than the allowed age, a future timestamp, missing or non-boolean inputs, failed preconditions or invalid numeric values caused STOP_HOLD. A state satisfying all checks returned REVIEW_REQUIRED, not motion authorization.

The compound-fault campaign generated 500 state-vector scenarios. Each scenario received between one and four randomly selected false precondition fields. Every third scenario also received a stale timestamp (10 s old against a 2 s maximum age). The evaluation clock was fixed at 1,000 s. The campaign recorded injected fields, decision and reason. The supervisor did not emit actuator commands; a passing state remained REVIEW_REQUIRED and still required independent verification and supervised authorization.

### 2.6 Outcomes and statistical analysis

Planner outcomes included path-found status and dynamic collision count. Retreat outcomes included reference collision, accepted retreat, STOP_HOLD, false-safe count and conservative stops (STOP_HOLD where the sampled reference found no collision). Compound-fault outcomes included injected fault events, fail-closed decision and actuator-command count.

Wilson 95% intervals were used for binomial proportions where reported. Planner collision intervals additionally used 2,000 scene-family cluster bootstrap replicates. For zero false-safe events in 500 retreat or fault scenarios, the exact one-sided 95% upper confidence bound was reported as approximately 0.0060. These finite-sample bounds apply only to the tested synthetic scenarios and reference procedure. The post-hoc paired McNemar comparison of static versus time-expanded planner outcomes is explicitly labelled post-hoc and conditional on the oracle future-occupancy schedule.

### 2.7 Reproducibility and implementation

The campaigns were implemented in dependency-light Python modules for grid planning, time-expanded planning, DH kinematics, dynamic retreat verification and timestamp-aware supervision. The retreat campaign used a fixed seed of 901; the compound-fault campaign used its declared deterministic seed and fixed evaluation time. Source modules, regression tests and historical CI run identifiers are retained in the repository. Exact runner inventory, per-run package manifest, independent clean-checkout reproduction and final source-to-figure checksums remain pending.

### 2.8 Safety interpretation

A STOP_HOLD outcome is a conservative stop, not a successful recovery. A retreat accepted by the sampled verifier is only RETREAT_VERIFIED_SAMPLED under the generic fixture; it is not proof of physical safety. A state returning REVIEW_REQUIRED is not an authorization to move. No result in this study demonstrates a physical emergency-stop chain, stopping distance, structural stability, human detection, actuator safety or conformity with ISO standards.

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

The planner campaign illustrates the limitation of planning against static occupancy when hazards move through a route. Static A* produced dynamic-occupancy collisions in 77 of 200 scenarios, whereas time-expanded A* produced none under the supplied future schedule. The result is conditional on a strong information advantage: the time-expanded planners were given the exact future occupancy schedule. It therefore demonstrates the value of time-indexed planning when future occupancy is known, not the ability to perceive or predict moving hazards. The identical outcomes of the wait and no-wait variants also show that the selected scenarios did not establish an advantage for the wait action.

The retreat campaign provides a separate software check of a generic two-link arm against moving spherical hazards. The verifier accepted 248 of 500 trajectories and conservatively stopped in 252. The sampled reference identified 166 collision scenarios; no accepted trajectory collided against that reference, while 86 STOP_HOLD outcomes were conservative relative to the reference. This trade-off matters: a system that stops frequently may avoid false-safe decisions in the tested scenarios but may also reject trajectories that the reference considers clear. The 50-subdivision reference is a higher-resolution sampled comparator, not a continuous-time proof, and both methods share simplified planar geometry and prescribed hazard trajectories.

The compound-fault campaign showed that the timestamp-aware supervisor returned STOP_HOLD for all 500 faulted state vectors across 1,426 injected fault events. This demonstrates the behaviour of the software gate for the declared input contract. It does not demonstrate that a physical sensor or communication subsystem will detect the same faults, that an actuator will stop, or that the machine will remain stable. A valid input state would return REVIEW_REQUIRED rather than motion authorization, preserving the separation between input validation and independent operational approval.

The three campaigns should not be combined into a single safety score. The planner campaign measures dynamic-grid path collision under privileged occupancy information; the retreat campaign measures sampled geometric screening for a generic arm; and the fault campaign measures fail-closed response to synthetic state-vector faults. Their scenario spaces, units of analysis and failure definitions differ. A single aggregate score would obscure these distinctions.

The novelty claim must remain narrow. Dynamic path planning, collision-free orchard manipulation, risk-aware planning, fault injection and fail-closed control are established areas. The defensible contribution is a reproducible set of bounded synthetic tests that reports oracle-information assumptions, false-safe outcomes, conservative stops and explicit review/stop states. This is a software verification protocol, not a new certified safety architecture.

For future work, the planner must be compared under matched information conditions and under uncertain/predicted occupancy; the retreat verifier must be evaluated with product-specific 3D CAD geometry and conservative continuous or swept-volume bounds; and the supervisor must be integrated with validated sensing, communication, actuation and stopping models. Independent safety engineering review and appropriately governed physical validation would be required before any machine-level safety claim.

## 5. Limitations

The planner comparison uses a small 2D grid and supplies exact future occupancy to the time-expanded methods. It does not model perception, prediction uncertainty, continuous motion, robot footprint beyond grid occupancy, 3D orchard geometry or physical dynamics. The retreat verifier and reference use a generic two-link planar arm and spherical hazards; the reference is sampled at finite temporal resolution and cannot prove continuous collision freedom. The hazard trajectories are prescribed and do not arise from human/animal behaviour or a validated environmental model. The compound-fault campaign manipulates software state vectors rather than inducing physical sensor, communication or actuator faults. The supervisor has no actuator output path. The three campaigns use different scenario populations and should not be pooled into one performance estimate. No physical robot, field trial, human-factors evaluation, independent safety assessment or conformity assessment was conducted.

## 6. Conclusion

Three synthetic software campaigns evaluated dynamic-grid planning, generic-arm retreat screening and timestamp-aware fail-closed supervision. Static A* collided with dynamic occupancy in 77/200 scenarios, while time-expanded A* recorded 0/200 collisions when given the exact future occupancy schedule. In 500 generic-arm retreat scenarios, 248 trajectories were accepted, 252 entered STOP_HOLD and zero accepted trajectories collided against a 50-subdivision sampled reference; this is not a continuous-time proof. In 500 compound-fault scenarios, all 1,426 injected events led to fail-closed STOP_HOLD decisions, with no actuator commands. The results support reproducible software testing under the declared synthetic assumptions only. They do not establish physical risk reduction, field reliability, continuous collision freedom, machine safety certification or standards compliance.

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
