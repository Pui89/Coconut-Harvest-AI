# Build a coconut review manifest from an archive audit

This utility connects the read-only ZIP inventory to the human review gate.

## Workflow

1. Manually acquire a dataset through its normal public download process and retain the source-page and licence evidence separately.
2. Run the archive inventory:
   `python tools/inspect_coconut_archive.py path/to/dataset.zip --output reports/coconut-archive-audit.json`
3. Build a review CSV:
   `python tools/build_coconut_review_manifest.py reports/coconut-archive-audit.json --output reports/coconut-review.csv`
4. Review each image and fill in the required human evidence fields. Do not infer a label, orchard/tree/session group, split, rights declaration, attribution, reviewer, or review date.
5. Run the fail-closed review gate:
   `python tools/validate_coconut_review_manifest.py reports/coconut-review.csv --output reports/coconut-review-gate.json`

## Safety and evidence rules

- The builder copies only archive path, SHA-256, byte size, dimensions, and archive audit issues.
- Unsafe paths, duplicate paths, and invalid/missing hashes are skipped and counted in the JSON summary.
- Label, group, split, visual review, label review, commercial training rights, derivative rights, attribution, source reference, reviewer, and review date remain blank.
- Extra inventory columns are retained in the CSV for traceability; the existing validator checks the required review columns.
- A generated CSV is an unreviewed work queue, not a dataset approval.
- No extraction, image modification, annotation, network access, model training, or training authorization occurs.

**Status:** IMPLEMENTED in code; tests are added but have not been run in the repository environment. Actual archive intake and image review remain pending.
