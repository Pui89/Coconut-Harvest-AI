# PUI89 AI Task & Model Admission Policy

**Policy date:** 2026-12-11  
**Status:** POLICY SPECIFICATION — submitted as Draft PR; not merged  
**Applies to:** PUI89 Shared AI Core, MOS, PUI89-Research and all six active product repositories  
**Portfolio boundary:** exactly six products and twelve research topics (P01–P12). Shared AI Core is common infrastructure, not a seventh product.

## 1. Purpose and precedence

This standard governs discovery, screening, admission, installation, training, testing, benchmarking and product evaluation of AI tasks, models, weights, code, dependencies, datasets and tools. It expands task coverage without treating a larger model list as an approval list.

Apply this standard together with the existing MOS governance documents, especially:
- China-Origin Data vs Model, Cloud & Hardware Policy Clarification (2026-12-10);
- Dataset Acceptance & Intake Training Gate;
- Model Candidate Registry & Parallel Experiment Readiness — Wave 33;
- Six-Product / Twelve-Topic AI Training Execution Plan;
- product-specific privacy, safety, prototype and field-trial gates.

Where a topic-specific or newer controlling policy is stricter, follow it. This document does not silently repeal or relax existing requirements.

## 2. Mandatory PUI89 conditions

1. **Commercial use only.** Verify the exact commercial-use rights for the code, model architecture implementation, pretrained weights/checkpoints/adapters, dependencies, dataset and individual media assets separately. Confirm ML training/fine-tuning, evaluation, modification, redistribution and product-use permissions as applicable. A public repository, free download, permissive code licence or model-card label alone is insufficient.
2. **China origin/control — category-specific rule.** China-origin data is not automatically prohibited; it may be discovered and considered only through the normal rights, provenance, privacy, quality, zero-cost and Founder-approval gates. China-origin or China-controlled AI models, weights, checkpoints, adapters, hosted model services, PUI89 cloud infrastructure and hardware intended for PUI89 use are prohibited. Unknown model/cloud/hardware origin or control is HOLD. Follow the 2026-12-10 MOS clarification.
3. **No Kaggle.** Do not use Kaggle as a dataset, model, compute or workflow source.
4. **Zero-cost operation.** No paid APIs, subscriptions, hosted inference, cloud GPU, paid cloud services, purchases or paid dataset access. Prefer local/offline, CPU-first workflows and already available resources.
5. **GitHub governance.** Do not enable or run unapproved GitHub Actions. Do not merge, deploy, publish releases or modify protected/main branches without explicit Founder approval. Prepare changes in branches and Draft PRs only.
6. **Data protection.** Preserve source provenance, creator/rightsholder, exact licence/version, source URL, access date, asset hash, consent/privacy review, permitted use and restrictions. Public accessibility is not permission.
7. **Safety and product scope.** AI outputs remain advisory unless a separate safety case and approval explicitly authorize more. Low confidence, out-of-distribution input, stale/missing sensors or conflicting evidence must lead to abstention, safe hold or a documented fallback.
8. **No implied approval.** Inclusion in a task list, model map, Hugging Face search, registry or repository does not authorize download, installation, training, inference, integration, acquisition or deployment.

## 3. Task Registry — portfolio-wide capability taxonomy

The registry may include these task families when relevant; each task must be linked to a specific P01–P12 topic, product requirement, dataset modality, ground truth, baseline and metric. Do not force every task onto every product.

