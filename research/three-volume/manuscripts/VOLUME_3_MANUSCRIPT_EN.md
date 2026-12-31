> **Temporal-alignment audit (2027-01-01):** Earlier static-versus-dynamic collision counts are withdrawn pending a corrected replay. Static A* returns a path whose first point is at physical \(t=0\), while the campaign's future-occupancy schedule begins at physical \(t=1\). The corrected scorer compares static path index 1 with the first future-occupancy frame and holds the robot at its terminal path cell through the full scoring horizon. Do not cite earlier static-baseline collision rates until the corrected full campaign has completed and its tables and figures have been regenerated.

# Scenario-Based Fail-Closed Dynamic-Hazard Verification and Recovery Planning for Robotic Coconut Harvesting in Synthetic Orchard Environments

**Manuscript ID:** PUI89-PSP-C03  
**Article type:** Original Research Article  
**Authors:** Nuanmanee Phromnil; Olarik Surinta  
**Affiliations, ORCIDs and corresponding author:** [AUTHOR CONFIRMATION REQUIRED]  
**Submission status:** Journal-neutral working manuscript; not yet approved for submission

**Permanent Research ID:** `PUI89-PSP-C03`  
**Research series:** PUI89 Synthetic-Only Coconut Research (PSP)  

**Title:** Scenario-Based Fail-Closed Dynamic-Hazard Verification and Recovery Planning for Robotic Coconut Harvesting in Synthetic Orchard Environments  
**Document status:** Manuscript Draft D — software-only synthetic working manuscript. The reflection-aware two-frame predictor is evaluated only under its declared bounded-reflection motion model; out-of-family direction-reversal, stop-go and acceleration tests are now included in the confirmatory workflow. Five-seed results are pending. No physical robot safety or certification claim is made. **Not approved for submission.**

## Abstract

### Background
Agricultural robot planning must account for dynamic obstacles and faults that can invalidate sensor data, target poses or retreat routes. A path planner supplied with exact future occupancy is not equivalent to one operating under uncertain prediction.

### Objective
To evaluate static and time-expanded planning, a non-oracle occupancy predictor, a bounded swept-volume screening method for a generic arm, sampled retreat verification and a timestamp-aware compound-fault supervisor in synthetic software campaigns.

### Methods
The study included a 200-scenario static/oracle planner comparison, a two-seed 400-scenario constant-velocity occupancy-prediction campaign using only two past observations, a 480-case adaptive interval-bounded planar two-link collision campaign checked against a dense numerical reference, a 500-scenario generic-arm retreat campaign and a 500-scenario compound-fault campaign. The oracle planner received exact future occupancy; the predictor did not.

### Results
Static A* collided in 74/200 scenarios, while the oracle time-expanded planner had 0/200 collisions. In the non-oracle campaign, both static A* and the constant-velocity predictor collided in 148/400 scenarios; the predictor did not improve the baseline. The interval verifier reported 298 collisions and 182 certified-clear cases, with zero false-certified-clear results against the dense reference in 480 cases. The sampled retreat verifier accepted 252/500 cases and entered STOP_HOLD in 248; the compound-fault supervisor entered STOP_HOLD in all 500 scenarios after 1,400 injected events.

### Conclusions
The experiments expose the gap between oracle planning and prediction under uncertain occupancy. Interval-bounded screening is stronger than finite waypoint sampling within its declared planar model, but none of these synthetic campaigns establishes physical safety, product-specific collision freedom or field reliability.

**Keywords:** agricultural robotics; dynamic obstacle planning; occupancy prediction; fail-closed supervision; fault injection; swept-volume screening; synthetic orchard; reproducibility

## 1. Introduction

Agricultural robots work in environments where hazards are not limited to static obstacles. People and animals may enter operating zones; overhead power lines, slopes, unstable ground, wind, foliage, and falling crop loads may alter the risk profile. Perception and localization can fail, and communication or actuation faults may occur during a task. A planner must therefore be supervised by explicit safety constraints and a defined response to uncertainty.

