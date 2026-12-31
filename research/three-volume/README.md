# งานวิจัยวิศวกรรมมะพร้าวด้วยข้อมูลสังเคราะห์ — โครงการวิจัยสามเล่ม

**สถานะ:** โครงการวิจัย/วิศวกรรมด้าน simulator และ robotics ที่ดำเนินการในขอบเขตของตนเอง

เอกสารสาม volume ในโฟลเดอร์นี้กำหนดงานวิจัยด้านข้อมูลสังเคราะห์ การสร้างค่าความจริงจากแบบจำลอง การระบุตำแหน่งสามมิติ/การประเมินการเข้าถึง และการวางแผนหุ่นยนต์โดยคำนึงถึงความปลอดภัย

## ขอบเขตการวิจัย / Research scope

1. **Volume 1**
   - ไทย: การจำแนกระยะลักษณะปรากฏภายนอกของผลมะพร้าวด้วยข้อมูลภาพสังเคราะห์และการสร้างข้อมูลอ้างอิงความจริงจากแบบจำลองอย่างเป็นระบบ
   - English: *Family-Disjoint Synthetic Benchmarking of Coconut Appearance-State Recognition with Open-Set Abstention*
   - [Protocol ภาษาไทย](VOLUME_1_PROTOCOL_TH.md) · [English protocol](VOLUME_1_PROTOCOL.md)
2. **Volume 2**
   - ไทย: การสร้างข้อมูลอ้างอิงความจริงสามมิติแบบกำหนดแน่นอนเพื่อระบุตำแหน่งทะลายมะพร้าวและประเมินความสามารถในการเข้าถึงของหุ่นยนต์เก็บเกี่ยว
   - English: *Family-Disjoint Stress Evaluation of Depth-Only Coconut-Bunch Localization and Pinhole Uncertainty in Synthetic Orchard Scenes*
   - [Protocol ภาษาไทย](VOLUME_2_PROTOCOL_TH.md) · [English protocol](VOLUME_2_PROTOCOL.md)
3. **Volume 3**
   - ไทย: การวางแผนการเก็บเกี่ยวมะพร้าวด้วยหุ่นยนต์โดยคำนึงถึงความปลอดภัยและการฟื้นคืนการทำงานในสภาพแวดล้อมสวนจำลอง
   - English: *Scenario-Based Fail-Closed Dynamic-Hazard Verification and Recovery Planning for Robotic Coconut Harvesting in Synthetic Orchard Environments*
   - [Protocol ภาษาไทย](VOLUME_3_PROTOCOL_TH.md) · [English protocol](VOLUME_3_PROTOCOL.md)

## ข้อจำกัดและความถูกต้อง

- ข้อมูลจาก simulator เป็นค่าความจริงภายในแบบจำลอง ไม่ใช่ค่าความจริงทางชีววิทยาหรือผลการเกษตรภาคสนาม
- ห้ามสร้างตัวเลขผลทดลองหรือกล่าวอ้างความแม่นยำก่อนมี log ที่ตรวจสอบได้
- ใช้เครื่องมือฟรีและ local-first; ห้ามใช้บริการแบบชำระเงินหรือ Kaggle
- ห้ามใช้ human annotation/manual correction/pseudo-label เป็น ground truth ภายใต้กฎปัจจุบัน
- ตรวจสอบแหล่งที่มา ใบอนุญาต การควบคุม/แหล่งกำเนิด และ SHA-256 ของข้อมูลและ dependency
- ไม่อ้างว่าระบบผ่านการรับรองหรือพร้อมใช้งานจริง

## Manuscripts / ต้นฉบับบทความวิจัย

