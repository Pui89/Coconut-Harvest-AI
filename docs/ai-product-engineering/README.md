# PUI89 AI-Assisted Product Engineering Workflow

**Status:** DOCUMENTED / IMPLEMENTATION BRANCH  
**Scope:** Visual concept iteration and controlled handoff to CAD; not engineering approval.

## Workflow
1. Select and freeze a baseline image.
2. Identify one visible target component.
3. Edit only that component; protect all non-target regions.
4. Compare baseline and output at matched crop/view.
5. Record visual findings and failures.
6. Reconstruct approved geometry in CAD before dimensional or mechanical claims.
7. Validate interfaces, loads, clearances, stability, safety and manufacturability with appropriate evidence.

## Coconut Harvest AI pilot
Candidate baseline: `docs/images/coconut-harvest-realistic-all-stage-concept.svg`.

This is a concept illustration. Its depicted tracked base, articulated/telescopic arm and collection basket are not to scale and do not demonstrate reach, stability, cutting, capture or field capability. The baseline is a candidate pending founder visual confirmation.

## Pilot experiments
See [PILOT_PLAN.md](PILOT_PLAN.md). Run one edit per experiment:
- harvesting end-effector / head;
- boom joint housing;
- collection basket geometry;
- visible chassis/track guard appearance;
- sensor housing/placement, only if visible in the chosen baseline.

Do not invent hidden mechanisms or change overall architecture during a single-component edit.

## Evidence labels
- DOCUMENTED: requirements and workflow written.
- IMPLEMENTED: an artifact or code has actually been created.
- TESTED: an experiment has actually been run and recorded.
- VALIDATED: acceptance criteria have been met with adequate independent evidence.

A generated image is not a CAD model, manufacturing drawing, dimensional proof, safety assessment or physical validation.

## Tool and access status
Google Flow / Nano Banana availability and account access: NOT VERIFIED in this workflow.
Image-edit experiments: NOT YET TESTED.
CAD reconstruction and engineering validation: NOT YET IMPLEMENTED / NOT YET TESTED.
No paid API, subscription, hosted GPU or deployment is authorized by this document.