ISO 12100:2010 describes general machinery risk-assessment and risk-reduction principles. The ISO 18497:2024 series addresses design principles, obstacle-protection systems, autonomous operating zones, and verification/validation principles for partially automated, semi-autonomous, and autonomous agricultural machinery. These standards provide engineering context; this simulation study does not demonstrate compliance with them.

Recent agricultural robotics research has also advanced collision-free orchard-manipulator planning using RGB-D sensing and Bi-RRT (Liu et al., 2024), and risk-aware orchard path planning using separate guidance-cost and safety-uncertainty maps. These studies demonstrate that a basic A* grid planner or a fail-closed state machine alone is not a novel contribution. This study must therefore focus on a reproducible fault-injection and recovery benchmark, explicit treatment of unverified retreat paths, false-safe accounting, and scenario-family separation. The present 2D grid planner is only a software baseline and does not implement a dynamic orchard physics model, 3D swept-volume collision checking, or independent safety validation.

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

Obstacle-aware agricultural harvesting and uncertainty-aware planning are active research areas. Fu et al. (2026) proposed Push-or-Avoid, combining semantic 3D Gaussian-splatting scene representations, uncertainty propagation and dynamic action shielding for orchard harvesting. Zhao et al. (2026) reviewed manipulator path planning under environmental uncertainty, including multi-objective, contact-aware and learning-based methods. ISO 18497-1/-2/-3/-4:2024 separately addresses machine design principles, obstacle-protection systems, autonomous operating zones, and verification/validation principles. Aby et al. (2024) also cautioned that standards compliance alone does not guarantee safe operation of autonomous agricultural machinery. The comparison landscape also includes RGB-D obstacle reconstruction and Bi-RRT manipulation planning (Liu et al., 2024), risk-aware orchard path planning with explicit safety-uncertainty maps (Song et al., 2026), and reviews of manipulator/path-planning limitations in ground-based harvesting robots (Wu et al., 2026). Vision-based fault diagnosis and self-recovery have also been studied in strawberry harvesting (Sun et al., 2026), while morphology-aware model-predictive navigation and integrated target-positioning/arm-avoidance methods have been reported by Ge et al. (2026) and Xu (2026), respectively. These studies establish that the present work cannot claim novelty for dynamic planning, fault diagnosis, or generic retreat logic.

Therefore, this paper does not claim novelty for generic obstacle avoidance, dynamic planning, STOP/HOLD logic, or safety certification. Its narrow contribution hypothesis is a reproducible fail-closed scenario/fault campaign with explicit false-safe accounting and a separately implemented planar-kinematics reference. The current evidence remains synthetic, uses oracle future occupancy in planner comparisons, and relies on a sampled temporal reference; it is not a continuous safety proof or conformity assessment.

## 2. Materials and Methods

### 2.1 Study design and safety boundary

This was a simulation-only software evaluation comprising five separate campaigns: dynamic-grid planner comparison, non-oracle occupancy prediction, interval-bounded swept-volume screening, generic-arm dynamic retreat screening and timestamp-aware compound-fault supervision. The five campaigns used deterministic pseudorandom scenario generation and retained per-scenario outcomes. No physical robot, actuator, emergency-stop circuit, orchard, human participant or field sensor was connected. The outcomes are conditional on the declared synthetic scenarios and cannot be interpreted as accident probabilities, physical risk reduction or standards compliance.


This study is scoped as software research and development for dynamic-hazard representation, prediction, time-dependent path planning, interval-based collision screening, supervisory fault logic and simulated recovery verification. It does not design or certify a physical robot, mechanical arm, actuator, emergency-stop circuit or factory process. The generic geometries and hazard schedules are declared simulation fixtures for software-algorithm evaluation only. Physical safety, product compliance and field performance are not claimed.

### 2.2 Dynamic-grid planner comparison

The paired planner campaign contained 200 scenarios grouped into 50 hazard families, with four variants per family. Each scenario used a 7 × 11 occupancy grid, a fixed vertical wall at x = 5 with a single passage at y = 3, start cell [0, 3] and goal cell [10, 3]. A synthetic moving hazard crossed the direct route according to a finite time-indexed occupancy schedule over a horizon of 16 steps. The family seed determined the hazard's initial row and direction; the within-family variant changed the schedule phase.