| Group | Task families |
|---|---|
| Vision | Image classification; object detection; instance/semantic segmentation; keypoint/pose estimation; image retrieval; feature extraction; image quality; change detection |
| Video & temporal vision | Video classification; action/event recognition; object tracking; multi-object tracking; temporal localization; optical flow; video summarisation; event detection |
| Spatial & 3D | Monocular/stereo/RGB-D depth; metric range estimation; 3D object detection; point-cloud processing; 3D reconstruction; visual localisation; SLAM; scene geometry; occupancy/traversability mapping |
| Vision-language & documents | Image captioning; visual question answering; image-text retrieval; grounding; open-vocabulary recognition; video understanding; OCR; document understanding; evidence-grounded multimodal reasoning |
| Robotics & physical intelligence | Navigation; localisation; mapping; obstacle avoidance; traversability; grasp/manipulation research; motion planning; collision prediction; trajectory prediction; imitation learning; action recognition; policy learning; state estimation |
| Sensors & time series | Sensor fusion; anomaly detection; forecasting; regression; classification; fault diagnosis; health/freshness checks; remaining-useful-life estimation; event prediction; missing-sensor robustness |
| Audio & language (only where product scope justifies) | Audio/event classification; speech recognition; speech synthesis; text classification; question answering; translation; language generation |

Audio, speech, identity-related or other sensitive modalities must not be added merely because a model supports them. A separate lawful purpose, privacy review and product approval are required.

## 4. P01–P12 task mapping

| Topic | Product | Primary research task scope |
|---|---|---|
| P01 | Coconut Harvest AI | Four-stage coconut maturity perception; expert-grounded classification; uncertainty and orchard generalisation |
| P02 | Coconut Harvest AI | Bunch/fruit detection, spatial localisation, calibrated range/pose and harvest-target decision support |
| P03 | AI HOME | Privacy-preserving, identity-free perception for shared residential common areas |
| P04 | AI HOME | Indoor scene understanding, human-aware navigation, uncertainty and safe-hold decisions |
| P05 | PUI89 Sentinel | Multimodal terrain-state estimation and slip-aware locomotion research |
| P06 | PUI89 Sentinel | Balance-loss prediction, recovery-state assessment and safe inspection support |
| P07 | AI NOMAD | Four-wheel wheel–terrain interaction and mobility-state estimation |
| P08 | AI NOMAD | Outdoor traversability and mobility-failure prediction |
| P09 | PUI89 AI Global SUV | Multimodal temporal road-scene/world-state understanding and predictive hazard intelligence |
| P10 | PUI89 AI Global SUV | Evidence-conditioned, uncertainty-aware road-hazard warning and robustness |
| P11 | AI Step-Through Scooter | Rider-view flood/road-hazard perception and water-depth risk estimation |
| P12 | AI Step-Through Scooter | Action-conditioned two-wheel mobility/world-state prediction using permitted vehicle and road signals |

This mapping is a research scope baseline, not evidence that datasets, models, hardware or experiments are available or approved. Product-specific canonical documents remain authoritative for exact research questions and scope.

## 5. Model Registry — required record for every candidate

Do not register only a model family name. Record:
- exact model name, task, upstream organisation and canonical repository URL;
- immutable commit/tag/revision and architecture/configuration;
- exact checkpoint/weights/adapters identifier, source and SHA-256;
- code licence and weights licence separately, with licence text/version;
- explicit commercial-use and ML training/fine-tuning permission;
- developer, rightsholder, parent/control, country of development and model/weight provenance;
- hosted service/operator and hosting/control facts, if any;
- full direct and transitive dependency inventory, licences and security review;
- remote-code, plugin, telemetry and network behaviour;
- local install/inference path, pinned environment, CPU/RAM/storage requirements and zero-cost evidence;
- task fit, dataset prerequisites, baseline, metrics, known limitations and safety/privacy review;
- evidence links, reviewer, review date and decision.

**Unknown or conflicting evidence is HOLD.** A non-China publisher does not automatically clear model lineage, weights, control, hosted service or dependencies. Do not bulk-download models.

## 6. Dataset & media admission

For each dataset and, where feasible, each asset: verify rightsholder authority, exact source/release, commercial use, commercial AI/ML training and evaluation, copying/preprocessing/derivative rights, publication/redistribution rights where needed, third-party content, annotation rights, privacy/consent, provenance, quality, task fit and leakage risk. Preserve source URL, licence evidence, access date, hashes and parent-to-derivative lineage.

Use a two-stage process:
- **Gate A — discovery/quarantine:** record and isolate leads; no training or product use.
- **Gate B — rights and technical admission:** verify every applicable requirement and obtain required Founder approval before approved intake/training.

