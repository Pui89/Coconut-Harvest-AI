# Three-Volume Literature and Novelty Gap Register

**Review date:** 2026-12-29  
**Purpose:** identify direct competing work, narrow defensible research questions, and prevent unsupported novelty claims.  
**Use restriction:** references are for literature analysis only. No external dataset, model weights, assets, code, hardware or cloud dependency is imported by this project. Current synthetic-only/no-human-annotation and no-China-origin dependency policies remain in force.

## Executive assessment

| Volume | Direct competition / recent state | Current novelty risk | What would be defensible if implemented and measured |
|---|---|---|---|
| 1 | Agricultural synthetic-data pipelines now include procedural 3D and photorealistic renderers, real/synthetic benchmark comparisons, and large rendered crop datasets. | **Very high.** A 2D palette renderer, automatic labels, or calibration metrics alone are not novel. Synthetic-only without independent biological labels cannot claim maturity or field transfer. | A coconut-specific, non-trivial 3D appearance simulator with a formally specified label ontology, family-disjoint synthetic-domain benchmark, OOD handling and calibration under controlled nuisance factors. This is a simulator-domain contribution only. |
| 2 | Direct coconut multi-target canopy segmentation and picking-point localization has been reported; orchard RGB-D point-cloud mapping, URDF manipulator simulation, Bi-RRT, and reachability/inverse-reachability maps are established. | **Very high.** Generic RGB-D, DH kinematics, collision checking, coconut detection or picking-point estimation are not novel by themselves. | A reproducible deterministic 3D scene/coordinate truth contract plus non-oracle depth localization and robot-specific feasibility with explicit UNKNOWN and independent false-safe evaluation. Requires an actual named robot model; generic DH fixtures do not suffice. |
| 3 | Orchard collision-free planning, risk-aware path planning, dynamic planning reviews, and agricultural machinery safety standards already exist. | **High.** A* grid planner, fault injection, STOP/HOLD or generic state machine are not novel alone. | A frozen, family-separated synthetic hazard/fault benchmark linking fail-closed decisions, dynamic occupancy, independently verified retreat, and false-safe accounting. It remains simulation-only and is not a safety assurance case or certification. |

## Volume 1 — synthetic coconut appearance

### Relevant work
1. Moonen et al. (2026), *AgriEngineering*, 8(10), 414. Multi-task synthetic agricultural benchmark across apple detection, potato–stone classification and carrot-crack detection; compares synthetic-only, limited-real and mixed data and documents a synthetic-to-real gap. DOI: https://doi.org/10.3390/agriengineering8100414
2. Hueller, Vecchio & Antonelli (2026), *Smart Agricultural Technology*, 15, 102605. Procedural Blender/Unreal synthetic apple datasets with progressively refined scene composition and annotation geometry; evaluates cross-domain behavior and mixed-data strategy. DOI: https://doi.org/10.1016/j.atech.2026.102605
3. Schieber et al. (2024), *Computer Vision and Image Understanding*, 240, 103907. Systematic review of synthetic data generation and factors such as scene diversity and texture.

### Implications
- Deterministic labels are necessary but not sufficient; rendering fidelity, nuisance diversity, label semantics and task-aligned evaluation matter.
- Existing recent studies use real test images and/or manual labels. This project does not, by policy. State the trade-off plainly and do not claim sim-to-real transfer.
- Current 64×64 orthographic palette renderer is a pipeline integrity fixture. The perfect score is evidence the task is trivial under that renderer, not a positive scientific result.
- The four classes must remain operational visible-appearance codes, not biological maturity classes.
- Before any confirmatory experiment, build coconut-specific 3D morphology/material variation and test metadata-only leakage, palette shortcut, family split and unknown/OOD controls.

## Volume 2 — coconut 3D localization and robot-specific reachability

### Relevant work
1. Fu et al. (2026), *Computers and Electronics in Agriculture*, 243, 111429. Direct coconut canopy multi-target dataset and segmentation for clusters, stalks and leaves; geometric picking-point localization. DOI: https://doi.org/10.1016/j.compag.2026.111429
2. Liu et al. (2024), *Sensors*, 24(24), 8113. RGB-D point-cloud obstacle geometry, URDF 6-DoF orchard manipulator and Bi-RRT planning in an artificial orchard. DOI: https://doi.org/10.3390/s24248113
3. Han et al. (2025), *AgriEngineering*, 7(12), 417. Reachability and inverse-reachability maps for fruit harvesting robots. DOI: https://doi.org/10.3390/agriengineering7120417
4. Ma et al. (2024), *Computers and Electronics in Agriculture*, 227, 109567. Multi-objective fruit-harvesting manipulator motion planning using an improved BIT* method. DOI: https://doi.org/10.1016/j.compag.2024.109567