- [แผนความพร้อมตีพิมพ์และการดำเนินงานคู่ขนาน](PUBLICATION_READINESS_AND_PARALLEL_WORKPLAN.md)
- [ชุดภาพสังเคราะห์ที่สร้างซ้ำได้ C01–C03](synthetic_benchmark_assets/README.md) · [Generator](tools/generate_synthetic_benchmark_assets.py) · [Ground truth](synthetic_benchmark_assets/ground_truth.jsonl) · [SHA-256 manifest](synthetic_benchmark_assets/SHA256SUMS.json)
- [แผนการทดลองแบบลงทะเบียนล่วงหน้าและเกณฑ์ประเมินทั้งสามเล่ม](EXPERIMENT_PREREGISTRATION_AND_EVALUATION_MATRIX.md)
- **Volume 1:** [English manuscript](manuscripts/VOLUME_1_MANUSCRIPT_EN.md) · [ต้นฉบับภาษาไทย](manuscripts/VOLUME_1_MANUSCRIPT_TH.md)
- **Volume 2:** [English manuscript](manuscripts/VOLUME_2_MANUSCRIPT_EN.md) · [ต้นฉบับภาษาไทย](manuscripts/VOLUME_2_MANUSCRIPT_TH.md)
- **Volume 3:** [English manuscript](manuscripts/VOLUME_3_MANUSCRIPT_EN.md) · [ต้นฉบับภาษาไทย](manuscripts/VOLUME_3_MANUSCRIPT_TH.md)

ต้นฉบับภาษาอังกฤษและภาษาไทยทั้งสามเล่มปรับเป็น Full-text Working Draft C ตามผล benchmark ล่าสุดและบันทึกขอบเขตหลักฐานแล้ว งานเอกสารที่ GPT ทำได้จากหลักฐานปัจจุบันปิดแล้ว แต่ทุกเล่มยังเป็น exploratory synthetic research และยังไม่พร้อมส่งวารสาร

- [ทะเบียนปิดงานเอกสารและสถานะการตีพิมพ์ทั้งสามเล่ม](DOCUMENTATION_COMPLETION_REGISTER.md)\n\n## Latest reproducibility verification

- [Reproducibility CI and Statistical Audit](REPRODUCIBILITY_CI_AND_STATISTICAL_AUDIT_20261231.md) — GitHub Actions run 52816427360, 134 tests, integrated C01/C02/C03 campaigns and artifact checksum.

## International journal submission

- [International Journal Submission Gap Register](INTERNATIONAL_JOURNAL_SUBMISSION_GAP_REGISTER.md) — รายการความพร้อมและ blockers แยก C01/C02/C03; สถานะปัจจุบัน NO-GO for submission.

## เอกสารควบคุม

- [ทะเบียนตรวจสอบความครบถ้วนทางเทคนิค](MASTER_COMPLETENESS_AUDIT.md)
- [นโยบายตรวจสอบวารสารและค่าใช้จ่าย](JOURNAL_SCREENING_ZERO_COST_POLICY.md)
- [แผนการทดลอง](EXPERIMENT_EXECUTION_PLAN.md)

## สถานะการตีพิมพ์

บทความทั้งสามเรื่องเป็นเป้าหมายการพัฒนา ไม่ใช่สถานะตีพิมพ์ ต้องตรวจ Q1/Q2/Q3 ตามฐานข้อมูล สาขาวิชา และปีที่จัดอันดับ รวมทั้งค่าใช้จ่ายทุกประเภทก่อนส่ง ไม่มีการรับประกันการตอบรับหรือการตีพิมพ์ฟรี

## CPU-only implementation modules / โมดูลทดลอง

- Volume 1: [2D procedural renderer](tools/render_procedural_scenes.py), [deterministic 3D geometric renderer](tools/coconut_3d_scene.py), [illumination/texture/foreground-occlusion nuisance renderer](tools/render_nuisance.py), [synthetic appearance training/evaluation](tools/train_synthetic_appearance.py), [classification metrics](tools/evaluate_classification.py), [scene-family cluster bootstrap](tools/cluster_bootstrap_metrics.py), [calibration/Brier/ECE and selective-risk metrics](tools/appearance_calibration.py).
- Volume 2: [pinhole RGB-D camera model](tools/rgbd_camera_model.py), [seeded Monte Carlo and joint 3D ellipsoid-coverage evaluator](tools/validate_pose_uncertainty.py), [oracle-mask depth localization](tools/depth_mask_localization.py), [depth-only component localization](tools/depth_component_localization.py), [first-order 3D pose covariance propagation](tools/pose_uncertainty.py), [DH kinematics/IK/collision fixture](tools/robot_kinematics.py), [sampled workspace voxelization](tools/sample_workspace.py), [localization/reachability metrics](tools/evaluate_localization_reachability.py).
- Volume 3: [time-aligned 3D robot-link retreat verifier](tools/dynamic_robot_retreat.py), [500-scenario dynamic retreat pilot](tools/run_dynamic_retreat_campaign.py), [A* grid hazard planner](tools/grid_hazard_planner.py), [time-expanded dynamic-occupancy planner](tools/time_expanded_hazard_planner.py), [sampled swept-volume trajectory checker](tools/swept_volume_verifier.py), [compound-fault campaign](tools/compound_fault_campaign.py), [integrated grid hazard/fault campaign](tools/run_grid_safety_campaign.py), [fault campaign](tools/fault_campaign.py), [safety/recovery metrics](tools/evaluate_safety_recovery.py).
  - [Non-oracle occupancy predictor campaign](tools/run_v3_predicted_occupancy_campaign.py) now includes a separate out-of-family motion sensitivity suite (direction reversal, stop-go, acceleration); implementation only, execution pending.

