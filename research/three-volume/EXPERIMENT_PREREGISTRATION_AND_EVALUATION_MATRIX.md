# Three-Volume Experiment Preregistration and Evaluation Matrix

**Status:** prospective protocol; this document does not claim that new experiments have been executed.  
**Scope:** Volumes 1–3 and shared synthetic-data infrastructure.  
**Execution:** CPU-first, local-first, free software only. No paid APIs, hosted compute, Kaggle, or GitHub Actions as research compute.

## 1. Purpose and evidence boundary

This protocol turns the broad execution plan into an auditable experiment contract: factors, experimental units, baselines, metrics, statistical handling, artifacts and stop rules. Parameters may be amended before the relevant held-out test set is opened. Any change after test inspection must be labelled exploratory and requires a new protocol version and untouched test partition.

Keep three evidence levels separate:
1. Software verification: unit/integration tests, schema checks, deterministic replay, static and security checks.
2. Simulator experiment: measured performance on declared synthetic families and simulator assumptions.
3. External/physical validity: independently characterized physical systems or field conditions. No such evidence is currently established.

Simulator labels are exact only with respect to simulator state. Volume 1 labels are appearance codes, not botanical maturity. Volume 2 reachability is robot-model-specific. Volume 3 safety results are bounded by modeled hazards, geometry, dynamics and fault assumptions.

## 2. Shared protocol — WS-A

### 2.1 Immutable run identity

Every confirmatory run must retain:
- repository URL, branch, full commit SHA and clean/dirty state;
- protocol version and protocol SHA-256;
- operating system, Python/runtime and dependency versions;
- generator, renderer, label-rule, schema and robot-model versions;
- master seed and stable derived seeds per family, scene and subsystem;
- scene/scenario family IDs, split manifest hash and configuration hash;
- start/end timestamps, wall time, CPU/thread count and peak memory where measurable;
- stdout/stderr, exit code, warnings and failure records.

A run without commit, configuration, seed and raw output is exploratory and cannot support manuscript results.

### 2.2 Determinism and split isolation

- Derive seeds from a documented stable hash of master seed, family ID, scene ID and subsystem. Do not rely on process-randomized language hashes or iteration order.
- Freeze train/validation/test membership at scene-family level before model tuning.
- Keep all views, augmentations, frames, object instances and near-duplicate renders from one family in the same split.
- Retain exact file hashes and duplicate/near-duplicate audit. Inspect whether family definitions prevent semantic leakage.
- Test access is one-way for final reporting. Any subsequent tuning creates a new protocol and untouched test partition.
- Unknown/OOD cases are a separate stratum, never silently forced into a known class.

### 2.3 Statistical analysis

- Independent resampling unit: scene family for Volumes 1–2; independently generated scenario family for Volume 3. Pixels, frames and repeated views are not independent samples.
- Report point estimates and 95% family-cluster bootstrap intervals. Retain bootstrap seed, replicate count, resampling unit and interval method. If too few independent families exist for stable intervals, disclose that limitation.
- Publish metric denominators and missing, abstained, invalid and failed counts. Do not remove failures from denominators without defining the estimand.
- Predeclare primary metrics. Mark additional slices exploratory or control multiplicity for confirmatory comparisons.
- Do not select sample sizes by searching for favourable outcomes. Use a pilot to estimate variance, then document a target interval-width or power calculation before confirmatory runs.
- Report negative results, solver failures, timeouts and invalid inputs.

### 2.4 Required artifacts

Each confirmatory run retains: protocol/configuration; scene/scenario manifest; raw simulator truth and sensor outputs; predictions/decisions; per-case and aggregate metrics; uncertainty intervals; split/integrity reports; environment manifest; SHA-256 list; run logs; and exact clean-checkout reproduction commands. Figures and tables must be generated from retained machine-readable results, not independently edited.

---

## 3. Volume 1 — appearance-stage classification

### 3.1 Research object

Operational visible-appearance codes for coconut fruit in a synthetic domain: young_green, mature_green, yellow, brown_aging, plus a separate unknown/OOD state. These codes are not validated botanical maturity classes.

**Primary question:** under family-disjoint synthetic evaluation, how do transparent appearance baselines and CPU-feasible classifiers trade off known-class discrimination, unknown rejection, calibration and robustness to controlled rendering changes?

### 3.2 Generator factors

