

## Historical expanded integrated benchmark evidence — 2026-12-29 (superseded by 2026-12-31 rerun)

**Historical run:** [Coconut Research CI / run 52801095714](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52801095714)  
**PR source head:** `83884cd7c3b7bdf22d7601d540f86599fbed4da4`  
**Workflow checkout/merge commit:** `1572c3dc864290438840656313c4a756f2d7651b`  
**Artifact:** `coconut-research-ci-evidence`, ID `18130110556`, SHA-256 `8a824ce62126227c5671c7ae1cfbf12f6bec0e87eb4cde9ac0a5f01e6bda8afe`.

All regression, legacy smoke, expanded integrated benchmark, dynamic retreat, compound-fault, source-hash and artifact-upload steps passed. This run includes 300 V1 scene families, 180 V2 families per noise condition, 200 paired V3 planner scenarios across 50 hazard families, 500 dynamic-retreat scenarios and 500 compound-fault scenarios.

### Expanded results

| Workstream | Expanded pilot result | Interpretation / remaining limitation |
|---|---|---|
| V1 — 3D appearance | 300 families / 1,500 scenes; split 1,060/215/225; 45 held-out test families. Best histogram macro-F1 0.606 (95% family-cluster interval 0.554–0.647); known coverage 0.889; accepted-known accuracy 0.644; unknown rejection 0.556 and false acceptance 0.444. | High-illumination histogram macro-F1 0.497 vs 0.748 at low illumination. Oracle instance-mask ROI, simulator labels and low-fidelity image formation remain. |
| V2 — nominal depth localization | 180 families / 29 test families; σ=5 mm, dropout 5%: P=0.280 (95% CI 0.238–0.323), R=0.900 (0.803–0.967), F1=0.427 (0.373–0.481), mean error 0.148 m (0.141–0.156), p95=0.194 m. | 139 false proposals; raw z-axis 95% coverage 0.0. Validation-only correction used 37 matches/axis; calibrated marginal coverage [1.000, 0.981, 1.000]. |
| V2 — stress depth localization | 180 families / 29 test families; σ=20 mm, dropout 25%: P=0.160 (0.138–0.182), R=0.883 (0.797–0.964), F1=0.270 (0.238–0.302), mean error 0.159 m (0.150–0.169), p95=0.236 m. | 279 false proposals; raw z-axis coverage 0.0. Validation-only correction used 44 matches/axis; calibrated marginal coverage [0.981, 0.981, 0.906]. Not joint 3D calibration. |
| V2 — robot geometry gate | Preliminary base-envelope study linked: stowed length 2.4–2.8 m, width 1.35–1.60 m, height 1.65–1.95 m, stabilizer width 2.8–3.6 m, clearance 0.35–0.50 m. | Boom/tool/actuator, load-bearing stabilizer, mass/COG/payload and soil-bearing models remain missing. Geometry is preliminary/not frozen; reachability stays UNKNOWN. |
| V3 — paired dynamic-grid planners | 200 scenarios / 50 families: static A* 77/200 collisions (0.385; family-cluster CI 0.35–0.42); time-expanded wait/no-wait 0/200 (family-cluster CI 0–0). | Time-expanded planners receive exact future occupancy (oracle); discrete grid only. |
| V3 — dynamic retreat | 500 generic DH-arm scenarios; 166 sampled-reference collision scenarios; 248 verified retreats; 252 STOP_HOLD; 0 false-safe; 86 conservative stops; 22,723 hazard pairs. Independent closed-form planar FK is cross-checked against DH FK. | Temporal reference still uses 50 subdivisions per interval; not continuous proof or product geometry. |
| V3 — compound faults | 500 scenarios; 1,426 fault events; 500/500 STOP_HOLD; 0 false-safe; no actuator commands. | Synthetic state-vector supervisor only. |

V2 intervals use 500 family-cluster bootstrap replicates; V3 planner intervals use 2,000 family-cluster replicates plus Wilson intervals. These quantify only generated synthetic family/scenario variation and are not field-risk estimates.