China-origin data follows the same rights-first gate and is not rejected solely by country. This does not permit use of prohibited China-origin/controlled models, PUI89 cloud or hardware.

## 7. Admission decisions and lifecycle statuses

**Screening decision:** PASS (all required evidence verified for the defined use); CONDITIONAL/HOLD (evidence incomplete, ambiguous or conflicting); REJECT (prohibited, incompatible or rights denied). PASS is not Founder approval.

**Lifecycle status:** PROPOSED → DISCOVERED → SCREENED → APPROVED FOR SPECIFIC USE → IMPLEMENTED → TRAINED → TESTED → VALIDATED. Use NOT APPLICABLE where justified. Never skip or infer a stage.

- **PROPOSED:** idea or family only.
- **DISCOVERED:** exact candidate/source located.
- **SCREENED:** evidence reviewed and decision recorded.
- **APPROVED:** Founder authorisation for a named purpose/version/data scope.
- **IMPLEMENTED:** integrated code/configuration exists.
- **TRAINED:** a real, reproducible training run and artifacts exist.
- **TESTED:** a dated test was executed and results preserved.
- **VALIDATED:** product-specific acceptance criteria passed with appropriate evidence and review.

A registry entry, configuration, adapter, synthetic test, simulation or successful code import is not proof of trained weights, real-data performance, physical safety or product validation.

## 8. Evaluation and experiment controls

For every experiment freeze the task contract, dataset version and hashes, human-reviewed annotation guide, independent-unit grouped splits, preprocessing, baseline, primary metric, statistical plan, random seeds and compute budget before execution. Keep the final test set sealed until final evaluation. Avoid leakage across adjacent video frames, trees/orchards, sites, routes, riders, vehicles or robot trials.

Record code commit, environment/lockfile, hardware, command, timestamp, operator, resource use, logs, checkpoint hash, raw predictions, metrics, uncertainty, per-condition results, failure cases and limitations. Use CPU-first, sequential execution by default; parallelize only where resources and reproducibility are protected. Synthetic data and simulation are useful for controlled tests but must never be presented as real-world evidence.

## 9. Product-specific safety boundaries

- **Coconut Harvest AI:** ground-based boom/arm concept; no tree climbing. Four maturity classes require expert agronomic ground truth; colour alone is not definitive. AI target selection is separate from the cutting mechanism; physical harvesting requires its own guarded engineering and field-trial approvals.
- **AI HOME:** common-area, privacy-preserving assistance; no face recognition, identity inference, resident profiling, enforcement or private-room surveillance.
- **PUI89 Sentinel:** general all-terrain inspection and safety support; no narcotics/X-ray screening or excluded forensic scope. Robot movement requires independent safety controls and supervised trials.
- **AI NOMAD:** user-directed mobile assistance; no hidden surveillance or remote camera activation. Navigation and following claims require evidence and explicit operating safeguards.
- **PUI89 AI Global SUV:** advisory intelligence only; no AI authority over steering, throttle or braking.
- **AI Step-Through Scooter:** rider advisory only; no AI authority over steering, throttle, propulsion or braking.
- **All products:** no autonomous hazardous physical action based solely on a foundation model or language-model output.

## 10. Current baseline and reporting rule

This policy creates governance and task coverage only. It does not approve any new named model, dataset or asset and does not itself execute downloads, installation, training, inference, benchmarking, hardware work or deployment.

Unless a dated, inspectable artifact proves otherwise, retain the programme baseline:
- fully approved training datasets: **0 established**;
- approved model/weight candidates under this policy: **0 established**;
- annotation pilots: **0 established**;
- new training runs: **0 established**;
- product-specific validation from this change: **0 established**.

Report each item as DOCUMENTED, IMPLEMENTED, TESTED, VALIDATED or NOT YET VERIFIED, with evidence. Do not convert a proposal into a completed result.

---
**PUI89 operating principle: Maximise useful task coverage; admit only evidence-cleared resources; build and prove products without bypassing Founder control, commercial rights, origin restrictions, zero-cost limits, privacy or safety.**