Volume 1 additionally includes [scene-family cluster bootstrap uncertainty](tools/cluster_bootstrap_metrics.py). The new calibration evaluator reports Brier score, fixed-bin ECE and selective risk/coverage. Volume 2 covariance propagation is a first-order independent-error approximation. Volume 3 trajectory checking samples interpolated configurations and inflates obstacle spheres by a declared margin. All tools are CPU-first and simulation-only. The 2D renderer is not calibrated RGB-D; the DH arm is a generic fixture, not a selected product robot; the A* planner is a 2D grid prototype, not an orchard physics or certified safety system.

## Latest reproducibility evidence

- [Full CPU-only three-volume CI run — 59 tests passed](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52333402010)
- [Machine-readable experiment artifact](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52333402010/artifacts/18065747592)
- Artifact ZIP SHA-256: `675db612de908d522450820ec0ca5d781d8b7e4aac3f02173096161e63938eaf`

## Dependency security

- Core `requirements.txt` raises Transformers to `>=5.25.0` and excludes Pillow pending an upstream fix for CVE-2026-137940.
- Legacy image utilities that import PIL are blocked from the core install until a patched Pillow release passes the security audit.
- See [dependency security status](../../docs/DEPENDENCY_SECURITY_STATUS.md). The updated core manifest passed pip-audit and Bandit in [CI run 52334458036](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52334458036).


## Manuscript revision status — 2026-12-29

- [Experiment preregistration and evaluation matrix](EXPERIMENT_PREREGISTRATION_AND_EVALUATION_MATRIX.md)
- Thai Draft B harmonization commit: `e361ee66bf2ff157d7597d2a3b086cb7c03e8ed2`

The three English and three Thai full-text working manuscripts are Draft B. Thai manuscripts were harmonized in commit `e361ee66bf2ff157d7597d2a3b086cb7c03e8ed2`; methods and discussions now reflect the calibration, pose-uncertainty, dynamic-planning and sampled-trajectory tools and their limitations. Quantitative results remain limited to explicitly identified pilot/smoke campaigns. Final terminology, reference verification and journal styling remain open.

**Submission status: NO-GO.** The repository test suite is not a substitute for scientific benchmark results, novelty validation, complete figures/tables, independent reproduction or author approval.


## 3D simulator implementation — 2026-12-29

A first dependency-free 3D geometric prototype is now available:
- [3D coconut/orchard renderer](tools/coconut_3d_scene.py): ellipsoid coconut surfaces, trunk/frond occlusion proxies, pinhole projection, z-buffer depth, instance masks, object-level simulator truth and SHA-256 output manifest.
- [3D orchard hazard schedule and Cartesian retreat screen](tools/orchard_hazard_3d.py): deterministic moving sphere hazards and fail-closed Cartesian retreat screening. Future occupancy is oracle input; the checker does not model robot links or dynamics.
- [Implementation note and scientific limitations](3D_ENGINE_IMPLEMENTATION_NOTE.md).
- [Literature and novelty gap register](LITERATURE_NOVELTY_GAP_REGISTER.md).

Focused ChatGPT-side regression: 11/11 tests passed for these two modules. This is not repository-wide CI, an independent reproduction, or a confirmatory scientific benchmark. The earlier 2D renderer remains available for historical pipeline checks; the 3D prototype does not yet replace it in the V1 training pipeline. V2 reachability remains UNKNOWN without a dimensioned product robot. V3 remains simulation-only and not a safety assurance case.


### Dynamic 3D retreat pilot — 2026-12-29

