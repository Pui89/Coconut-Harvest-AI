# P01 Coconut Annotation Batch & QA Starter Kit — Wave 38

Status: IMPLEMENTED as schema, local validator and tests; no orchard capture or annotation performed.
Extends Wave 23 capture workflow/rubric and Wave 37 first-party capture plan.
Scope is P01 biological maturity annotation quality and split integrity; no new research topic.

## Workflow
1. Capture only after existing session gates and explicit session approval pass.
2. Preserve original media outside Git. Use stable fruit ID and separate view ID; all views of one fruit/tree group stay linked.
3. Store each expert annotation as a separate row. Two qualified experts annotate independently, blind to each other.
4. Disagreement requires a third independent adjudicator. Unresolved cases remain UNSURE or DISPUTED.
5. Run the standard-library validator locally; then have qualified reviewers inspect rights, origin, privacy and biological evidence.
6. Assign train/validation/test by orchard/tree/visit split_group_id before model development. Related views/crops cannot cross splits.
7. Export for training only after all human rights, privacy, ground-truth and approval gates pass.

## Files
- data/COCONUT_P01_ANNOTATION_BATCH_W38_TEMPLATE.csv
- tools/validate_coconut_p01_annotation_batch.py
- tools/tests/test_validate_coconut_p01_annotation_batch.py
- docs/COCONUT_P01_ANNOTATION_QA_WAVE38.md

## Validator limitations
Checks required fields, controlled labels/splits, confidence bounds, duplicate keys, reviewer independence, adjudication metadata and split-group leakage. It does not certify rights, consent, privacy, device origin, expert qualifications, biological truth, image quality or training readiness. PASS means only programmed CSV checks passed.

## No-go
Colour alone is not biological maturity ground truth. Model prelabels require human verification. Raw media and personal/orchard identifying data are not committed. No downloads, training, inference, Actions, purchases, paid services, field capture or deployment occurred in this wave.
