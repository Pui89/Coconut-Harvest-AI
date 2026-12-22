# CHAI-EXP-002 — Boom-joint protective housing concept

- Baseline: `docs/images/coconut-harvest-realistic-all-stage-concept.svg`
- Related prior experiment: `docs/AI_PRODUCT_ENGINEERING/experiments/CHAI-EXP-001.md`
- Target: one boom-joint housing only.
- Objective: define a protective outer housing concept that reduces exposed pinch/shear access around the selected joint while preserving the joint's full articulation envelope.
- Proposed visual treatment: segmented two-piece enclosure with a removable service panel, rounded external edges, visible fastener locations, and a contrasting seam that makes the service boundary legible.
- Must preserve: boom centerline, pivot location, arm length, joint axis, adjacent links, cables/hoses, sensors, robot base, tree, fruit, labels and overall composition.
- Must not imply: certified guarding, a specific ingress-protection rating, structural strength, load capacity, weather resistance, service interval or safe operating status.
- Status: PROPOSED / DOCUMENTED. No image edit, CAD model, prototype, or test has been completed for this experiment.

## Required inputs before visual implementation
1. Identify the exact joint and its baseline bounding box from the source SVG.
2. Confirm the articulation range and swept volume from CAD or measured geometry; otherwise mark UNKNOWN.
3. Map cable and hose routing, minimum bend radius, and service access; otherwise mark UNKNOWN.
4. Confirm the guard does not obstruct sensors, inspection points, lubrication or emergency release.

## Acceptance checks
- [ ] Only the selected joint housing changes.
- [ ] Joint axis and adjacent link geometry remain unchanged.
- [ ] No cable, hose, sensor or fastener is hidden without an explicit design decision.
- [ ] Service panel boundary and access direction are clear.
- [ ] Articulation clearance is checked against a CAD swept-volume model.
- [ ] Render is inspected at full resolution and compared with the baseline.
- [ ] Engineering review records pinch-point, impact, ingress, vibration and maintenance risks.

## Decision
HOLD. This is a scoped design brief, not an implemented design. Do not promote to IMPLEMENTED until a separate experiment output exists and has been inspected. Do not promote to TESTED or VALIDATED without recorded test evidence.
