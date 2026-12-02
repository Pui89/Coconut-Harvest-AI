# Coconut Harvest AI — Real-World Closed-Loop AI Validation

Status: **Plan / acceptance contract**. This is not proof that dataset acquisition, a model, a harvesting mechanism, or physical validation has passed.

## End-to-end system

Real image/video + sensor metadata → rights/provenance gate → expert ground truth → perception → maturity/count/harvest-assessment task → human-reviewed recommendation → verification/logging → metrics → validation report.

Each record must include dataset/source/licence, asset ID and SHA-256, scene/session, timestamp, sensor/calibration, cultivar/context when known, viewpoint, distance, lighting, occlusion, annotation/model versions, prediction, uncertainty, expert decision, task result, failure code and metric report.

## Real data and coverage

Capture or source real on-tree coconut images and videos across:
- Four expert-defined maturity classes: Young Green, Mature Green, Yellow, Brown. Maturity must not be inferred from colour alone.
- Multiple sides and viewpoints around the bunch/tree/crown; record actual angular coverage, occlusion, unseen areas and camera FOV. A 360° claim requires evidence around the target, not a panorama alone.
- Intended operating distance: measure performance within 0–20 m; 0–30 m remains a stretch range only if supported by real measurements.
- Bunches with different sizes, fruit counts, cultivars, backgrounds, canopy density, shadows, glare, weather and time of day.
- Visible fruit, partly occluded fruit, overlapping bunches, leaves/branches and difficult negatives.
- Continuous video with timestamps and consistent fruit/bunch IDs where tracking or repeated observation is required.

## Perception and task metrics

| Task | Metrics |
|---|---|
| Bunch / individual coconut detection | AP/mAP, precision, recall, missed bunch/fruit rate by distance/view |
| Four-class maturity | Per-class precision/recall/F1, confusion matrix, expert agreement |
| Visible fruit counting | Count MAE, absolute count error, error by occlusion |
| Range / height / geometry | MAE/RMSE and valid-range rate against calibrated ground truth |
| Video tracking / state changes | HOTA/IDF1 or appropriate score, ID switches, temporal consistency |
| Harvest assessment support | Expert agreement, false-ready and missed-ready rate, abstention quality |

## Validation gates

1. **Rights:** exact source, licence/version, commercial permission, attribution, provenance and privacy checked per asset. Exclude unclear or incompatible assets.
2. **Annotation:** written expert protocol, quality review, disagreements resolved or marked uncertain.
3. **Split:** train/validation/test split by tree, orchard/site and recording session; never split neighbouring video frames across sets.
4. **Baseline:** freeze a test set and compare baseline/candidate on identical data; report class, distance, viewpoint and condition slices.
5. **Video/replay:** test temporal consistency, count stability, latency and failure cases on full sequences.
6. **Integration:** perception outputs connect to maturity/count/task state, human review, logging and safe abstention.
7. **Physical validation:** only with approved prototype and controlled trials; record setup, repeat trials, expert reference and failures.

## Common system metrics

Report end-to-end p50/p95 latency, throughput, memory and compute utilization; power only when measured. Report task completion, recovery and human override where a physical workflow exists. Set acceptance thresholds after pilot baseline and risk review—do not invent pass marks.

## Evidence and release rule

For each capability maintain an evidence card with real examples, rights status, annotation/ground truth, model/version, output, metric, failures, coverage gaps and status. Use **PROPOSED / DATA-READY / IMPLEMENTED / TESTED / VALIDATED** only when supported by linked evidence. Simulation is supplementary, not real-world proof.

No paid services, purchases, installs, downloads or Actions runs without approval. Main remains untouched; this branch is for review.