The new DH-arm dynamic-hazard verifier has eight focused GPT-side regression tests (8/8 passed in the local Python prototype). A 500-scenario pilot with seed 901 produced 166 dense-reference collision scenarios, 248 sampled-verified retreats, 252 STOP_HOLD decisions, zero false-safe decisions against a 50-subdivision-per-interval dense temporal sampler, and 86 conservative stops. This uses a generic two-link fixture, not the product robot. It is pilot evidence only; clean-checkout reproduction, current-head CI, non-oracle hazard prediction, product robot geometry and physical validation remain outstanding.


## Integrated experiment runners
- Volume 1 3D nuisance-integrated appearance benchmark: [run_v1_3d_benchmark.py](tools/run_v1_3d_benchmark.py)\n- Volume 1 non-oracle RGB-D detector-only five-seed campaign: [run_v1_detector_campaign.py](tools/run_v1_detector_campaign.py)
- Volume 2 correlated-input joint 3D ellipsoid coverage campaign: [run_v2_joint_uncertainty_campaign.py](tools/run_v2_joint_uncertainty_campaign.py)
- Volume 3 non-oracle prediction and OOD motion five-seed campaign: [run_v3_parallel_campaign.py](tools/run_v3_parallel_campaign.py)
- Volume 2 depth-only multi-target noise/dropout benchmark: [run_v2_depth_stress.py](tools/run_v2_depth_stress.py)
- Volume 3 paired dynamic planner comparison: [run_v3_planner_comparison.py](tools/run_v3_planner_comparison.py)
- Execution commands, limits and evidence gates: [EXPERIMENT_EXECUTION_PLAN.md](EXPERIMENT_EXECUTION_PLAN.md)

These runners are implemented but not yet executed as confirmatory experiments. No product robot geometry is available; Volume 2 reachability remains UNKNOWN.


## Latest integrated pilot
The latest integrated V1/V2/V3 pilot is recorded in [Master Completeness Audit](MASTER_COMPLETENESS_AUDIT.md). Reproducibility artifact: [CI run 52481289334](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52481289334), artifact ID `18126574193`. Current results are exploratory only; no paper is approved for submission.
- Compound-fault campaign runner: [run_compound_fault_campaign.py](tools/run_compound_fault_campaign.py)
- Dynamic retreat campaign: [run_dynamic_retreat_campaign.py](tools/run_dynamic_retreat_campaign.py)


## Latest integrated pilot
The latest integrated V1/V2/V3 pilot is recorded in [Master Completeness Audit](MASTER_COMPLETENESS_AUDIT.md). Reproducibility artifact: [CI run 52481289334](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52481289334), artifact ID `18126574193`. Current results are exploratory only; no paper is approved for submission.
- Compound-fault campaign runner: [run_compound_fault_campaign.py](tools/run_compound_fault_campaign.py)
- Dynamic retreat campaign: [run_dynamic_retreat_campaign.py](tools/run_dynamic_retreat_campaign.py)


## Pilot figures
- [Figure 1 — V1 macro-F1 with family-cluster intervals](figures/v1_macro_f1_ci.svg)
- [Figure 2 — V2 localization precision/recall/F1 under stress](figures/v2_localization_precision_recall.svg)
- [Figure 3 — V2 marginal uncertainty coverage before/after validation correction](figures/v2_uncertainty_coverage.svg)
- [Figure 4 — V3 paired planner collision rates](figures/v3_planner_collision_rate.svg)
- [Figure 5 — V3 dynamic retreat outcomes](figures/v3_dynamic_retreat_outcomes.svg)
- [Figure 6 — V3 compound-fault outcomes](figures/v3_compound_fault_outcomes.svg)

Figures are generated from the recorded exploratory CI artifact and are not independent experimental evidence.


## Latest expanded integrated pilot
[Coconut Research CI run 52484556852](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52484556852) passed all steps. Artifact ID `18130110556`, SHA-256 `8a824ce62126227c5671c7ae1cfbf12f6bec0e87eb4cde9ac0a5f01e6bda8afe`. The run covers 300 V1 families, 180 V2 families per condition, 200 paired V3 planner scenarios, 500 dynamic-retreat and 500 compound-fault scenarios. Full results and caveats are in [Master Completeness Audit](MASTER_COMPLETENESS_AUDIT.md).