Expose and record:
- fruit geometry: length, width, aspect ratio, curvature and silhouette irregularity;
- surface appearance: hue, saturation, value, spatial colour variation, blemish/speckle density, texture scale and orientation;
- object pose: azimuth, elevation, roll, camera distance and projected size;
- visibility: leaf/fruit occlusion, truncation and overlap;
- illumination: direction, intensity, colour-temperature proxy and shadow strength;
- background: foliage density, sky/soil fraction and clutter;
- sensor/render effects: blur, quantization, noise, compression proxy and exposure shift.

Ranges are synthetic design ranges unless supported by independently sourced measurements. Class mapping must use documented simulator variables and must not collapse to one unique colour, background, size or seed range per class. Unknown cases should include combinations outside declared known support.

### 3.3 Experimental design

1. Generator integrity pilot: deterministic replay, label-rule checks, masks/bounds, parameter ranges and family isolation.
2. Baseline pilot: class-prior baseline, transparent colour statistics, colour-plus-texture features and one fixed CPU classical classifier.
3. Confirmatory stress slices: vary one nuisance factor at a time, then predeclare selected interactions: lighting×occlusion, scale×blur, background×colour shift. Balance class and family; avoid confounding class with nuisance factors.
4. Unknown/OOD campaign: freeze held-out appearance combinations and nuisance ranges; select abstention threshold using validation only.
5. Final evaluation: locked models on untouched test families and declared stress slices.

### 3.4 Baselines and metrics

Baselines: majority/class-prior; transparent colour-statistic rule; colour-plus-texture with a fixed classical classifier; optional compact model only if CPU runtime, memory, dependency licence and reproducibility are acceptable.

Primary metrics:
- known-class macro-F1 and balanced accuracy;
- per-class precision/recall and confusion matrix;
- unknown detection AUROC/AUPRC where score semantics permit;
- unknown rejection rate at a validation-fixed operating point;
- coverage versus selective risk with explicit abstention denominator;
- Brier score and fixed-bin ECE with published bins and reliability data.

Secondary metrics: per-factor degradation; calibration shift across families; latency distribution and peak memory on a named CPU; performance by projected-size and occlusion bands.

### 3.5 Negative controls and stop/go

A metadata-only classifier must not predict labels above chance on the frozen split; investigate any signal. Report class-prior baseline. Check whether seed, family ID, filename, background, object scale or renderer order encodes class. Test invalid frames, extreme occlusion, truncation, unknown combinations and corrupted metadata. A random-image split may be shown only as a leakage demonstration; family-disjoint is primary.

**Palette counterfactual amendment:** the renderer now supports `palette_mode=label_independent`, in which each object's hue centre is sampled independently of its appearance label while the same geometric and nuisance generation path is retained. The mode is a controlled counterfactual, not evidence that morphology alone identifies the labels. Before confirmatory claims, freeze paired family-disjoint scenes, audit hue distributions/overlap per class, and report colour-only, morphology/texture-only, metadata-only and class-prior controls. Report both `class_correlated` and `label_independent` modes; do not tune the classifier on the locked test families.

**Stop** if label is effectively a palette lookup, class is confounded, family leakage exists or unknown cases are not independently defined. **Proceed** only after coconut-specific 3D appearance geometry/material variation is documented, class mapping is non-trivial, baselines/splits are frozen and integrity tests pass.

**Prohibited claims:** biological maturity, internal quality, harvest readiness, real-image accuracy or sim-to-real transfer.

---

## 4. Volume 2 — 3D localization and robot-specific reachability

### 4.1 Research object

Deterministic 3D coconut-bunch scene truth, virtual depth sensing, non-oracle target localization and feasibility relative to a fully specified robot model.

**Primary question:** how do depth-localization methods and uncertainty-aware feasibility checks behave under sensor degradation, occlusion, geometry variation and robot-model constraints?

### 4.2 Coordinate and scene contract

Define right-handed SI frames for world/orchard, tree/trunk, robot base, camera optical, end-effector/tool and each target object. Specify transform direction/composition, quaternion convention, pixel origin/centre convention, intrinsics, distortion, depth units/range, invalid sentinel, timestamps and calibration perturbations. Retain transform matrices and source parameters. Test identity, inverse, round-trip, projection and unprojection against analytic fixtures.

