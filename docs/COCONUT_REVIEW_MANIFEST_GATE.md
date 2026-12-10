# Coconut review manifest and training gate

This stage follows the read-only ZIP audit. It records the human evidence needed before a dataset can be considered for Founder review.

## Files

- `templates/coconut_review_manifest.csv`: header-only template. Add one row per image only after actual review.
- `tools/validate_coconut_review_manifest.py`: local, standard-library fail-closed checker.
- `tests/test_validate_coconut_review_manifest.py`: unit tests for empty, complete, group-leakage and duplicate-hash cases.

## Required review evidence

Each row records the relative image path, SHA-256, one of the four visible classes (Young Green, Mature Green, Yellow, Brown), orchard/tree/capture-session group, split, visual and label review, commercial-training and derivative rights, attribution, source reference, reviewer and ISO review date.

Use only `train`, `validation`, or `test` as split values. Keep every group entirely within one split. The validator rejects missing declarations, unrecognized labels/splits, malformed hashes, duplicate paths/hashes, invalid dates and group leakage. Every rights/review declaration must be explicitly `YES`; do not use YES unless supporting evidence has been checked.

## Run locally

```powershell
python tools/validate_coconut_review_manifest.py templates/coconut_review_manifest.csv --output reports/coconut-review-gate.json
```

The untouched template correctly fails because it contains no reviewed records. A clean manifest becomes only `candidate_ready_for_founder_approval=true`. The checker always leaves `founder_approval_recorded=false`, `training_approved=false`, and `training_ready=false`. It does not verify licences, inspect image pixels, certify reviewers, or authorize training.

## Status boundary

**IMPLEMENTED:** review schema, fail-closed validation logic, leakage and duplicate checks, empty template, test cases.  
**NOT YET VERIFIED:** tests have not been run in this repository environment; no dataset images have been reviewed; no rights or labels have been approved; no model training has been authorized or run.
