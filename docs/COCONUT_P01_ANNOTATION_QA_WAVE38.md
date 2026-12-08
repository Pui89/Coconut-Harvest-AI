# P01 Annotation QA — Wave 38

This starter kit extends the existing Wave 23 capture workflow and expert maturity rubric. It is a local annotation quality-control package, not permission to collect data.

## Before annotation
- Existing session permission, commercial ML rights, derivative rights and device-origin gates must be documented PASS.
- Privacy review, safe capture approval and Founder approval for the specific session must exist.
- Record the exact rubric version and qualified reviewer roles.
- Original asset IDs, SHA-256 and lineage must be present in the local manifest.

## Per fruit
- Use pseudonymous orchard/block/tree/fruit IDs.
- Give each view a unique ID and link it to an immutable parent asset.
- Two qualified experts label independently and blind to each other.
- Record observed evidence; keep unavailable biological measurements missing.
- Colour is an observation, not sufficient biological maturity ground truth.
- Disagreement receives a third independent adjudicator; unresolved samples remain UNSURE or DISPUTED.

## Split and release
- Assign splits by orchard/tree/visit group before model development.
- Run the validator; no group leakage or duplicate annotator/view records.
- Review class balance, missingness, difficult/occluded cases and duplicates.
- Rights/privacy/origin and biological evidence are checked separately by humans.
- Raw media stays outside Git; only blank templates, code and documentation are versioned.

Status: checklist and validator are implemented; no real samples were captured, annotated, approved or validated by this wave.