Scene factors: trunk/branch geometry; bunch envelope and individual fruit geometry; attachment pose and target IDs; canopy/leaf occlusion; robot base, mast, arm, tool, stabilizer and exclusion zones (only for a documented model); camera noise, quantization, range-dependent dropout and invalid depth; calibration perturbation, timestamp mismatch, scene density and target separation.

All geometric ranges remain simulator assumptions until supported by rights-cleared measurements or authoritative references. The current generic DH arm is a software fixture, not a selected harvester. Without a named, dimensioned robot/tool/stabilizer model, robot feasibility must be UNKNOWN, not reachable.

### 4.3 Localization baselines

1. Oracle instance mask plus depth: diagnostic upper bound only, never headline method.
2. Connected depth-component estimator without instance mask.
3. Geometric centroid/median-depth estimator.
4. One fixed robust alternative such as RANSAC or documented clustering, only if implementable with approved free dependencies.

Do not compare oracle-mask and non-oracle methods as equivalent inputs. Separate detection, association, 3D localization and reachability.

### 4.4 Metrics

Localization: 3D Euclidean error (mean, median, 90th/95th percentile); axis-wise bias; estimate coverage; abstention and invalid-depth rate; association precision/recall and ID-switches for multiple targets; error versus range, occlusion, point count and calibration perturbation.

Reachability: IK success/failure; joint-limit and collision rejection; minimum link/tool/base clearance; false-safe rate (predicted feasible, model truth infeasible); false-reject rate; UNKNOWN rate when geometry/calibration/obstacle state is missing.

Uncertainty: covariance validity and positive-semidefinite checks; empirical coverage of confidence ellipsoids; calibration error by range/occlusion; correlated-error stress. If propagation assumes independent errors, label that assumption and do not generalize without correlated-error tests.

**Full-covariance implementation amendment:** the analytic first-order pinhole propagator now accepts either the legacy seven independent variances or a full 7×7 covariance matrix ordered `(u,v,z,fx,fy,cx,cy)`. The full matrix is checked for symmetry and positive semidefiniteness before applying `J Σ Jᵀ`. This supports declared correlations but does not estimate them. Freeze independent analytic fixtures and Monte Carlo joint-ellipsoid coverage tests; calibration values must come from a separately justified sensor/error model, not chosen to make coverage pass.

### 4.5 Stop/go

Test empty, sparse, multi-component, merged, occluded and invalid-depth scenes; calibration offsets; range-dependent noise; near-singular IK; and reachability boundaries. Collision geometry must include links, tool, base and stabilizer wherever present. Missing geometry forces UNKNOWN. Primary estimator must not receive truth masks.

**Stop** if camera geometry is undefined, robot model is generic/underspecified, collision geometry is incomplete or any false-safe case is silently accepted. **Proceed** only with reproducible 3D sensing, non-oracle estimation, named robot/tool model and independently checked collision/reachability oracle.

**Prohibited claims:** physical reach, harvest success or real-world safety without separate hardware validation.

---

## 5. Volume 3 — safety-aware planning and recovery

### 5.1 Research object

Simulation-bounded planning, operational safety-state transitions and recovery under declared static/dynamic hazards and injected faults.

**Primary question:** compared with simple planning baselines, does a time-aware planner and fail-closed supervisor reduce modeled collisions/unsafe transitions while preserving measurable task completion and verified retreat opportunities?

### 5.2 Scenario factors

Static obstacles and exclusion zones; moving obstacles with explicit trajectories and uncertainty bounds; changing occupancy and blocked corridors; localization drift/jump; stale/missing timestamps; sensor dropout and contradictory readings; communications loss; actuator/joint-limit/power faults; emergency-stop requests; blocked retreat; single and compound faults; stop-distance assumptions and clearance constraints.

A supplied future-occupancy schedule is an oracle input to the time-expanded planner, not a perception or prediction model. Report it as an oracle-schedule baseline until a separately tested predictor exists.

**Non-oracle predictor stress amendment (prospective):** retain the existing two-observation constant-velocity/boundary-reflection predictor as a transparent baseline, but evaluate it separately on motion families withheld from its generator: (i) one-time direction reversal, (ii) stop-go motion, and (iii) acceleration. The predictor receives only the first two observed frames; subsequent occupancy is withheld and used only for scoring. Report per-family forecast error, path availability, actual future collisions, abstentions and all scenario logs. These are deliberately synthetic distribution-shift tests, not field motion models. The sensitivity runner has been implemented; no new OOD campaign results are claimed until executed on frozen seeds. Any probability/uncertainty calibration remains a separate open requirement.

