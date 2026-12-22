# CHAI-EXP-001 — Guarded end-effector visual edit

- Baseline: `docs/images/coconut-harvest-realistic-all-stage-concept.svg`
- Output: `docs/images/experiments/CHAI-EXP-001-guarded-end-effector.svg`
- Method: direct SVG vector edit; one target component only.
- Target: harvesting end-effector cutter/capture guard.
- Change: replace exposed open capture fingers with a visually enclosed U-shaped guard shroud and retain a highlighted inner cutting/capture feature.
- Protected: robot base, mast, boom, arm joints, camera, basket, tree, coconuts, labels and composition.
- Status: IMPLEMENTED (visual source edit); RENDER INSPECTION NOT YET PERFORMED; ENGINEERING VALIDATION NOT PERFORMED.
- Limitations: SVG appearance does not establish cutting mechanics, clearances, loads, guarding effectiveness, fruit capture, reach, stability or safety.

## Review gates
- [ ] Render and inspect output
- [ ] Compare non-target regions against baseline
- [ ] Confirm SVG renders in target browsers
- [ ] Review geometry in CAD before any engineering claim

Decision: HOLD pending visual inspection and engineering review.