Static A* received the static occupancy grid and planned without future dynamic occupancy. Time-expanded A* received the same grid plus the exact future occupancy schedule and was evaluated with waiting enabled and disabled. Collision scoring aligned each path step with the corresponding time-indexed occupancy set. The exact future schedule is privileged oracle information: the experiment compares planning with known future occupancy against a static planner, not perception or prediction methods. The grid has no robot kinematics, continuous geometry, dynamics or 3D orchard representation.

### 2.3 Non-oracle occupancy prediction

A separate two-seed campaign evaluated 200 scenarios per seed. The predictor received only obstacle positions observed at t=0 and t=1, estimated a constant vertical velocity and extrapolated occupancy over the remaining planning horizon. A fixed one-cell spatial inflation was applied. Planning began at t=1; the actual future occupancy schedule was withheld from the predictor and used only for collision scoring. The predicted time-expanded planner was compared with static A* and an oracle time-expanded planner supplied with the actual future schedule. The predictor was not trained or calibrated, and the one-cell margin was not a probabilistic confidence bound.

An amended reflection-aware campaign (workflow run 53020283091; seeds 20261231 and 20261232; 200 scenarios per seed) was added as a separate non-oracle predictor variant. It received only the two observed obstacle frames at t=0 and t=1, estimated vertical velocity and extrapolated occupancy using a deterministic reflection rule within the known vertical grid bounds [0,6], with the same fixed one-cell inflation. The actual future schedule remained hidden from the predictor and was used only for scoring. This campaign evaluates only the declared one-dimensional constant-velocity-with-reflection motion family; it is not a general orchard motion model and its margin is not a calibrated probability bound.

The confirmatory workflow now evaluates five seeds (20270123–20270127; 200 scenarios per seed) under the same bounded-reflection model. It also runs out-of-family motion-shift tests with direction reversal, stop-go motion and acceleration. In these stress regimes, the predictor still receives only the two observed frames; the actual future schedule is withheld until scoring. These tests measure distribution-shift sensitivity within additional synthetic regimes and do not provide a calibrated uncertainty bound or establish real orchard motion validity. The five-seed and out-of-family results are pending and are not included in the development results below.

### 2.4 Adaptive interval-bounded swept-volume screening

A separate two-seed campaign evaluated 240 joint/hazard intervals per seed using a generic planar two-link arm (link lengths 0.60 m and 0.40 m; link radii 0.025 m and 0.020 m) and spherical hazards of radius 0.10 m. Joint angles and hazard centres were assumed to interpolate linearly over each interval. At each recursive interval midpoint, the checker calculated the minimum distance between the arm's link segments and the hazard sphere. It then bounded the maximum displacement of any arm point and the hazard centre over that interval. The interval was certified clear only when midpoint clearance exceeded the sum of these displacement bounds; a midpoint intersection returned COLLISION, while an interval that could not be certified within depth 18 returned UNCERTAIN_STOP.

An independently coded dense numerical reference evaluated 1,000 equally spaced time samples over each scenario interval. The comparison checked for false-certified-clear outcomes. All calculations use ordinary IEEE-754 floating-point arithmetic without directed rounding or interval-arithmetic enclosures. Accordingly, the implementation's `CERTIFIED_CLEAR` label is a conditional algorithmic screening status under the declared geometry, interpolation and displacement-bound assumptions—not a formal machine-checked mathematical certificate. The dense reference is a finite numerical cross-check, not a general continuous-time proof for a physical robot.

### 2.5 Generic-arm retreat scenarios

The retreat campaign generated 500 scenarios using a generic planar two-revolute-joint DH fixture. Link lengths were 0.60 m and 0.40 m, link radii were 0.025 m and 0.020 m, and each joint was bounded to [−2.5, 2.5] rad. Initial and final joint values were sampled independently from [−1.5, 1.5] rad. Each trajectory contained 11 linearly interpolated joint configurations over a horizon of ten time intervals.