### 5.3 Baselines and fault campaign

Planner baselines: static grid A*; time-expanded A* with supplied future occupancy; time-expanded A* with waiting disabled; fail-closed STOP/HOLD under invalid or stale safety-critical inputs. Give all planners identical frozen scenarios and constraints. Separate planner success from supervisor intervention.

Balance scenarios across fault class, onset phase (approach, target interaction, retreat), obstacle condition and single/compound combinations. Retain fault ID/type, trigger, onset/duration, sensor values/timestamps, supervisor states/reason/action, planner request/response, path version, stop request/acknowledgement, simulated stop state, retreat request, independently checked retreat feasibility and outcome.

A retreat request is not a successful recovery. Recovery success requires independent feasibility verification and completion without violating declared constraints. STOP/HOLD correctness must be assessed against expected response for each scenario, not automatically counted as correct.

### 5.4 Metrics

Primary: collision/constraint violation rate per scenario and exposure unit; false-safe and missed-hazard rate; fault detection and correct safe-state transition; verified recovery success among independently feasible cases; STOP/HOLD correctness and unnecessary-stop rate.

Secondary: task completion, path cost/time, minimum clearance, time to detect/stop/recover, planner timeout/no-path, recovery attempt, blocked-retreat and unresolved-fault rates. Publish full confusion matrices and denominator definitions. Zero collisions in a small/simple grid is not proof of safety.

### 5.5 Stop/go

**Stop** if hazard schedule is non-deterministic, stale/missing critical input can authorize motion, STOP/HOLD semantics are ambiguous, recovery is counted without independent feasibility, or sampled collision checks are described as continuous proof. **Proceed** only after integrated scenario engine, planner, supervisor, fault injector and independent trajectory/retreat verifier produce retained logs for every predeclared case.

**Prohibited claims:** real-world safety, certification or field reliability.

---

## 6. Cross-volume separation

| Dimension | Volume 1 | Volume 2 | Volume 3 |
|---|---|---|---|
| Primary output | Appearance code and uncertainty | 3D target pose and robot-model feasibility | Plan and safety/recovery trace |
| Independent unit | Scene family | 3D scene family | Scenario family |
| Core baseline | Colour/texture classifier | Oracle diagnostic plus non-oracle depth estimator | Static A* and time-expanded A* |
| Headline metrics | Macro-F1, unknown rejection, calibration | 3D error, coverage, false-safe | Collision/false-safe, fault response, verified recovery |
| Explicit non-claim | Biological maturity | Physical harvest reach | Certified physical safety |

Shared generator code is infrastructure, not three independent novelty claims. Disclose reused data and methods. Keep each primary question, test design and headline contribution distinct; do not salami-slice one experiment into three papers.

## 7. Reproducibility and release gates

- [ ] Protocol/configuration frozen before test execution.
- [ ] Source commit and environment pinned.
- [ ] Split/scenario-family isolation audit passes.
- [ ] Deterministic replay passes from a clean checkout.
- [ ] Raw inputs, outputs, logs and failed cases retained.
- [ ] Metric denominators and confidence intervals independently checked.
- [ ] Figures/tables generated from retained machine-readable results.
- [ ] Dependency, model, asset, data-rights and origin/control checks complete.
- [ ] SHA-256 manifest generated and verified.
- [ ] Claim-to-evidence audit supports every result and table.
- [ ] Independent reproduction by a second environment/operator completed.
- [ ] Journal category/year, indexing and mandatory charges rechecked.
- [ ] Authorship, funding, conflict, ethics and AI-use statements confirmed by actual author(s).

If any mandatory gate is open, status remains working draft / NO-GO for submission.

## 8. CPU execution and Actions conservation

1. Run cheap schema, deterministic and unit tests locally before large scene generation.
2. Use a small pilot per volume to estimate runtime/memory; avoid unbounded factorial sweeps.
3. Generate manifests once and reuse immutable content-addressed data.
4. Reuse cached outputs only when generator, config and source hashes match.
5. Parallelize independent CPU jobs only after measuring memory; otherwise sequence them in one local process.
6. Batch code/docs into one consolidated commit.
7. Let normal push/PR automation run once; do not manually dispatch or rerun successful workflows.
8. Inspect failed job logs before rerunning only actionable failed jobs.
9. Never use Actions minutes as a substitute for scientific compute.
10. Record actual machine, wall time and memory; do not infer local execution from CI.

