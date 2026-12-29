# Coconut Harvest AI — C01 / C02 Research Specifications v1.0

**Date:** 29 December 2026  
**Status:** Specifications consolidated; deterministic synthetic Auto-GT executed locally. Real-image C01 benchmark and ROS 2/Gazebo runtime remain blocked.

## C01 — Automatic Coconut Appearance-Stage Classification

### Scope and labels
Four project-defined visible appearance categories: `young_green`, `mature_green`, `yellow`, `brown_aging`. `UNKNOWN` is abstention, not a fifth class. These labels do not establish biological maturity, internal quality, cultivar, harvest suitability or harvest readiness.

### Auto-GT contract
For synthetic crops, renderer parameters supply exact palette class, object-mask ROI, illumination gain, channel jitter, background, scene ID, deterministic seed and renderer version. Simulator truth is valid only for the generated appearance parameters. It is not biological ground truth.

For real images, automatic colour/texture/shape/temporal outputs are pseudo-labels, not independent ground truth. Under the current no-human-annotation policy, no independent valid real-image class benchmark is established. Do not report real-image Precision/Recall/F1 against the model's own pseudo-labels.

### Split and metrics
Split by synthetic scene ID before evaluation; keep related variants in one split. Report class counts, per-class Precision/Recall/F1, macro/micro averages, confusion matrix, accuracy counting UNKNOWN as error, UNKNOWN count/rate, seed, thresholds and manifest SHA-256. Confidence/margin are uncalibrated proxies.

### Executed synthetic baseline — 29 Dec 2026
Seed 8901; 80 generated crops/class (320 total); every fifth scene held out (64 synthetic test samples). A deterministic RGB-centroid rule baseline achieved:
- Accuracy (UNKNOWN counted as error): 0.7500
- Macro Precision / Recall / F1: 0.890476 / 0.750000 / 0.786729
- Micro Precision / Recall / F1: 0.872727 / 0.750000 / 0.806723
- UNKNOWN: 9/64 = 0.140625

Per-class Precision / Recall / F1:
- young_green: 0.8000 / 0.5000 / 0.6154
- mature_green: 0.7619 / 1.0000 / 0.8649
- yellow: 1.0000 / 0.5000 / 0.6667
- brown_aging: 1.0000 / 1.0000 / 1.0000

Confusion matrix (rows=simulator truth, columns=prediction):
| Truth | young_green | mature_green | yellow | brown_aging | UNKNOWN |
|---|---:|---:|---:|---:|---:|
| young_green | 8 | 5 | 0 | 0 | 3 |
| mature_green | 0 | 16 | 0 | 0 | 0 |
| yellow | 2 | 0 | 8 | 0 | 6 |
| brown_aging | 0 | 0 | 0 | 16 | 0 |

This modest synthetic result is useful for debugging the renderer/abstention contract only. It is not a trained production model or real-orchard performance. No real-image model training was performed or approved.

## C02 — Occlusion-Aware 3D Coconut/Bunch Localisation

### Research question
Can calibrated sensing and geometry estimate bunch position and occlusion with explicit uncertainty, while keeping image detection separate from verified robot reachability?

### Synthetic ground-truth contract
Each generated scene records deterministic scene ID/seed, timestamp, world frame (x lateral, y depth, z up; metres), bunch XYZ, dimensions/orientation, camera intrinsics/extrinsics, occlusion fraction, depth-valid fraction, sensor-noise sigma, fault state, simulated XYZ estimate and localisation error. Exact simulator object transforms are the geometry GT.

### Fail-safe rules
- A 2D image alone does not establish absolute metric depth without calibration/scale assumptions.
- Detection/localisation is not mechanical reachability. `robot_reachability` remains `NOT_EVALUATED_NO_VERIFIED_ROBOT_WORKSPACE`.
- Depth dropout, stale timestamp or missing calibration withhold the estimated XYZ; downstream status must be HOLD/UNKNOWN.
- No perception result may command a cutter or actuator.

### Executed synthetic scenes — 29 Dec 2026
Generated 120 scenes (seed 8902): 104 nominal, 7 depth-dropout, 5 stale-timestamp and 4 calibration-missing. Fault scenes have no estimated XYZ. A Gazebo SDF orchard scene and exact static model-pose GT manifest were also prepared and XML-parsed. This validates scene-source structure only; it is not a ROS 2/Gazebo runtime run, camera calibration, real orchard benchmark or physical validation.

## Acceptance gates

| Gate | Status |
|---|---|
| C01/C02 specifications | COMPLETE |
| C01 synthetic Auto-GT and metrics | EXECUTED — synthetic only |
| C01 real-image rights | HOLD — 0/5 metadata-gate passes |
| C01 real-image benchmark | BLOCKED — no independent valid truth |
| C02 synthetic geometry Auto-GT | EXECUTED — 120 scenes |
| C02 ROS 2/Gazebo runtime | NOT RUN — runtime unavailable |
| C02 camera calibration / real orchard localisation | NOT STARTED |
| Robot workspace/reachability | BLOCKED — no validated kinematics/stability model |