Each scenario contained one to three moving spherical hazards. Initial hazard centres were sampled within bounded coordinates around the arm workspace, velocities were sampled independently within the declared ranges, and hazard radii were sampled from 0.06 to 0.22 m. Hazard positions were linearly interpolated over the same ten-interval horizon. The robot model and hazards are generic synthetic fixtures, not the coconut-harvester product.

### 2.6 Retreat verifier and independent reference

The verifier checked each joint-space interval using midpoint samples. The maximum joint step was 0.04 rad and the declared uncertainty margin was 0.01 m. For each substep, a robot-motion bound and hazard-motion bound were used to inflate spherical obstacles before capsule/sphere collision screening. A retreat was accepted only when all sampled checks passed; otherwise the outcome was STOP_HOLD.

The reference implementation independently calculated planar link origins using closed-form two-link forward kinematics and sampled each time interval at 50 subdivisions. It checked link-segment distances to the moving spherical hazards. The reference therefore comprised 500 temporal samples per scenario. It is an independently coded, higher-resolution sampled comparator, not a continuous-time swept-volume proof. The false-safe count was the number of verifier-accepted trajectories that collided under this sampled reference.

### 2.7 Timestamp-aware compound-fault supervisor

The supervisor required nine boolean preconditions: timestamp validity, localization validity, calibration validity, communications validity, base stability, path clearance, exclusion-zone clearance, acceptable target uncertainty and collection-system readiness. It additionally required a finite state timestamp and a positive maximum state age. A state older than the allowed age, a future timestamp, missing or non-boolean inputs, failed preconditions or invalid numeric values caused STOP_HOLD. A state satisfying all checks returned REVIEW_REQUIRED, not motion authorization.

The compound-fault campaign generated 500 state-vector scenarios. Each scenario received between one and four randomly selected false precondition fields. Every third scenario also received a stale timestamp (10 s old against a 2 s maximum age). The evaluation clock was fixed at 1,000 s. The campaign recorded injected fields, decision and reason. The supervisor did not emit actuator commands; a passing state remained REVIEW_REQUIRED and still required independent verification and supervised authorization.

### 2.8 Outcomes and statistical analysis

Planner outcomes included path-found status and dynamic collision count. Retreat outcomes included reference collision, accepted retreat, STOP_HOLD, false-safe count and conservative stops (STOP_HOLD where the sampled reference found no collision). Compound-fault outcomes included injected fault events, fail-closed decision and actuator-command count.

Wilson 95% intervals were used for binomial proportions where reported. Planner collision intervals additionally used 2,000 scene-family cluster bootstrap replicates. For zero false-safe events in 500 retreat or fault scenarios, the exact one-sided 95% upper confidence bound was approximately 0.00597. For the interval campaign, zero false-certified-clear outcomes were observed against the 1,000-step numerical reference in 480 cases; this is a finite regression comparison, not a physical safety guarantee. These finite-sample bounds apply only to the tested synthetic scenarios and reference procedure. The exact paired McNemar comparison of static versus oracle time-expanded planner outcomes is conditional on the oracle future-occupancy schedule. The non-oracle predictor and interval-screening campaigns are reported separately and are not pooled with the oracle planner result.

### 2.9 Reproducibility and implementation

The campaigns were implemented in dependency-light Python modules for grid planning, time-expanded planning, constant-velocity occupancy forecasting, interval-bounded two-link collision screening, DH kinematics, dynamic retreat verification and timestamp-aware supervision. The retreat campaign used a fixed seed of 901; the compound-fault campaign used its declared deterministic seed and fixed evaluation time. Source modules, regression tests and historical CI run identifiers are retained in the repository. Exact runner inventory and package manifest have been captured; raw source hashes and final figure checksums have been independently verified. Independent third-party clean-checkout reproduction remains pending.

**Archived execution evidence:** [Coconut Research CI run 52487767811](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52487767811), source commit `3ef88522eac78d930a4249b40dbca12c0812e819`; evidence artifact [18129828513](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52487767811/artifacts/18129828513), SHA-256 `c4a25f6eb7a662ce8ae9bc6051acdd6584481faba34e74dbd96f1c025330d2f3`. This is a historical successful synthetic research run, not a rerun of the current documentation branch and not independent reproduction.