## 9. Status at creation

This is a prospective protocol. Previously retained pilot/smoke outputs and CI checks remain the established evidence. Existing foundations include a 2D orthographic appearance proxy, depth-component localization fixtures, generic DH kinematics, a sampled joint-trajectory checker and a 2D time-expanded grid planner. These do not yet satisfy 3D, robot-specific, integrated-hazard or full confirmatory requirements.

**Publication decision: NO-GO for all three volumes** until experiment, novelty, provenance, reproduction, citation and author/journal gates are satisfied.


## C01 protocol amendment — morphology feature and new confirmatory split

The class-independent blemish nuisance is retained and is not a class cue. The next C01 development version adds a separate overlapping simulator-defined elongation distribution per appearance code and depth-derived 3D covariance eigenvalue-ratio features. These are synthetic appearance-code constructs only; they are not validated botanical maturity or harvest-readiness labels. RGB hue remains an intervention factor and may not be the sole class signal.

The confirmatory C01 matrix is moved to fresh seeds 20270101 and 20270102. Prior seeds 20261232/20261233 remain exploratory development evidence and must not be presented as confirmatory results for this amended protocol. Non-oracle RGB-D detector thresholds continue to be selected using validation families only; the classifier continues to use oracle instance-mask ROI as an upper-bound experiment, not end-to-end detection. The detector's object-level scoring now uses exact maximum-cardinality one-to-one IoU assignment, maximizing total IoU among assignments with equal cardinality; this avoids greedy matching undercounting when proposals overlap multiple targets. The exact matcher is limited to 16 ground-truth boxes per scene, consistent with the current small-scene protocol. Report detector metrics separately from oracle-ROI classifier metrics, and rerun the detector campaign before updating any numerical claim. A detector-only execution mode skips oracle-ROI feature extraction/classification. The confirmatory detector campaign runner defaults to five predeclared seeds (20270111–20270115), 200 families per seed and 1,000 family-cluster bootstrap replicates per seed; it reports per-seed locked-test metrics and intervals plus descriptive pooled counts (no pooled CI). Any change to seeds, family count or bootstrap settings must be disclosed as a protocol deviation before viewing the locked test results.


## C01 protocol amendment — feature-isolated ablations and selective OOD control

The next confirmatory version reports separate histogram, RGB-moment, local-texture, 3D-morphology, and combined-feature ablations. OOD threshold selection is changed from unconstrained balanced accuracy to maximum unknown rejection subject to at least 90% known-class acceptance, with threshold selection performed on validation families only. Test families remain untouched until final scoring.

Fresh confirmatory seeds: 20270103 and 20270104. Results from seeds 20270101/20270102 are retained as development evidence for the morphology-feature version and are not reused as the confirmatory result for this OOD/ablation amendment.


## C01 open-set morphology correction and software-only scope

The factorial pilot (seeds 20270103/20270104) showed substantial unknown false acceptance and poor known-class discrimination. The prior unknown morphology generator overlapped the known-class support, so the pilot cannot establish open-set recognition. The confirmatory generator is corrected: known classes retain overlapping simulator aspect-ratio ranges [0.75,1.50]; unknown samples use out-of-support mixtures [0.50,0.60] or [1.70,1.90]. In the morphology-independent counterfactual, all classes including unknown share [0.65,1.60]. These are synthetic generator assumptions, not biological facts. Confirmatory seeds are 20270109 and 20270110. The primary outcome remains the pre-specified open-set classifier with known coverage and unknown false-acceptance reported separately; no feature family is promoted to primary based solely on a pilot.

The research scope is software-only: synthetic image/depth generation, computer-vision algorithms, 3D estimation, statistical evaluation and reproducibility. Mechanical design, factory engineering, physical prototype testing and hardware certification are outside the present study and are not prerequisites for software-method claims.


## C01 protocol amendment — expanded silhouette morphology descriptors

