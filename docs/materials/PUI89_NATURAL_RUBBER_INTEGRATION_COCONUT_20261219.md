# Coconut Harvest AI — Natural Rubber Integration
**Status:** DOCUMENTED / PROPOSED. No material selected, specimen tested or product capability validated.

## Existing research-topic alignment
- **C01 — Coconut appearance-group classification:** rubber contact pads are a mechanical handling interface only. Do not change the four observable appearance groups or use rubber colour/wear as labels.
- **C02 — Occlusion-aware 3D coconut localisation:** compliant gripper geometry may be a measured auxiliary constraint. Preserve calibrated 3D localization as the research output.

## Candidate applications
1. Replaceable compliant natural-rubber contact pads on a future gripper.
2. Vibration-isolating mounts for camera and boom sensors.
3. Protective sleeves for non-cutting contact surfaces.

These are candidates, not approved hardware or a final formulation.

## Required experiments
- Compare rigid reference, single-layer NR and candidate multilayer pads using inert fruit surrogates.
- Measure contact force/pressure, surrogate deformation, pad compression/recovery, camera vibration and localization error.
- Vary pad hardness/stiffness, thickness, preload, temperature and ageing independently.
- Use known fixture geometry and calibrated sensors for ground truth. Synthetic labels must derive from simulator state and deterministic geometry/physics; no human annotation or pseudo-labels.
- Split by specimen batch, surrogate geometry and test session.

## AI and safety boundaries
C01 remains appearance-only; no biological maturity or harvest-readiness claim. C02 remains geometry-supervised localization. No live-tree harvesting, cutting, human-contact or autonomous actuation test is authorized by this document.

## Metrics
Contact pressure/force, peak transmitted acceleration, vibration transmissibility, compression set/recovery, 3D localization MAE/RMSE, calibration, UNKNOWN coverage and CPU latency on named hardware.

## Gates
Literature/patent novelty review → material composition/origin/rights screening → specimen characterization → instrumented surrogate bench tests → synthetic/physical separation → AI baseline → independent validation. No Q1 novelty, safety or performance PASS is claimed.