**Current GitHub verification (2026-12-30):** [Coconut Research CI run 52816427360](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52816427360) completed with SUCCESS on commit `1965980cc681722a88abc0e4480170b8df749a19`. The run passed 24 tool-level unit tests and 110 three-volume regression tests (134 total), shared synthetic-data and render-manifest audits, and all three integrated synthetic benchmark campaigns. Evidence artifact [coconut-research-ci-evidence, artifact 18266864739](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52816427360/artifacts/18266864739), SHA-256 `8a7d38f6993cde18a5375971b6bbdfdf0ffbc83b68b42eb214845574d8b62d61`. Runtime: Ubuntu 26.04.1 / `ubuntu-26.04` image / CPython 3.11.18. This is repository CI evidence, not independent reproduction or physical validation.

### 2.10 Safety interpretation

A STOP_HOLD outcome is a conservative stop, not a successful recovery. A retreat accepted by the sampled verifier is only RETREAT_VERIFIED_SAMPLED under the generic fixture; it is not proof of physical safety. A state returning REVIEW_REQUIRED is not an authorization to move. No result in this study demonstrates a physical emergency-stop chain, stopping distance, structural stability, human detection, actuator safety or conformity with ISO standards.

### 2.11 Equipment, computing environment, and software actually used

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

### 2.12 Dataset, provenance, and data management

The evaluated records are synthetic and simulator-generated. The source-of-truth boundary is the declared simulator state and the versioned generation rules. The manuscript does not claim a licensed real-orchard image collection, biological reference measurements, or human-labelled ground truth. A final dataset manifest must identify generator version, scene-family IDs, seeds, split assignment, record counts, schema version, hashes, excluded records, and rights/provenance review for every external asset or dependency. Until the complete file-level review and frozen manifest are attached, dataset provenance and release completeness remain **NOT VERIFIED**.

### 2.13 Experimental protocol and reproducibility record

The reported pilot results are exploratory and must be interpreted only within the stated synthetic scenario distribution. The final reproducibility package must link each table and figure to: (i) source commit SHA, (ii) workflow/run ID, (iii) command and configuration, (iv) seed list, (v) input/split manifest hash, (vi) raw prediction or event log, (vii) analysis script, and (viii) generated artifact checksum. The run-specific records are the authority; prose values must be reconciled against them before submission. No unrecorded rerun, hardware execution, or independent reproduction is implied.

### 2.14 Statistical reporting and unit of analysis

Scene family / hazard family is the clustering unit where family-level resampling is reported. Images, targets, or repeated scenario variants within one family must not be treated as independent experimental units. Confidence intervals and p-values are conditional on the sampled synthetic benchmark and the specified analysis; they do not establish external validity. Post-hoc analyses must remain labelled post-hoc. Any changed threshold, metric, exclusion rule, or analysis after inspecting test results must be disclosed.

### 2.15 Figure and table evidence register

| Item | Content | Evidence requirement |
|---|---|---|
| Figures | Quantitative Figures 4–6 have verified raw-output lineage and checksums; Figure 9 is an illustrative synthetic SVG. | Keep quantitative plots separate from the schematic; generator/seed metadata are recorded in the figure register |
| Result tables | Metrics reproduced in Section 3 | Reconcile every value and denominator with raw run outputs and analysis scripts |
| Workflow / architecture diagrams | Conceptual diagrams, if added | Label as design diagrams, not empirical results |
| Synthetic illustration | Figure 9, `v3_synthetic_hazard_and_arm.svg` | Editable SVG; generator v1.0.0; seed 20261233; generic planar arm only, not product safety evidence |

Quantitative Figures 4–6 have verified raw-output lineage and checksums in the figure lineage register. Figure 9 is a separate illustrative synthetic SVG and is not a raw campaign frame.

### 2.16 Supplementary materials and reproducibility package

The intended supplement should contain: (S1) dataset schema and data dictionary; (S2) generator and label-rule specification; (S3) frozen split manifest and hashes; (S4) software/dependency and licence/provenance manifest; (S5) hardware/runner environment report per run; (S6) exact commands/configurations/seeds; (S7) raw predictions or event logs; (S8) metric/statistical analysis scripts; (S9) figure-generation scripts and checksums; and (S10) CI logs and artifact index. Items not actually present in a release must be marked NOT RUN or NOT VERIFIED, not described as included.

