# Evidence Input-Gap Audit — Why Remaining Gates Cannot Be Closed from Current Artifacts
**Audit date:** 2 January 2027  
**Artifact:** GitHub Actions artifact 18270791114  
**Artifact ZIP SHA-256:** `a6563617092098646e0dbe01a428caed2c168e630690640c17061267d3a22b22`

This audit distinguishes work that has been completed from work that is technically impossible to verify or improve without source data that is not present in the retained artifact or without external records/equipment.

## 1. Work 01 — primary 3D appearance classifier

The integrated `v1-3d.json` contains 215 held-out prediction rows per ablation. Each row has only:
`ground_truth`, `nearest_distance`, `nuisance`, `ood_threshold_from_validation`, `prediction`, `scene_family_id`, `scene_id`.

The artifact does **not** contain the 3D RGB images, instance masks, feature vectors, training predictions, or validation predictions for this integrated V1 run. The 800 RGB/mask/depth files in `rendered/` belong to the separate 2D toy-render audit, not the 3D V1 benchmark. Therefore:
- a new 3D RGB-only detector/segmenter cannot be trained/evaluated from this artifact;
- alternative feature extractors or image augmentations cannot be rerun;
- validation-only threshold alternatives cannot be reselected from missing validation prediction rows;
- the separate 2D non-oracle baseline cannot be substituted for the primary 3D V1 experiment.

**Required input:** rerunnable 3D renderer and full image/mask/feature export for all family-disjoint train/validation/test scenes, with source/configuration hashes.

## 2. Work 02 — 3D localization and precision improvement

The V2 nominal/stress `scenario_log` rows contain only:
`candidate_count`, `fn`, `fp`, `scene_family_id`, `split`, `targets`, `tp`.
The `targets` field is a count, not a target coordinate list. The artifact has no per-candidate XYZ coordinates, confidence scores, component point clouds, depth images, per-candidate matched/unmatched IDs, or raw sensor frames. The `uncertainty_log` provides aggregate axis-wise coverage, not raw per-target residual vectors.

The robot reference embedded in V2 points to a preliminary base-envelope study V0.1 and explicitly marks boom/joints/tool/actuators, load-bearing stabilizer geometry, mass/CoG/payload/soil model as MISSING; `reachability_computation_permitted=false` and `reachability_status=UNKNOWN`.

Therefore:
- proposal thresholds cannot be tuned on validation without candidate scores;
- one-to-one matching cannot be independently recomputed without candidate/target coordinates;
- joint 3D calibration cannot be computed without per-target residual vectors;
- product reachability cannot be evaluated without frozen product geometry and load/stability inputs.

**Required input:** raw depth frames, candidate-level outputs and confidence, target XYZ truth, match assignments, per-target covariance/residuals, and actual robot geometry/limits/tool/payload/CoG/stabilizer/soil data.

## 3. Work 03 — dynamic planning and recovery

The original V3 planner-comparison `scenario_log` contains only:
`family_variant`, `scenario_id`, `scene_family_id`, static/time-expanded collision booleans and planner statuses, plus wait steps. It does not contain hazard trajectories, sensor observations, future-occupancy sequences, planner state/action traces, or prediction residuals. The dynamic-retreat log contains checked-configuration counts, hazard-pair counts, decision, sampled dense-reference collision boolean and verified flag, but no full robot trajectory or geometry.
The oracle time-expanded campaign's known future occupancy is disclosed in the protocol; the raw time series is not retained in the artifact.

Therefore:
- a matched-information non-oracle predictor cannot be evaluated on the original V3 scenarios from the current artifact;
- continuous swept-volume collision cannot be reconstructed from booleans and counts;
- robot braking/dynamics/latency or human/animal interaction cannot be inferred.

A separate observable constant-velocity grid benchmark was implemented and tested, but it is not a replacement for the original orchard/planner scenario campaign.

**Required input:** per-step observable sensor history, true hazard trajectories (kept separately for evaluation), predicted occupancy outputs, robot pose/trajectory/joint states, link meshes, actuator dynamics, braking and latency data, and human/animal exclusion scenarios.

## 4. Promotion dossier — personal and official evidence

No applicant personnel record, appointment order, current/target position, job family/group, assigned job description, performance evaluation, contribution certification, coauthor consent, supervisor signature, agency data permission, or actual utilization/benefit record is present in the repository. These are not inferable from GitHub commits or AI drafting.

**Required input:** applicant/HR and authorized supervisor/agency records, completed official forms, verified contributor statements, and documentary benefit/use evidence.

## 5. What has been completed despite these gaps

- Existing CI artifact and all relevant source/test provenance were inspected.
- Point metrics and stored family-cluster intervals were independently recomputed from available raw outputs.
- Separate non-oracle 2D segmentation, illustrative reference-arm and observable dynamic-hazard benchmarks were implemented as explicitly bounded supplementary studies.
- English translations, protocols, DOA summaries, public-safe synopses, reference register and dossier framework were prepared.
- Two supplemental benchmark unit tests are executed by the promotion branch's automated verification workflow.

## 6. Closure decision

The remaining items above are **not silently open due to neglect**; they require the specifically enumerated missing data, frozen engineering inputs, external authority, or physical measurements. No additional threshold tuning, model-performance claim, product reachability, safety claim, applicant contribution or official eligibility can be responsibly asserted without them.