### Implications
- Do not claim first coconut detection, first picking-point localization, first RGB-D orchard obstacle map or first collision-free orchard manipulator planning.
- The direct coconut study uses human-annotated imagery; do not reuse its dataset/annotations under the project's current constraints. It is a competitor to cite, not an allowed dependency.
- A simulator coordinate contract only becomes a contribution when paired with a credible 3D scene graph, explicit camera model, non-oracle estimator, robot-specific geometry, uncertainty analysis and false-safe test.
- A generic DH arm is a test fixture. Until the product robot's link dimensions, tool, base, stabilizer, joint limits and payload constraints are specified, reachability output must be UNKNOWN.

## Volume 3 — safety-aware planning and recovery

### Relevant work and standards
1. Liu et al. (2024), *Sensors*, 24(24), 8113. RGB-D-based 3D obstacle reconstruction and Bi-RRT collision-free orchard manipulator planning. DOI: https://doi.org/10.3390/s24248113
2. Ma et al. (2024), *Computers and Electronics in Agriculture*, 227, 109567. Multi-objective motion planning for harvesting manipulators. DOI: https://doi.org/10.1016/j.compag.2024.109567
3. Song et al. (2026), *Computers and Electronics in Agriculture*, 251, 112015. Risk-aware orchard path planning (citation metadata must be rechecked before submission).
4. Wu, Tian & Ma (2026), *Agronomy*, 16(19), 1915. Review of harvesting manipulator structures and motion planning; identifies gaps in constrained trajectories, online replanning, learning-based planning and multi-arm field validation. DOI: https://doi.org/10.3390/agronomy16191915
5. ISO 18497-1:2024 through ISO 18497-4:2024. Agricultural machinery with partially automated, semi-autonomous and autonomous functions: machine design, obstacle protection, autonomous operating zones, and verification/validation principles. Official series pages: https://www.iso.org/standard/82684.html ; https://www.iso.org/standard/82686.html ; https://www.iso.org/standard/82687.html ; https://www.iso.org/standard/82688.html

### Implications
- Basic A*, fail-closed input checking, STOP/HOLD, or fault injection are not sufficient novelty.
- A simulator benchmark can assess reproducibility and bounded software behavior, not prove machinery safety or standards compliance.
- The supplied future-occupancy schedule is an oracle; it is not perception or prediction.
- Sampled capsule/sphere trajectory checks are not continuous collision proofs.
- Recovery success requires independent verification and completion; a retreat request or STOP/HOLD count alone is not a recovery metric.
- Future work must separate scenario-level hazard response, planner quality, supervisor intervention, and independent retreat feasibility.

## Cross-volume novelty firewall

- Shared deterministic metadata, seed policy, hashes, provenance and family split infrastructure are common methods, not three separate novelty claims.
- Volume 1 owns appearance ontology/classification/calibration.
- Volume 2 owns 3D target coordinates, sensor uncertainty and robot-specific reachability.
- Volume 3 owns hazard planning, safety-state transitions and recovery.
- Avoid reusing the same primary endpoint or same experiment as the headline contribution of multiple papers.
- Every novelty statement must be phrased as a hypothesis until a systematic search and comparative experiment establish it.

## Bibliographic and review limitations

This is a focused update, not a completed systematic review. It does not claim exhaustive coverage of Scopus, Web of Science, IEEE Xplore, CAB Abstracts or all regional literature. Search dates, exact search strings, inclusion/exclusion decisions, citation chaining, author affiliations and complete metadata must be retained before journal submission. Verify every DOI and final citation style against the publisher record. Do not use article-level quartile claims without checking the target journal, subject category, indexing database and ranking year.

## Immediate scientific priorities

1. Volume 1: replace palette shortcut with coconut-specific 3D geometry/materials; freeze family-level split; run baselines and calibration/unknown stress tests.
2. Volume 2: define full orchard coordinate truth; implement non-oracle depth-only localization and noise/correlation stress; obtain the actual robot model; keep UNKNOWN on missing geometry.
3. Volume 3: add deterministic 3D dynamic hazards; compare static and time-aware baselines; verify retreat independently; assess collision checking conservatism.
4. All volumes: produce content-addressed raw bundles, family-cluster intervals, leakage audit, clean-checkout reproduction and machine-generated figures/tables.


## Publisher-record DOI verification update — 2026-12-29

The following records were checked against publisher-hosted article pages during this review update. These checks confirm the bibliographic identity/DOI and relevance; they do not constitute an exhaustive systematic review.

