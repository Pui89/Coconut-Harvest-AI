# Submission Production Package — 2027-01-01

**Repository:** `Pui89/Coconut-Harvest-AI`  
**Working branch:** `research/submission-first-fullpapers-20270101`  
**Canonical research branch:** `research/three-volume-parallel-plan-20261228` (not modified by this work).  
**Overall status:** three English Draft D manuscripts exist; all three remain **BLOCKED / NO-GO for submission**.

## Per-paper assets created on this branch

| Paper | Evidence index | Supplementary materials | Submission gate/checklist | Highlights + cover letter | Graphical abstract |
|---|---|---|---|---|---|
| C01 | [C01_EVIDENCE_INDEX.md](C01_EVIDENCE_INDEX.md) | [C01_SUPPLEMENTARY_MATERIALS.md](C01_SUPPLEMENTARY_MATERIALS.md) | [C01_SUBMISSION_GATE.md](C01_SUBMISSION_GATE.md) | [C01_HIGHLIGHTS_AND_COVER_LETTER.md](C01_HIGHLIGHTS_AND_COVER_LETTER.md) | [C01_GRAPHICAL_ABSTRACT.svg](C01_GRAPHICAL_ABSTRACT.svg) |
| C02 | [C02_EVIDENCE_INDEX.md](C02_EVIDENCE_INDEX.md) | [C02_SUPPLEMENTARY_MATERIALS.md](C02_SUPPLEMENTARY_MATERIALS.md) | [C02_SUBMISSION_GATE.md](C02_SUBMISSION_GATE.md) | [C02_HIGHLIGHTS_AND_COVER_LETTER.md](C02_HIGHLIGHTS_AND_COVER_LETTER.md) | [C02_GRAPHICAL_ABSTRACT.svg](C02_GRAPHICAL_ABSTRACT.svg) |
| C03 | [C03_EVIDENCE_INDEX.md](C03_EVIDENCE_INDEX.md) | [C03_SUPPLEMENTARY_MATERIALS.md](C03_SUPPLEMENTARY_MATERIALS.md) | [C03_SUBMISSION_GATE.md](C03_SUBMISSION_GATE.md) | [C03_HIGHLIGHTS_AND_COVER_LETTER.md](C03_HIGHLIGHTS_AND_COVER_LETTER.md) | [C03_GRAPHICAL_ABSTRACT.svg](C03_GRAPHICAL_ABSTRACT.svg) |

## Existing English full papers
- [C01 manuscript](../manuscripts/VOLUME_1_MANUSCRIPT_EN.md)
- [C02 manuscript](../manuscripts/VOLUME_2_MANUSCRIPT_EN.md)
- [C03 manuscript](../manuscripts/VOLUME_3_MANUSCRIPT_EN.md)
- [Initial revision log](../SUBMISSION_FIRST_REVISION_LOG_20270101.md)
- [Journal positioning matrix](../JOURNAL_POSITIONING_AND_TARGET_MATRIX.md)
- [First-pass 26-DOI audit](../REFERENCE_AUDIT_LOG.md)
- [Latest integrated rerun report](../INTEGRATED_RERUN_REPORT_2026-12-31.md)

## Consolidated completion status
- [Paper Completion Status — all six manuscripts](PAPER_COMPLETION_STATUS_20270101.md)

## Evidence status and key results

### C01
- 300 families / 1,500 scenes; 43 held-out families.
- Moments macro-F1 0.575 (95% family-cluster interval 0.494–0.658).
- Unknown false acceptance 0.372 (16/43); high-illumination macro-F1 0.492.
- Oracle instance-mask ROI; no real-orchard validation.

### C02
- 180 families; 29 held-out families per condition.
- F1 0.408 nominal and 0.259 stress; false proposals 135 and 280.
- Raw marginal depth-axis 95% coverage 0.020 nominal and 0.000 stress.
- Product-specific reachability UNKNOWN.

### C03
- Static A*: 74/200 dynamic collisions; time-expanded variants 0/200 only with exact oracle future occupancy.
- Generic-arm retreat: 252 accepted / 248 STOP_HOLD; finite dense sampling only.
- Compound-fault supervisor: 500/500 STOP_HOLD after 1,400 synthetic fault events; no actuator commands.
- No physical validation or safety certification.

## Reproducible visual evidence generator
- [Renderer-backed plate generator source](../tools/generate_submission_visual_plates.py)
- [Execution instructions and evidence boundaries](VISUAL_EVIDENCE_GENERATOR.md)

The generator is committed but not executed; no RGB/depth/mask/trajectory plates are claimed as generated yet.

## Editable Word exports — created on this branch
- [C01 English full paper DOCX](C01_INTERNATIONAL_FULL_PAPER.docx)
- [C02 English full paper DOCX](C02_INTERNATIONAL_FULL_PAPER.docx)
- [C03 English full paper DOCX](C03_INTERNATIONAL_FULL_PAPER.docx)

## Promotion Track — separate Thai manuscripts
- [Promotion register](../promotion/README_PROMOTION_TRACK.md)
- [Promotion eligibility gate](../promotion/PROMOTION_ELIGIBILITY_GATE_20270101.md)
- [C01 Thai manuscript](../promotion/C01_PROMOTION_MANUSCRIPT_TH.md) · [DOCX](../promotion/C01_PROMOTION_MANUSCRIPT_TH.docx)
- [C02 Thai manuscript](../promotion/C02_PROMOTION_MANUSCRIPT_TH.md) · [DOCX](../promotion/C02_PROMOTION_MANUSCRIPT_TH.docx)
- [C03 Thai manuscript](../promotion/C03_PROMOTION_MANUSCRIPT_TH.md) · [DOCX](../promotion/C03_PROMOTION_MANUSCRIPT_TH.docx)

## Word export limitations

The six `.docx` files are valid editable Word text exports generated from the current Markdown manuscripts. They preserve manuscript prose, headings and content, but Markdown tables are currently flattened to editable text rows; referenced figures are captions/placeholders rather than embedded experimental plates. These are working editable exports, not final journal-template typesetting. The Word package should be re-typeset and figures/tables inserted after the renderer evidence and target journal are frozen.

## Explicitly not delivered / still blocking
- Editable Word `.docx` exports for all three papers.
- Renderer-produced RGB/depth/mask/GT/trajectory visual evidence plates (the three SVG graphical abstracts are conceptual summaries, not substitutes).
- Raw JSON/JSONL run evidence, split manifests, configs and hashes consolidated as submission supplements.
- Independent clean-checkout reproduction.
- Final line-by-line reference/DOI metadata sign-off and rights audit.
- Direct Scopus Sources verification immediately before submission.
- Journal-specific final typesetting and final cover letters.
- Confirmed author identities/affiliations/contributions/ORCID/declarations and all-author approval.

## Integrity rule
No paper is Submission-Ready. Existing SVG plots and reported results are carried-forward evidence from the 2026-12-31 integrated rerun, not newly executed in this production turn. Historical CI test counts are not represented as a fresh run. No new experiments were run in this production turn.