## Current paper positioning
- V1: family-disjoint synthetic benchmark for coconut appearance-state recognition with open-set abstention.
- V2: family-disjoint stress evaluation of depth-only coconut-bunch localization and pinhole uncertainty.
- V3: scenario-based fail-closed dynamic-hazard verification and recovery planning.
See [Literature and Novelty Gap Register](LITERATURE_NOVELTY_GAP_REGISTER.md). These titles and contributions are deliberately narrower than state-of-the-art or certification claims.


## Current-head evidence lock — 2026-12-29

The latest PR-head research run is [52487767811](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52487767811), with [artifact 18129828513](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52487767811/artifacts/18129828513), SHA-256 `c4a25f6eb7a662ce8ae9bc6051acdd6584481faba34e74dbd96f1c025330d2f3`. The research job passed 24/24 tool tests and 110/110 three-volume tests and completed the integrated evidence-generation steps. All 12 PR checks for the source/documentation commit completed successfully. This is not physical validation or submission approval.


- [First-Pass Reference Audit](REFERENCE_AUDIT_LOG.md) — 26 unique DOI/title matches checked; final metadata and citation mapping still open.


## 2026-12-29 extended research audit

- [Post-hoc synthetic artifact reanalysis](POSTHOC_REANALYSIS_REPORT.md) — 10,000 family-cluster resamples of retained CI outputs; not a new confirmatory experiment.
- [Systematic review protocol and evidence map](SYSTEMATIC_REVIEW_PROTOCOL_AND_EVIDENCE_MAP.md) — reproducible search strings and first-pass map; independent screening and database exports remain open.
- [Journal positioning and target matrix](JOURNAL_POSITIONING_AND_TARGET_MATRIX.md) — scope, SJR 2025 categories and fee routes.
- [Author confirmation and declarations checklist](AUTHOR_CONFIRMATION_AND_DECLARATION_CHECKLIST.md) — author-only details remain pending.

## PUI89 Full Research Article Standard

ใช้มาตรฐานเดียวกันสำหรับบทความวิจัยทั้งสามเล่ม โดยปรับรูปแบบขั้นสุดท้ายตาม Author Guidelines ของวารสารเป้าหมาย

- [PUI89 Full Research Article Standard (FRAS) v1.0](PUI89_FULL_RESEARCH_ARTICLE_STANDARD.md)
- [Three-paper full article completeness audit](THREE_PAPER_FULL_ARTICLE_COMPLETENESS_AUDIT.md)

มาตรฐานครอบคลุม Title, Authors/Affiliations, Abstract, Keywords, Introduction, Literature Review, Research Gap, Objectives/Hypotheses, Materials and Methods, Equipment/Hardware, Computer Environment, Software/Versions, Dataset/Ground Truth, Experimental Design, Evaluation Metrics, Statistical Analysis, Results, Figures/Tables, Discussion, Limitations, Conclusion/Future Work, Declarations, References และ Supplementary Materials

การมีหัวข้อครบไม่เท่ากับมีหลักฐานครบ: ห้ามแต่งผลทดลอง รุ่นเครื่อง/โปรแกรมที่ไม่ได้ใช้ เอกสารอ้างอิง หรือคำประกาศของผู้เขียน สถานะการส่งวารสารยังคง NO-GO จนกว่าจะผ่าน evidence และ journal-specific gates.


## Synthetic scientific illustrations — 2026-12-31

Three editable vector illustrations were added as Figures 7–9, one per paper. They supplement rather than replace the six quantitative plots:
- [Figure 7 — C01 appearance-code and instance-mask schematic](figures/v1_synthetic_scene_and_mask.svg)
- [Figure 8 — C02 depth raster and point-cloud schematic](figures/v2_synthetic_depth_and_pointcloud.svg)
- [Figure 9 — C03 dynamic-hazard and generic-arm schematic](figures/v3_synthetic_hazard_and_arm.svg)
- [Synthetic image figure register](SYNTHETIC_IMAGE_FIGURES_REGISTER_20261231.md)

All three are explicitly illustrative synthetic vector graphics, not raw benchmark frames, empirical observations, field photographs, calibrated sensor captures, or physical safety evidence. Reproduce with `python research/three-volume/tools/generate_synthetic_science_figures.py`.