At that historical snapshot, the six manuscripts were Draft C. They have since been updated to Draft D against the 2026-12-31 fresh-seed rerun. All three remain **NOT APPROVED FOR SUBMISSION**: V1 still has weak OOD and illumination sensitivity; V2 precision and depth uncertainty remain inadequate; V3 still lacks product geometry and formal continuous collision proof.


## Literature and novelty repositioning update — 2026-12-29

The six EN/TH manuscripts now include a focused related-work/novelty-positioning subsection and additional DOI-identified literature. Direct implications:
- V1: synthetic agricultural data generation, automatic labels and mixed-domain benchmarking are established. Novelty is narrowed to the coconut appearance-code contract, family-disjoint open-set evaluation and nuisance-stratified synthetic benchmark; no sim-to-real claim.
- V2: high-performing RGB-D orchard localization and multi-view calibration already exist. Current depth-only F1/error are far below those studies and are framed as a synthetic stress/failure and uncertainty-miscalibration audit, not a new high-accuracy method.
- V3: uncertainty-aware obstacle planning, dynamic action shielding and agricultural safety standards already exist. Contribution is narrowed to scenario/fault reproducibility, fail-closed state supervision, explicit false-safe accounting and an independently coded planar FK reference; no safety certification or continuous proof.
The latest DOI records and exact novelty boundaries are in `LITERATURE_NOVELTY_GAP_REGISTER.md`. The search is targeted, not exhaustive; systematic search strings, screening, citation chaining and final Crossref/publisher checks remain required before submission.

## Historical current-head verification and evidence lock — 2026-12-29