| Volume | Publisher-record citation | DOI and publisher metadata verified | Consequence for novelty |
|---|---|---|---|
| 2 | Fu et al. (2026), “Multi-target recognition and picking point location for intelligent coconut picking,” *Computers and Electronics in Agriculture*, 243, article 111429; published 1 March 2026. | https://doi.org/10.1016/j.compag.2026.111429 | Direct coconut canopy multi-target segmentation and picking-point location already exist. This project must not claim first coconut multi-target recognition or picking-point localization. |
| 2 / cross-volume | Gao et al. (2026), “From visual perception to actionable information for autonomous harvesting robots: A review,” *Computers and Electronics in Agriculture*, article 112552; available online 23 October 2026. | https://doi.org/10.1016/j.compag.2026.112552 | Detection, 3D localization, pose, scene reconstruction and actionability/uncertainty/recovery gates are already synthesized in recent literature. The proposed contribution must be narrower and experimentally comparative. |
| 3 | Ge et al. (2026), “Morphology-aware model predictive path integral control for agricultural robot navigation,” *Frontiers in Robotics and AI*, 13, published 14 December 2026. | https://doi.org/10.3389/frobt.2026.2033499 | Dynamic occupied geometry, inter-sample clearance bounds, planner comparisons and physical agricultural-platform demonstration already exist. A generic dynamic-hazard planner or sampled collision checker is not a defensible novelty claim. |
| 3 | Sun et al. (2026), “Vision-based early fault diagnosis and self-recovery for strawberry harvesting robots,” *Artificial Intelligence in Agriculture*, available online 2 June 2026. | https://doi.org/10.1016/j.aiia.2026.05.009 | Harvesting-robot fault diagnosis and self-recovery are established. Novelty must lie in a precise, reproducible fail-closed benchmark and independently checked recovery outcome, not generic recovery logic. |

**Search provenance:** targeted DOI/title checks against ScienceDirect and Frontiers publisher records on 2026-12-29. Search was not exhaustive; author metadata, issue pagination, corrections and final citation style still require a full submission-time Crossref/publisher audit.


## Expanded publisher-record literature audit — 2026-12-29

| Volume | Additional directly relevant work | DOI / publisher record | Consequence for positioning |
|---|---|---|---|
| V1 | Ushiroji & Fujinaga (2026), automatic synthetic dataset generation for tomato-harvesting robot vision. | 10.1016/j.atech.2026.101947 | Automatic synthetic agricultural dataset generation is established; novelty cannot rest on synthetic data generation alone. |
| V2 | Bhattacharya et al. (2025), vision-language detection + instance segmentation + DBSCAN, 7.7 mm MAE on 219 apples. | 10.1016/j.atech.2025.101642 | Depth-only proposal baseline must be framed as a stress/failure audit; current 148–159 mm error is far from mature orchard localization results. |
| V2 | Hossain et al. (2026), dual detector + depth-aware back-projection; 93.3% F1 and 86.42 FPS reported. | 10.3390/robotics15020047 | Strong real RGB-D localization exists; do not claim state-of-the-art accuracy. |
| V2 | Hu et al. (2026), calibrated multi-view RGB-D strawberry localization under occlusion; 6.3 mm reported. | 10.1016/j.compag.2025.111221 | Calibration and multi-view fusion are established; current pinhole covariance work is a synthetic diagnostic only. |
| V3 | Fu et al. (2026), Push-or-Avoid orchard harvesting with semantic 3DGS, uncertainty propagation and dynamic action shielding. | 10.3390/agriculture16060670 | Dynamic obstacle-aware harvesting and uncertainty propagation are not novel by themselves. |
| V3 | Zhao et al. (2026), review of manipulator planning under environmental uncertainty and engineering trade-offs. | 10.1016/j.atech.2026.102418 | A basic planner comparison is insufficient novelty; task-level robustness and matched-information evaluation are needed. |
| V3 | ISO 18497-4:2024 verification/validation principles; ISO 18497-2:2024 obstacle-protection principles; Aby et al. (2024) autonomous agricultural machine risk assessment. | ISO 18497-4:2024; ISO 18497-2:2024; 10.13031/jash.15756 | Simulation results are not compliance evidence; verification, validation and machine-specific risk assessment remain separate gates. |

**Updated novelty decision:** V1 is a narrow family-disjoint open-set benchmark hypothesis; V2 is a synthetic depth-localization failure/uncertainty stress evaluation, not a high-accuracy method; V3 is a bounded fail-closed scenario/fault verification protocol, not a new general planner or safety certification. These positions remain hypotheses until the expanded experiments and systematic review are completed.


## Latest 2026 evidence and revised novelty boundaries

New 2026 records narrow the novelty claims: Moonen et al. and Hueller et al. show synthetic agricultural datasets and synthetic-to-real benchmarking; Ushiroji & Fujinaga describe synthetic tomato-harvesting data generation; Fu et al. report multi-target coconut recognition/picking-point localization; Zhao et al. review harvesting-manipulator planning under uncertainty; Wu et al. review 86 harvesting-robot arm/planning studies; Sun et al. report fault diagnosis/self-recovery; Ge et al. report morphology-aware MPPI with a clearance bound and physical indoor analogue. See [SYSTEMATIC_REVIEW_PROTOCOL_AND_EVIDENCE_MAP.md](SYSTEMATIC_REVIEW_PROTOCOL_AND_EVIDENCE_MAP.md).

Consequences: V1 is a bounded family-disjoint synthetic appearance/OOD benchmark, not a first synthetic dataset; V2 must demonstrate non-oracle depth localization, calibrated uncertainty and product-specific reachability; V3 must isolate fail-closed/recovery verification from known-future-occupancy oracle planning and generic A* claims.
