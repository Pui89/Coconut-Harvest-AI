# Coconut Harvest AI — Selective Component Editing Pilot

**Pilot status:** READY FOR BASELINE CONFIRMATION / NOT YET EXECUTED  
**Baseline candidate:** `docs/images/coconut-harvest-realistic-all-stage-concept.svg`  
**Alternative candidate:** `docs/images/coconut-harvest-low-cost-all-stage-concept.svg`

## Objective
Evaluate whether an image-editing workflow can change one visible product component while preserving the rest of the concept image sufficiently for early visual design iteration.

## Baseline controls
- Preserve the original asset and record its Git commit/revision.
- Do not overwrite either candidate SVG.
- Founder confirms which image is the intended baseline before any edit.
- Use a matched view/crop for before-and-after comparison.
- Record tool/model/version and prompt only when actually known.

## Five separate experiments
1. **Harvesting head / end-effector:** revise only the visible tool/head at the end of the arm. Do not imply a proven cutting mechanism.
2. **Boom joint housing:** revise only one visible joint cover. Preserve segment count, arm path and overall reach silhouette.
3. **Collection basket:** revise only the visible basket shape or protective rim. Do not imply verified payload or retention.
4. **Track/chassis appearance:** revise only a visible exterior guard or surface material. Preserve track count, base footprint and visible chassis geometry.
5. **Sensor housing:** revise only a sensor that is visibly present in the confirmed baseline. If no sensor is visible, mark this experiment NOT APPLICABLE rather than inventing one.

## Visual acceptance criteria
- Requested target change is visible.
- Protected non-target regions remain acceptably consistent.
- No unintended components are added or removed.
- Product silhouette and camera view remain consistent where required.
- Output is saved as a new revision; baseline remains unchanged.
- Failures and model artifacts are recorded.

## Engineering boundary
No image result establishes dimensions, material properties, reach, load capacity, stability, collision clearance, cutter safety, field performance or manufacturability. Those require CAD/engineering evidence and, where appropriate, simulation or physical testing.

## Current evidence
- Workflow documents: IMPLEMENTED on this branch.
- Candidate baseline found in repository: DISCOVERED.
- Founder baseline confirmation: PENDING.
- Image edits: NOT YET TESTED.
- CAD reconstruction: NOT YET IMPLEMENTED.
- Engineering validation: NOT YET TESTED.