**PR:** [Draft PR #439](https://github.com/Pui89/Coconut-Harvest-AI/pull/439)  
**Verified source head:** `849015ba837eb320e71aebbb8a73b960c821333b`  
**Coconut Research CI:** [run 52486481434](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52486481434) — success.  
**Evidence artifact:** [coconut-research-ci-evidence / artifact 18128369878](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52486481434/artifacts/18128369878)  
**Artifact SHA-256:** `025096798b434f9da1fc248ff3e880950c23439ffc5126a4f6c50333a41ec0a8`.

The current-head research job completed both regression suites: **24/24 standard-library tool tests + 110/110 three-volume tests = 134/134 passed**. It also completed shared synthetic metadata generation/audit, the 800-scene rendering audit, V1/V2/V3 benchmark runners, dynamic-retreat and compound-fault campaigns, and evidence upload. The separate repository-wide `tests` workflow (run 52486481776), `security` workflow (run 52486481454), and the other automatically triggered PR checks also completed successfully; all 12 current-head workflow runs returned success. This is software and simulator evidence, not independent reproduction or physical validation.

### Evidence summary from the archived current-head artifact

| Paper | Executed synthetic evidence | Critical interpretation |
|---|---|---|
| **1 — Appearance / open-set** | 300 families / 1,500 3D point-splat scenes; 45 held-out test families. Best histogram kNN macro-F1 0.606 (95% family-cluster interval 0.554–0.647), known coverage 0.889, accepted-known accuracy 0.644, unknown rejection 0.556, unknown false acceptance 0.444. | Oracle instance-mask ROI; low-fidelity renderer; illumination sensitivity. Operational appearance codes only—not botanical maturity or field performance. |
| **2 — Depth localization / uncertainty** | 180 families per condition / 29 held-out test families. Nominal (5 mm depth sigma, 5% dropout): P=0.280, R=0.900, F1=0.427, mean error=0.148 m, p95=0.194 m. Stress (20 mm, 25% dropout): P=0.160, R=0.883, F1=0.270, mean error=0.159 m, p95=0.236 m. | High false-positive counts (139 nominal; 279 stress); raw marginal 95% coverage on depth axis is zero. Validation-only correction is marginal axis-wise, not joint 3D calibration. Product reachability remains UNKNOWN because boom/tool/stabilizer/load/mass/CoG/payload model is incomplete. |
| **3 — Dynamic hazards / fail-closed recovery** | 200 paired grid scenarios / 50 families: static A* collisions 77/200 (0.385; family-cluster interval 0.35–0.42); time-expanded A* with/without waiting 0/200 with oracle future occupancy. 500 dynamic-retreat scenarios: 248 sampled-verified retreats, 252 STOP_HOLD, zero false-safe against a 50-subdivision sampled reference. 500 compound-fault scenarios / 1,426 injected events: 500 STOP_HOLD, zero false-safe, no actuator commands. | Generic two-link arm, synthetic spherical hazards and oracle schedules; sampled checks are not continuous collision proofs, physical risk reduction or certification. |

Shared dataset audit: 5,000 records / 1,000 families; train/validation/test = 3,940/550/510; no audit errors. Rendering audit: 800 scenes, no audit errors. The benchmark artifact and its source commit are retained in the workflow artifact; use its JSON/JSONL outputs as the numerical source of truth.

### Manuscript status and next gates

The three English full-text working manuscripts are present in `research/three-volume/manuscripts/` and have distinct, evidence-bounded scopes and titles. Thai companion manuscripts are retained as parallel working drafts. The current pilot results are recorded in the manuscript Results and the preceding expanded-evidence section; this current-head run independently re-executed the same configured benchmark and confirmed matching headline values.

**Publication decision: NO-GO for submission at this stage.** These are structured international-journal working manuscripts, not accepted/publishable final papers. Before submission, close: (1) non-oracle V1 detection and stronger OOD/illumination robustness; (2) V2 candidate association, false-positive reduction, calibrated sensor model and frozen product-specific robot geometry; (3) V3 non-oracle hazard perception/prediction, product-specific 3D robot geometry and stronger continuous-time collision verification; plus clean-checkout independent reproduction, complete provenance/licence/origin audit, systematic literature screening and DOI validation, final figures/tables, journal scope/format/fees, and author declarations. No field performance, physical safety, conformity, or certification claim is authorized.



## Prior documentation closeout and PR-head verification — 2026-12-29

**Source/documentation baseline:** `3ef88522eac78d930a4249b40dbca12c0812e819`  
**Latest Research CI:** [run 52487767811](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52487767811) — success.  
**Artifact:** [coconut-research-ci-evidence / 18129828513](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52487767811/artifacts/18129828513)  
**Artifact SHA-256:** `c4a25f6eb7a662ce8ae9bc6051acdd6584481faba34e74dbd96f1c025330d2f3`.

The exact PR-head run completed 24/24 standard-library tool tests and 110/110 three-volume regression tests (134/134 total), shared synthetic metadata generation/audit, the 800-scene rendering audit, V1/V2/V3 benchmark steps, dynamic-retreat and compound-fault campaigns, and artifact upload. All 12 automatically triggered PR workflows for this source/documentation commit completed successfully. The run confirms the documented software/simulator evidence; it does not establish independent reproduction, field validity, physical safety or journal acceptance.

**GPT documentation closeout:** the six EN/TH manuscripts and central research documentation are synchronized to this evidence snapshot. See [DOCUMENTATION_COMPLETION_REGISTER.md](DOCUMENTATION_COMPLETION_REGISTER.md). No current-evidence-only prose/status synchronization remains open. Scientific and author/journal gates remain open, so publication status stays **NO-GO**.


## Bibliographic audit update

First-pass DOI/title matching: 26 unique records checked; duplicate reference numbering corrected and Thai/English reference lists harmonized. Final metadata, in-text citation mapping, ISO edition/status, and rights checks remain open. See [REFERENCE_AUDIT_LOG.md](REFERENCE_AUDIT_LOG.md).


## Post-hoc statistical audit — 2026-12-29

Retained CI artifact 18131602879 (SHA-256 `319635e19b14e28c3b260c2afec20abd2597101a663596dd691df3302a1d5016`) was reanalysed with 10,000 family-cluster bootstrap replicates. V1 histogram macro-F1 0.606 (95% interval 0.551–0.654), unknown false acceptance 0.444 and clear illumination sensitivity. V2 precision 0.280 nominal / 0.160 stress, raw depth-axis uncertainty coverage 0/54 and 0/53; reachability remains UNKNOWN. V3 static A* had 77/200 collisions versus 0/200 for time-expanded A* under oracle future occupancy; compound-fault supervisor entered STOP_HOLD in all 500/500 declared synthetic scenarios with no actuator commands. Full details: [POSTHOC_REANALYSIS_REPORT.md](POSTHOC_REANALYSIS_REPORT.md). This is post-hoc reanalysis, not new confirmatory or independent replication.


## Historical CI verification of research code — 2026-12-30

**CI-tested source head:** `642d2b22c8a03da8b7390173b395a6d20d34ac81` on `research/three-volume-parallel-plan-20261228`.  
**Current documentation-only branch head:** `cac943b6e199012009cb142f83e3099a35c2ece8` (subsequent changes are limited to manuscripts, status registers and evidence links).  
**GitHub Actions:** [Coconut Research CI run 52801095714](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52801095714) — success.  
**Tests:** 24/24 standard-library tool tests and 110/110 three-volume regression tests; **134/134 passed**.  
**Integrated steps:** synthetic metadata/split audit, 800-scene rendering audit, V1/V2/V3 benchmark campaigns, dynamic-retreat and compound-fault campaigns; [artifact 18262511435](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52801095714/artifacts/18262511435) uploaded.  

This verifies the configured software paths and synthetic simulator campaigns on the branch head. It does not establish independent reproduction, field validity, physical safety, product readiness or journal acceptance. All three papers remain **NO-GO for submission**.


## Latest integrated rerun and evidence lock — 2026-12-31

**Tested source commit:** `0c7dd505fb6a7ac3f5e90d6782855ea86c175853` on `research/three-volume-parallel-plan-20261228`.  
**CI:** [Coconut Research CI run 52820934589](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52820934589) — success.  
**Tests:** 24/24 standard-library + 116/116 three-volume = **140/140 passed**.  
**PR workflows:** 12/12 succeeded.  
**Artifact:** [18270791114](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52820934589/artifacts/18270791114), SHA-256 `a6563617092098646e0dbe01a428caed2c168e630690640c17061267d3a22b22`.  
**Fresh seed:** 20261231 (dynamic retreat 902). Shared audit 5,000 records / 1,000 families; render audit 800/800 passed.

### Current scientific results

| Volume | Latest result | Remaining failure / boundary |
|---|---|---|
| V1 | 300 families / 1,500 scenes; 43 test families. RGB moments macro-F1 0.575 (0.494–0.658); known coverage 0.820; unknown rejection 0.628; false acceptance 0.372. | OOD false acceptance and illumination sensitivity remain; oracle instance-mask ROI and simulator appearance labels remain. |
| V2 nominal | Precision 0.266 (0.235–0.299), recall 0.875, F1 0.408 (0.370–0.448), mean error 0.152 m; 135 false proposals. | Raw z-axis marginal coverage 0.020; calibrated marginal coverage is not joint 3D calibration. |
| V2 stress | Precision 0.152 (0.128–0.173), recall 0.893, F1 0.259 (0.223–0.291), mean error 0.152 m; 280 false proposals. | Raw z-axis coverage 0; product-specific reachability remains UNKNOWN. |
| V3 planner | Static A* collisions 74/200 (0.370; family CI 0.335–0.405); time-expanded wait/no-wait 0/200 under exact future occupancy. | Oracle future occupancy; discrete grid only. |
| V3 grid/fault | Grid 120 scenarios: 48/48 faults detected, zero collisions/false-safe. Fault log 140 scenarios: 122/122 faults detected, recovery 14/18. | Synthetic event definitions; four recovery attempts unsuccessful. |
| V3 retreat | 500 scenarios: 252 sampled-verified retreats, 248 STOP_HOLD, 173 reference-collision scenarios, 75 conservative stops, zero false-safe. | Generic DH arm; 50-subdivision sampled reference, not continuous-time proof. |
| V3 compound fault | 500 scenarios / 1,400 fault events; STOP_HOLD 500/500; zero false-safe; no actuator commands. | Synthetic supervisor state-vector only; not physical fault response. |

The full numerical record, calibration values, confidence bounds and code corrections are in [INTEGRATED_RERUN_REPORT_2026-12-31.md](INTEGRATED_RERUN_REPORT_2026-12-31.md). Software/simulator verification is PASS; scientific validation and journal submission remain **HOLD / NO-GO**. Independent clean-checkout reproduction, real-orchard/physical validation, complete product geometry, literature/provenance audit and author/journal declarations remain open.