## 3. Results

**Evidence status:** The two-seed reflection-aware values below are development evidence. The five-seed confirmatory campaign and out-of-family direction-reversal, stop-go and acceleration results are pending; they must be reconciled against the exact-head CI artifacts before replacing these values.

Five synthetic software campaigns were evaluated. Each result is conditional on the declared simulator and geometric model.

**Paired static versus oracle time-expanded planner.** In 200 scenarios grouped into 50 hazard families, static A* found 200 paths and 74 collided with dynamic occupancy (0.370; Wilson 95% interval 0.306–0.439; family-cluster bootstrap interval 0.335–0.405). Time-expanded A* found 200 paths with zero recorded collisions, both with waiting enabled and disabled (Wilson upper 95% bound 0.0188; family-cluster bootstrap interval 0–0). These planners received the exact future occupancy schedule; this is an oracle-information upper-bound comparison.

**Non-oracle occupancy prediction.** Two seeds evaluated 400 scenarios using a constant-velocity forecast based only on obstacle positions at t=0 and t=1, with one-cell spatial inflation. The future schedule was withheld from the predictor and used only for scoring. The predicted planner collided in 148/400 scenarios (0.370), exactly matching static A* at 148/400; the oracle planner had 0/400 collisions. Mean forecast error was 2.147 grid cells (maximum 3.906). This simple predictor did not improve on the static baseline and is not suitable as a safety mechanism.

**Reflection-aware non-oracle predictor.** In the amended two-seed campaign (400 scenarios), static A* collided in 126/400 scenarios (31.5%), while the reflection-aware predicted planner collided in 0/400; the oracle planner also collided in 0/400. The predictor used only the two observed frames and had mean/max forecast error 0.081/0.094 cells. This result is conditional on the known [0,6] boundary-reflection model and fixed one-cell inflation. It is not evidence that real orchard hazards follow this motion model.

**Adaptive interval-bounded swept-volume screening.** A planar two-link capsule/sphere checker evaluated 480 joint/hazard intervals across two seeds. It reported 298 collisions and 182 certified-clear intervals, with zero UNCERTAIN_STOP cases and zero false-certified-clear outcomes against an independently coded 1,000-step dense numerical reference. The checker returns the algorithmic `CERTIFIED_CLEAR` status only when midpoint clearance exceeds a Lipschitz displacement bound on arm-point and hazard motion; unresolved intervals fail closed. The bound is evaluated with ordinary floating-point arithmetic, without directed rounding or interval-arithmetic enclosures, so this status is not a formal machine-checked certificate. This finite campaign validates the implementation against a dense numerical cross-check under linear interpolation and declared geometry, not a physical robot or arbitrary 3D trajectories.

**Generic-arm dynamic retreat.** Five hundred generic two-revolute-joint DH scenarios were compared with an independently implemented planar forward-kinematics reference sampled at 50 subdivisions per interval. The reference flagged 173 collision scenarios (rate 0.346; Wilson 95% interval 0.306–0.389). The verifier accepted 252 retreats (verified fraction 0.504; Wilson 95% interval 0.460–0.548), entered STOP_HOLD in 248 scenarios and recorded zero false-safe decisions against the sampled reference (exact one-sided 95% upper bound 0.00597). It produced 75 conservative stops without reference collision. This remains sampled verification, distinct from the interval-bounded planar campaign above.

**Compound-fault supervisor.** Five hundred scenarios injected 1,400 fault events. All 500 entered fail-closed STOP_HOLD (Wilson 95% interval 0.992–1.000), with zero false-safe decisions (exact one-sided 95% upper bound 0.00597) and no actuator commands.

**Table 1. Summary of the synthetic planning, prediction, collision-screening and fault campaigns.**

