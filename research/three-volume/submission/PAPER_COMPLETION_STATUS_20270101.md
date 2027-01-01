# PUI89 Paper Completion Status — 2027-01-01

**Repository:** Pui89/Coconut-Harvest-AI  
**Working branch:** research/submission-first-fullpapers-20270101  
**Canonical branch:** research/three-volume-parallel-plan-20261228 (not modified)  
**Status vocabulary:** COMPLETE = content/package deliverable complete within declared scope; CONDITIONAL = draft exists but administrative or evidence conditions remain; BLOCKED = scientific or reproducibility blockers remain; SUBMISSION-READY = all scientific, editorial, journal and author gates passed.

## Six manuscript deliverables

| Track | ID | Markdown | Editable Word | Current status |
|---|---|---|---|---|
| International | C01 | `manuscripts/VOLUME_1_MANUSCRIPT_EN.md` | `submission/C01_INTERNATIONAL_FULL_PAPER.docx` | BLOCKED — synthetic-only, oracle ROI, unknown false acceptance 0.372, high-light macro-F1 0.492, no renderer plates/clean reproduction. |
| Promotion | C01 | `promotion/C01_PROMOTION_MANUSCRIPT_TH.md` | `promotion/C01_PROMOTION_MANUSCRIPT_TH.docx` | CONDITIONAL — copied/adapted from Thai Draft D; actual assigned-duty relevance, applicant contribution, time window and DOA form compliance unknown. |
| International | C02 | `manuscripts/VOLUME_2_MANUSCRIPT_EN.md` | `submission/C02_INTERNATIONAL_FULL_PAPER.docx` | BLOCKED — F1 0.408 nominal / 0.259 stress, false proposals 135 / 280, raw z-axis coverage 0.020 / 0.000, reachability UNKNOWN. |
| Promotion | C02 | `promotion/C02_PROMOTION_MANUSCRIPT_TH.md` | `promotion/C02_PROMOTION_MANUSCRIPT_TH.docx` | CONDITIONAL — same scientific limitations; promotion eligibility and genuine contribution evidence unknown. |
| International | C03 | `manuscripts/VOLUME_3_MANUSCRIPT_EN.md` | `submission/C03_INTERNATIONAL_FULL_PAPER.docx` | BLOCKED — oracle future occupancy, generic two-link arm, sampled collision checking, 4/18 recovery attempts unsuccessful, no physical evidence. |
| Promotion | C03 | `promotion/C03_PROMOTION_MANUSCRIPT_TH.md` | `promotion/C03_PROMOTION_MANUSCRIPT_TH.docx` | CONDITIONAL — same scientific limitations; promotion eligibility and genuine contribution evidence unknown. |

## Word export validation

All six DOCX files were fetched back from the repository and validated at the package level:
- ZIP local-file signatures and central-directory signatures present.
- CRC-32 for each packaged file matched.
- Expected OOXML parts present: content types, root relationships, document, styles, document relationships.
- XML tag nesting balanced in document, styles and content-types parts.

**Limitations:** Markdown tables are flattened into editable text rows rather than native Word tables; figure references are not embedded images; no target-journal template, page layout, bibliography manager fields or final publisher-specific typesetting has been applied. Thus these are editable Word manuscript exports, not final journal-formatted submission files.

## Visual evidence

- Existing statistical SVGs are retained from the 2026-12-31 integrated rerun; they are not new runs.
- New source script `tools/generate_submission_visual_plates.py` is committed. It uses the repository's 3D point-splat renderer, nuisance renderer, depth localizer, covariance propagator, paired planners, hazard schedule generator and retreat campaign.
- The script is **not executed**. No new RGB/depth/mask/GT/trajectory plates are claimed. Local clone was blocked by unavailable GitHub DNS/network access; no GitHub Actions run was started.
- No experiment was rerun in this production pass.

## Reference and journal status

- The 26-DOI first-pass title crosswalk exists in `REFERENCE_AUDIT_LOG.md`.
- Final publisher-record author/volume/article/page/DOI sign-off, sentence-level in-text citation audit, systematic review independent screening and reuse-rights audit remain OPEN.
- Candidate journal screening exists in `submission/LIVE_JOURNAL_SCREENING_20270101.md`; direct Scopus Sources status, exact subject category, current fees, final author guide and journal-specific typesetting remain to be verified before a target is frozen.

## Promotion eligibility status

The official OCSC/DOA gate is in `promotion/PROMOTION_ELIGIBILITY_GATE_20270101.md`. Up to three works may be considered (subject to committee instructions), at least one must relate to the target position, and the work must meet the service-level/time-window, assigned-duty, non-degree-work, contribution-share and certification requirements. Current PUI89 drafts do not prove these conditions. Olarik Surinta is excluded from the Promotion Track. Nuanmanee Phromnil is listed as proposed first author pending confirmation; all other authorship and institutional declarations remain pending.

## Final decision

- International journal papers SUBMISSION-READY: **0/3**.
- Promotion manuscripts eligibility-confirmed: **0/3**.
- Editable Word text exports: **6/6 created and package-validated**.
- Renderer-generated visual plates: **0 sets executed**.
- New experimental results: **none**.

Do not report PASS, publication-ready or promotion-eligible until all gates are evidenced and approved.


## Evidence recovery update — 2027-01-01
Recovered and audited the existing completed CI artifact (ID 18270791114; ZIP SHA-256 `a6563617092098646e0dbe01a428caed2c168e630690640c17061267d3a22b22`). It contains the integrated raw JSON outputs for C01–C03 and a separate 800-scene procedural render-integrity bundle. Added three raw-data-derived SVG result plots and a provenance/limitations audit. This is historical evidence, not a new experiment. The separate 800-scene procedural RGB/depth/mask bundle is not the C01 3D benchmark imagery. C02's raw artifact matcher label/version discrepancy is explicitly recorded. Scientific submission statuses remain unchanged.
