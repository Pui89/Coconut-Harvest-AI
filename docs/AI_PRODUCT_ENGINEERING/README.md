# AI-Assisted Product Engineering Pilot

Status: DOCUMENTED / image experiments NOT YET TESTED.

Purpose: provide a traceable workflow from product concept image to engineering-reviewable design.

Sequence: Generate → Selectively Edit → Inspect → Reconstruct in CAD → Validate → Approve.

## Baseline
The repository baseline is confirmed at `docs/images/coconut-harvest-realistic-all-stage-concept.svg` (1600 × 900 SVG). The published reference is https://pui89.github.io/images/coconut-harvest-realistic-all-stage-concept.svg. The baseline is a concept illustration, not proof of a built or validated machine. Preserve it unchanged; create a separate output for every experiment.

## Design boundaries
- Ground-based articulated boom; tree climbing is out of scope.
- Preserve the current product definition and distinguish concept visuals from verified engineering.
- Do not infer dimensions, load capacity, reach, stability or safe operation from a render.
- Keep baseline and each experiment as separate immutable revisions.
- One target component per experiment.

## Pilot experiments
1. Harvesting-head visual refinement.
2. Boom-joint housing refinement.
3. Protective-cover material appearance.
4. Sensor placement concept.
5. One component relocation.

Each result requires before/after images, prompt, tool/model/version, date, inspection record and limitations.

## Gate labels
PROPOSED → DISCOVERED → SCREENED → APPROVED → IMPLEMENTED → TESTED → VALIDATED. Do not promote a status without evidence.