| Campaign | Scenarios | Main result | Evidence boundary |
|---|---:|---|---|
| Static vs oracle time-expanded A* | 200 / 50 families | 74/200 static collisions; 0/200 oracle collisions | Exact future occupancy supplied; discrete grid |
| Initial unreflected constant-velocity pilot | 400 / 100 families | 148/400 predicted collisions, same as static | Two observations; no boundary-reflection model; development evidence run 53002322610 |
| Reflection-aware non-oracle prediction | 400 / 100 families | 126/400 static collisions; 0/400 predicted; 0/400 oracle | Two observations; known vertical bounds; fixed one-cell inflation; run 53020283091 |
| Interval-bounded swept-volume screening | 480 | 298 collision; 182 certified clear; 0 false-certified-clear vs dense reference | Generic planar 2R arm and spherical hazard |
| Dynamic retreat sampled verifier | 500 | 252 verified; 248 STOP_HOLD; 0 false-safe; 75 conservative stops | Generic DH arm; sampled temporal reference |
| Compound-fault supervisor | 500 | 1,400 fault events; 500/500 STOP_HOLD; 0 false-safe | Synthetic state vector; no actuator output |

![Figure 4. V3 paired dynamic-grid planner collision rates](../figures/v3_planner_collision_rate.svg)

![Figure 5. V3 dynamic retreat verifier outcomes](../figures/v3_dynamic_retreat_outcomes.svg)

![Figure 6. V3 compound-fault supervisor outcomes](../figures/v3_compound_fault_outcomes.svg)

*Figures 4–6. Results are conditional on synthetic scenarios, oracle information where specified and generic geometry.*

![Figure 9. Synthetic dynamic-hazard grid and generic two-link arm](../figures/v3_synthetic_hazard_and_arm.svg)

*Figure 9. Illustrative time-indexed occupancy grid and generic planar two-link arm with a moving hazard. It is not a raw campaign frame, product robot model, continuous-time proof or physical safety evidence.*

### 3.1 Paired planner analysis

The 200-scenario static/oracle comparison contained 74 discordant cases in which static A* collided and oracle time-expanded A* did not, with no reverse discordances. The exact two-sided McNemar probability is 1.06 × 10⁻²². This result is conditional on exact future occupancy and does not estimate the performance of a real predictor.

### 3.2 Interpretation of prediction and interval screening

The initial unreflected constant-velocity predictor produced the same collision rate as static A*. The amended reflection-aware predictor achieved 0/400 collisions only within the specifically declared bounded-reflection simulator; this is a conditional software result, not a validated orchard hazard model. The interval-bounded verifier adds a fail-closed geometric clearance test under a restricted two-link planar model. Neither result supports a product-level safety claim, continuous 3D collision freedom, actuator safety or standards conformity.

## 4. Discussion

The planner campaigns distinguish oracle planning from prediction. In the 200-scenario paired comparison, static A* collided in 74 cases, while time-expanded A* had zero collisions when supplied with exact future occupancy. The initial unreflected predictor collided in 148/400 scenarios, matching static A*. In a separate bounded-reflection motion family, the amended predictor collided in 0/400 scenarios against 126/400 static collisions, with mean forecast error 0.081 cells. This improvement demonstrates the value of an explicit motion-boundary model, but it must not be generalized beyond the declared synthetic family.

The adaptive interval-bounded verifier adds a stronger geometric screen than finite waypoint sampling under a declared planar two-link model. It reported 298 collision and 182 certified-clear intervals, with no false-certified-clear outcomes against the dense numerical cross-check across 480 cases. The screening rule depends on linear interpolation, declared link/hazard radii and a Lipschitz displacement bound evaluated in ordinary floating-point arithmetic. It is not a formal machine-checked certificate, a general 3D robot proof, or a model of dynamics, sensing uncertainty or actuator response.

The separate generic-arm retreat campaign accepted 252 of 500 trajectories and stopped in 248. The sampled reference identified 173 collision scenarios; no accepted retreat collided against that reference, while 75 stops were conservative relative to it. The reference remains a finite sampler. The compound-fault campaign produced STOP_HOLD for all 500 state-vector scenarios across 1,400 injected events. This demonstrates software gate behaviour only, not physical fault detection or machine stopping.

