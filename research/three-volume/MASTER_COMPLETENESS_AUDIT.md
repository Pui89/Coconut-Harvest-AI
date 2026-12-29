

## Expanded integrated benchmark evidence — 2026-12-29

**Latest successful run:** [Coconut Research CI #276 / run 52484556852](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52484556852)  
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

All six manuscripts have been repositioned to evidence-bounded titles and now include the expanded results, tables and six SVG figures. The papers remain Draft B / **NOT APPROVED FOR SUBMISSION**: V1 still has weak OOD and illumination sensitivity; V2 precision and depth uncertainty remain inadequate; V3 still lacks product geometry and formal continuous collision proof.


## Literature and novelty repositioning update — 2026-12-29

The six EN/TH manuscripts now include a focused related-work/novelty-positioning subsection and additional DOI-identified literature. Direct implications:
- V1: synthetic agricultural data generation, automatic labels and mixed-domain benchmarking are established. Novelty is narrowed to the coconut appearance-code contract, family-disjoint open-set evaluation and nuisance-stratified synthetic benchmark; no sim-to-real claim.
- V2: high-performing RGB-D orchard localization and multi-view calibration already exist. Current depth-only F1/error are far below those studies and are framed as a synthetic stress/failure and uncertainty-miscalibration audit, not a new high-accuracy method.
- V3: uncertainty-aware obstacle planning, dynamic action shielding and agricultural safety standards already exist. Contribution is narrowed to scenario/fault reproducibility, fail-closed state supervision, explicit false-safe accounting and an independently coded planar FK reference; no safety certification or continuous proof.
The latest DOI records and exact novelty boundaries are in `LITERATURE_NOVELTY_GAP_REGISTER.md`. The search is targeted, not exhaustive; systematic search strings, screening, citation chaining and final Crossref/publisher checks remain required before submission.
