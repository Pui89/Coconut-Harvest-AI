# Visual QA Report — 2027-01-02

## Scope and delivered assets
Three original, editable SVG vector illustrations were created and embedded in the Thai and English versions of all three promotion manuscripts (six manuscript files total).

- S1 — appearance classes, simulator-grounded annotation, input/prediction/ground-truth and error-review workflow.
- S2 — conceptual 3D orchard, target coordinate frame, reference workspace and reachable/unknown/collision classes.
- S3 — static/dynamic route-planning concept, hazard/safety envelopes, protective stop and recovery sequence.

All diagrams visibly state SYNTHETIC / SIMULATED / CONCEPTUAL. They are not field photographs and do not create new experimental evidence.

## Automated verification evidence
The corrected SVG assets and six manuscript integrations were checked on commit `e219bc3fffbb42519b8833d35212aeb98d247801`.

| Check | Result | Evidence |
|---|---|---|
| Python syntax and standard-library tests | PASS | GitHub Actions run 53230544971 |
| Figure manifest / manuscript-reference tests | PASS | Included in the 5-test unittest run; 3 figure-specific tests |
| SVG XML parsing and minimum canvas dimensions | PASS | `test_all_vector_assets_exist_and_parse_as_svg` |
| Supplementary SVG references resolve | PASS | `test_supplementary_vector_references_resolve` |
| PUI89 Pitfall Detector Checks | PASS | GitHub Actions run 53230544995 |
| Three-Layer Security Baseline | PASS | GitHub Actions run 53230544954 |

The Python verification job ran 5 tests and completed successfully. The earlier failed run on commit `03984c90e141c144aed6892997f6894e38c294ce` exposed unescaped ampersands in SVG XML; those were corrected, and the corrected assets passed the subsequent CI run.

## Open acceptance gates
1. PNG exports at 300 DPI or higher are not included. SVG is resolution-independent and editable, but this does not satisfy journals that explicitly require raster PNG delivery.
2. Human visual inspection at single-column and full-page print size, including Thai glyph rendering, has not been performed.
3. Journal-specific figure dimensions, color profile, font embedding and file-format requirements still require confirmation.

## Not claimed
- No field photographs were created or implied.
- No new experiment, measurement, annotation dataset, 3D scan, robot CAD, physical safety validation, or empirical performance evidence was generated.
- Automated XML and reference checks do not certify visual legibility or scientific validity.

## Overall status
**PARTIAL / HOLD — NOT 100% COMPLETE.** Vector illustration creation, bilingual manuscript embedding, manifest, and automated structural checks are complete and passed. PNG 300-DPI export and final human print-layout review remain outstanding.
