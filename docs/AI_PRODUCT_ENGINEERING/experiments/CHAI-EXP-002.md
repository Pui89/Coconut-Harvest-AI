# CHAI-EXP-002 — Boom-joint protective housing concept

- Baseline: `docs/images/coconut-harvest-realistic-all-stage-concept.svg`
- Related prior experiment: `docs/AI_PRODUCT_ENGINEERING/experiments/CHAI-EXP-001.md`
- Target: one boom-joint housing only.
- Objective: define a protective outer housing concept that reduces exposed pinch/shear access around the selected joint while preserving the joint's full articulation envelope.
- Proposed visual treatment: segmented two-piece enclosure with a removable service panel, rounded external edges, visible fastener locations, and a contrasting seam that makes the service boundary legible.
- Must preserve: boom centerline, pivot location, arm length, joint axis, adjacent links, cables/hoses, sensors, robot base, tree, fruit, labels and overall composition.
- Must not imply: certified guarding, a specific ingress-protection rating, structural strength, load capacity, weather resistance, service interval or safe operating status.
- Status: IMPLEMENTED (isolated SVG visual source edit); RENDER INSPECTION NOT YET PERFORMED; CAD / ENGINEERING VALIDATION NOT PERFORMED.
- Output: `docs/images/experiments/CHAI-EXP-002-boom-elbow-housing.svg`.
- Edit scope: added a removable-looking shroud around the elbow pivot at the existing pivot center; original pivot center coordinates and adjacent arm-link path were retained. This is a visual concept only.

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

## Verification record

- Baseline SVG (main): `docs/images/coconut-harvest-realistic-all-stage-concept.svg`
- Baseline blob SHA: `746147db6c200e83bf370993da27f73e06706353` (read-back verified unchanged).
- Output SVG blob SHA: `9d01b80ccbfca372732139f2acc04d1f5637b2ab` (read-back verified).
- Source-level checks: experiment group exists; shroud element is present; pivot center and adjacent arm-link source geometry were retained by the edit.
- Render comparison: NOT YET PERFORMED.
- CAD swept-volume / articulation check: NOT YET PERFORMED.
- Mechanical, guarding, serviceability and safety validation: NOT PERFORMED.

## Decision

**HOLD — source implementation only.** The isolated SVG edit is IMPLEMENTED as a concept-source change. It is not yet visually inspected, CAD-checked, tested or validated. The earlier brief-only wording is superseded by this verification record. Do not describe the housing as certified guarding or claim reduced pinch risk until engineering evidence supports those claims.
