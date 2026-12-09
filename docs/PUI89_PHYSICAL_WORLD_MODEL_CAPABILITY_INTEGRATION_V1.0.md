# Coconut Harvest AI — Physical World Model Capability Integration v1.0

**Status:** DOCUMENTED / SPECIFIED; NOT MODEL IMPLEMENTATION OR VALIDATION.

## Shared AI Core
Reusable Shared AI Core services: CORE-061 Sensor Self-Diagnostics; CORE-062 Uncertainty Intelligence; CORE-063 Out-of-Distribution Detection; CORE-064 Temporal Memory; CORE-065 Physics-Aware Reasoning; CORE-066 Predictive Failure Intelligence; CORE-067 Active Perception; CORE-068 Cross-Sensor Consistency; CORE-069 Environmental Adaptation; CORE-070 Evidence-Based Explainability; CORE-071 Data and Model Drift Detection; CORE-072 Model Lifecycle Intelligence.

## Product-specific capabilities
COC-061 Bunch Yield Estimation — visible bunch/fruit count and yield bands with uncertainty; no cultivar or DNA inference.
- COC-062 Cut-Point Intelligence — candidate bunch cut-region localization for human review; no cut command.
- COC-063 Reachability Prediction — boom-arm reach and collision-clearance estimate; no arm actuation.
- COC-064 Drop-Zone Safety Intelligence — detect people, animals and obstacles; human-confirmed hold.

## Existing Q1 topic and model routing
- `C01` → `pui89-c01-coconut_maturity_classification-v1` (existing model design; not trained)
- `C02` → `pui89-c02-fruit_detection_range_3d_localization-v1` (existing model design; not trained)

## Product-specific safety boundary
Human-reviewed cutting; ground-based boom arm; no climbing or autonomous cutting.

## Test and data gates
Four synthetic contract fixtures per applicable assignment: nominal evidence; low-confidence abstention; degraded sensor/OOD HOLD; unapproved-rights HOLD. These are schema/policy fixtures only, not model performance tests.

Commercial-use-only; non-China origin/control only. Unknown rights/provenance = HOLD; China origin/control = REJECT. No pretrained weights, paid compute, Kaggle, unapproved downloads, physical actuation or unapproved camera activation. Real training requires exact-file rights, provenance, privacy/consent, annotation QA, group-disjoint splits and explicit experiment approval.

## Status
DOCUMENTED: integration mapping. IMPLEMENTED: documentation only. TESTED: no product model test claimed. NOT YET VERIFIED: algorithms, weights, real-data training, performance, field validation and hardware integration.