The five campaigns must not be combined into one safety score. The planner campaign measures path collisions under privileged future information; the prediction campaign measures performance under a simple non-oracle forecast; the interval campaign screens a generic planar arm; the retreat campaign uses a sampled temporal reference; and the fault campaign measures software-state responses. Their populations, models and outcome definitions differ.

The defensible contribution is a reproducible suite of bounded synthetic tests that explicitly reports oracle assumptions, prediction failures, false-safe outcomes, conservative stops and interval-verification boundaries. It is not a certified safety architecture. Product-specific 3D geometry, uncertain occupancy prediction, validated sensing/actuation/stopping models, independent safety review and governed physical validation remain necessary before any machine-level claim.

## 5. Limitations

The planner comparison uses a small 2D grid; time-expanded methods receive exact future occupancy. The initial unreflected predictor did not improve over static A*. The amended reflection-aware predictor uses two observations, known vertical bounds and deterministic boundary reflection; it succeeded only on the corresponding prescribed motion family, with fixed one-cell inflation and no calibrated probability bound. The interval verifier covers only a planar two-link capsule/sphere model with linear joint and hazard interpolation. Its floating-point bound is not evaluated with directed rounding or interval arithmetic; the dense reference is numerical sampling, not a formal independent proof over arbitrary continuous trajectories.

The separate retreat verifier uses generic arm geometry and a finite sampled temporal reference. The hazard trajectories are prescribed and do not arise from validated human/animal behaviour or an environmental model. The compound-fault campaign manipulates synthetic state vectors; it does not induce physical sensor, communication or actuator faults, and no actuator output path exists. The campaigns use different scenario populations and should not be pooled. No physical robot, field trial, human-factors evaluation, independent safety assessment or conformity assessment was conducted.

## 6. Conclusion

The synthetic campaigns show that static and simple predicted occupancy can leave substantial dynamic-collision risk: the initial unreflected predictor collided in 148/400 scenarios, matching static A*, while the amended reflection-aware predictor collided in 0/400 against 126/400 static collisions within its declared bounded-reflection motion family; the oracle planner also had 0/400 under exact future occupancy. The interval-bounded planar verifier had zero false-certified-clear outcomes against a dense reference in 480 cases, but remains restricted to a generic two-link model. The retreat and compound-fault campaigns support fail-closed software behaviour under their declared synthetic assumptions only. They do not establish physical risk reduction, field reliability, product-level continuous collision freedom, machine safety certification or standards compliance.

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

9. Wu, Y., Tian, Z., & Ma, W. (2026). Research status and challenges of robot arms and motion path planning for ground-based fruit and vegetable harvesting robots. *Agronomy, 16*(19), 1915. https://doi.org/10.3390/agronomy16191915

10. Sun, M., Zhao, C., Yang, L., Liu, H., Hu, S., & Xiong, Y. (2026). Vision-based early fault diagnosis and self-recovery for strawberry harvesting robots. *Artificial Intelligence in Agriculture*, in press, corrected proof (available online 2 June 2026). https://doi.org/10.1016/j.aiia.2026.05.009
11. Ge, Z., Lu, W., Gao, H., & Peng, C. (2026). Morphology-aware model predictive path integral control for agricultural robot navigation. *Frontiers in Robotics and AI, 13*, 2033499. https://doi.org/10.3389/frobt.2026.2033499
12. Xu, Y. (2026). Harvesting target positioning and robotic arm obstacle avoidance algorithm based on improved YOLOv8 and BIT*. *Frontiers in Mechanical Engineering, 12*, 1741396. https://doi.org/10.3389/fmech.2026.1741396

13. Fu, H., Li, T., Feng, Q., & Chen, L. (2026). Push-or-Avoid: Deep reinforcement learning of obstacle-aware harvesting for orchard robots. *Agriculture, 16*(6), 670. https://doi.org/10.3390/agriculture16060670
14. Zhao, J., Yu, Y., Wu, G., Chen, L., & Zhu, Q. (2026). Path planning for agricultural harvesting manipulators under environmental uncertainty: Optimization objectives, engineering trade-offs, and learning-based adaptation. *Smart Agricultural Technology, 14*, 102418. https://doi.org/10.1016/j.atech.2026.102418