The open-set morphology pilot (seeds 20270109/20270110) showed that the existing three depth-covariance ratios were insufficient for robust unknown rejection and that hue-independent known-class discrimination remained weak. The next software version adds five non-colour morphology descriptors from the oracle ROI: 2D bounding-box aspect ratio, 2D PCA axis ratio, silhouette fill ratio, boundary compactness and 10th–90th percentile depth spread. These are added to the three existing 3D covariance ratios. The morphology ablation now contains exactly these eight features; RGB moments are separated from texture and morphology in the ablation contract.

The ROI remains simulator-mask-derived for the classifier and is explicitly an oracle-ROI upper bound. It must not be described as end-to-end perception. The separate non-oracle RGB-D detector continues to be evaluated independently. Fresh confirmatory seeds: 20270111 and 20270112. The 20270109/20270110 runs remain development evidence and are not reused as confirmatory results for this feature amendment. No feature mode is promoted to primary until its performance and unknown false-acceptance are demonstrated on the locked confirmatory test families.


## C02 protocol amendment — fresh multi-seed joint-uncertainty evaluation

The first-order covariance implementation accepts a full 7×7 symmetric positive-semidefinite input covariance and propagates it using JΣJᵀ. A closed-form correlated u–z variance fixture and a seeded Monte Carlo-versus-analytic agreement test have been added; they are prospective regression checks and are not results until executed. The Monte Carlo validator additionally reports joint 3D chi-square ellipsoid coverage at nominal 50%, 80%, 90%, 95% and 99% levels using the analytic first-order covariance and nominal pinhole projection as centre. Singular analytic covariance yields an explicit undefined status. These coverage values quantify numerical agreement under the supplied Gaussian input model; they are not empirical sensor calibration. The prospective 95% regression tolerance is ±2 percentage points for the declared 20,000-draw fixture. The software-only C02 implementation now estimates a componentwise position bias using validation-family matched residuals, then applies validation-only covariance inflation against the chi-square df=3 95% reference. Raw joint coverage, bias-corrected joint coverage, the estimated bias vector and the covariance inflation factor are all reported separately. This amendment corrects the previous calibration procedure, which used uncorrected joint residuals and did not account for the observed systematic depth-axis bias.

The previous seed campaigns are retained as development evidence. Fresh confirmatory seeds are 20270113, 20270114 and 20270115, each run at nominal (5 mm / 5% dropout), intermediate (10 mm / 15%) and stress (20 mm / 25%) conditions. The software-only endpoint is depth-based 3D target localization and uncertainty estimation; robot-specific reachability and mechanical geometry are explicitly out of scope. Large covariance inflation or poor raw coverage must be reported as calibration failure/low informativeness, not treated as a successful estimator merely because empirical coverage rises.


## 2027-01-01 parallel full-campaign execution amendment

The following runners and target-branch workflow jobs are added. These are prospective protocols until the workflow artifacts are produced and audited.

- **C01 non-oracle RGB-D detector:** five seeds (20270111–20270115), 200 scene families per seed, 1,000 family-cluster bootstrap replicates per seed. Detector-only mode bypasses oracle-ROI classifier work. Score threshold is selected using validation families only; locked test families are evaluated once. Per-seed confidence intervals are retained; pooled counts are descriptive only.
- **C02 correlated input covariance:** five seeds (20270111–20270115), u–z correlations −0.5, 0, +0.5, 20,000 Gaussian Monte Carlo draws per seed/correlation. Report marginal variance ratios, joint 3D chi-square ellipsoid coverage at 50/80/90/95/99%, and per-run Wilson intervals. This evaluates declared covariance assumptions, not physical sensor calibration.
- **C03 predicted occupancy and OOD sensitivity:** five seeds (20270111–20270115), 200 synthetic scenarios per seed; OOD modes are direction reversal, stop-go and acceleration. Retain scenario logs, path availability and actual future collision screening. Descriptive across-seed means are not pooled inferential estimates.
- **Execution topology:** regression tests and the C01, C02 and C03 full campaigns are independent jobs and may run in parallel. A clean-checkout replay is gated on their completion. Workflow artifacts are the required evidence source; queued/pending jobs, source commits and local mathematical fixtures are not substitutes for completed runs.
- **Stop/interpretation rule:** any failed test or campaign is retained as a negative result, investigated and rerun only after a documented correction. Do not overwrite historical metrics or promote unexecuted outputs to manuscript results. No CI PASS, campaign PASS, sensor calibration, field validation or physical safety claim is implied by adding these workflows.
