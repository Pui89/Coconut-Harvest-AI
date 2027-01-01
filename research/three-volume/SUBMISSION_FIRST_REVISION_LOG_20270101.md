# PUI89 Submission-First Manuscript Revision Log — 2027-01-01

**Working branch:** `research/submission-first-fullpapers-20270101`  
**Canonical source branch:** `research/three-volume-parallel-plan-20261228` (unchanged)  
**Revision scope:** manuscript-first editorial revision of the three existing English Draft D manuscripts.  
**No experiments were rerun.** All numbers below are carried forward from the integrated report dated 2026-12-31 and remain synthetic-pilot evidence.

## Revision actions completed

The Abstract section of each existing English manuscript was replaced with a structured, evidence-bounded abstract. The rest of each Draft D manuscript was retained unchanged.

| Paper | Manuscript | Change |
|---|---|---|
| C01 | `manuscripts/VOLUME_1_MANUSCRIPT_EN.md` | Rewrote abstract to foreground family-disjoint design, validation-only thresholding, held-out performance, unknown false acceptance, illumination sensitivity and oracle ROI. |
| C02 | `manuscripts/VOLUME_2_MANUSCRIPT_EN.md` | Rewrote abstract to distinguish localization from reachability, state matching/noise protocol, false proposals, raw depth-axis coverage and UNKNOWN reachability. |
| C03 | `manuscripts/VOLUME_3_MANUSCRIPT_EN.md` | Rewrote abstract to separate campaign denominators, disclose oracle future occupancy, retain failed recoveries and bound sampled retreat verification. |

## Evidence lock — do not alter without a new traceable run

### C01
- 300 scene families / 1,500 scenes; family-disjoint split 1,095 / 190 / 215.
- 43 held-out test families: 172 known and 43 unknown records.
- RGB-moments macro-F1 0.575 (95% family-cluster interval 0.494–0.658).
- Known coverage 0.820; accepted-known accuracy 0.638.
- Unknown rejection 0.628; false acceptance 0.372 (16/43).
- High-illumination macro-F1 0.492.
- Oracle instance-mask ROI remains; no end-to-end detector evaluation.

### C02
- 180 scene families; 29 held-out test families per condition.
- Nominal precision / recall / F1: 0.266 / 0.875 / 0.408.
- Stress precision / recall / F1: 0.152 / 0.893 / 0.259.
- False proposals: 135 nominal; 280 stress.
- Raw marginal depth-axis 95% coverage: 0.020 nominal; 0.000 stress.
- Corrected intervals are marginal axis-wise, not joint 3D calibration.
- Product-specific reachability remains UNKNOWN.

### C03
- Static A*: 74/200 dynamic collisions (0.370; family-cluster interval 0.335–0.405).
- Time-expanded A*: 0/200 under exact oracle future occupancy (Wilson upper 95% bound 0.0188).
- Fault/recovery campaign: 122/122 injected faults detected; 14/18 recovery attempts succeeded.
- Retreat verifier: 252/500 verified; 248/500 STOP_HOLD; zero false-safe against a finite sampled reference.
- Compound-fault supervisor: STOP_HOLD 500/500 after 1,400 injected events.
- No physical safety, continuous-time collision proof or standards-compliance claim.

## Submission blockers retained

**C01 — BLOCKER:** low-fidelity renderer and oracle ROI; unknown false acceptance 0.372; high-illumination macro-F1 0.492; independent clean-checkout reproduction; systematic literature/reference audit.

**C02 — BLOCKER:** low precision and high false proposals; raw depth-axis uncertainty failure; no joint 3D calibration; robot-specific reachability UNKNOWN; independent clean-checkout reproduction.

**C03 — BLOCKER:** oracle future occupancy in planner comparison; generic two-link robot fixture; sampled rather than continuous/conservatively bounded collision verification; four unsuccessful recoveries; no physical safety evidence.

**Cross-paper — BLOCKER:** final systematic literature search and DOI verification; target-journal current indexing/quartile/scope/fee/author-guide check; author-confirmed names, affiliations, contributions and declarations; provenance/licence/dependency audit; independent reproduction.

## What this revision does not claim

- No new experiment or CI run was performed.
- No new numerical result was generated.
- No reference or DOI was newly certified by this revision.
- No author affiliation, ORCID, funding, ethics approval or contribution was invented.
- The papers are not yet submission-ready.
- DOCX production and journal-template formatting remain outstanding.

## Revision commit trail

- C01 manuscript update: `eb57be1fcae991b6614ed4f758adc8412d3d3f7f`
- C02 manuscript update: `dd47cb75b07eb15993d6e3e4f02314c2fbc72b77`
- C03 manuscript update: `0ce584e0ba2e428571b8078b35bc91b9fa639d51`

**Readiness decision:** editorial abstract revision completed for all three manuscripts; scientific submission gates remain OPEN / NO-GO.


## Additional method corrections and visual-asset audit

A source-to-manuscript cross-check identified stale prospective wording in Draft D. The following were corrected on this branch:

- **C01 §2.3:** now describes the actual seed-20261231 3D point-splat V1 pipeline (pinhole projection, ellipsoid surface samples, z-buffer, trunk/frond proxies, instance masks, and nuisance ranges). It explicitly distinguishes the legacy 2D renderer and states the oracle-ROI boundary.
- **C02 §1.4:** updates the nominal/stress F1 comparison to the current rerun values (0.408 / 0.259) rather than older pilot values.
- **C02 §2.3–2.4:** now describe the executed 96 × 72 pinhole scene, coordinate convention, synthetic fruit/trunk/frond scene, depth-noise/dropout settings, nuisance settings, component proposal parameters, and the limited virtual-sensor model.

### Figure and synthetic-image audit

The repository figure directory contains six SVG statistical plots:
- C01: macro-F1 confidence interval.
- C02: localization precision/recall and uncertainty coverage.
- C03: planner collision rate, retreat outcomes, and compound-fault outcomes.

It does **not** currently contain representative synthetic image plates / RGB-depth-mask-GT examples / 3D hazard-and-trajectory image sets. Those are an IMPORTANT visual deliverable for the three manuscripts and should be generated reproducibly from the existing simulator code, not invented or hand-painted.

### File-format status

The canonical English manuscripts remain Markdown files in the repository. DOCX exports have not been generated in this execution. Journal-template formatting, final reference-by-reference DOI audit, independent clean-checkout reproduction, and author-confirmed declarations remain outstanding.

## Submission production work — 2027-01-01

A per-paper submission-support package was added on the working branch under `research/three-volume/submission/`:
- Three claim-to-evidence indexes (C01–C03).
- Three supplementary-material specifications with missing evidence explicitly marked.
- Three per-paper submission blocker registers and checklists.
- Three highlights and cover-letter drafts with author/journal placeholders.
- Three editable SVG graphical-abstract summaries (conceptual evidence summaries, not renderer-generated experimental image plates).
- Consolidated package index and live journal screening.
- Research README updated with links to the package.

Live SJR 2025 screening observed: CEA Q1, Robotics and Autonomous Systems Q1, Safety Science Q1; Journal of Agricultural Engineering Q2 in selected categories, Advanced Robotics Q2, and PIMechE Part O: Journal of Risk and Reliability Q2. Sage's Part O author instructions state subscription access and no standard submission/publication fees; optional OA is paid. Direct Scopus Sources status and current exact article fees remain to be checked before submission. See `submission/LIVE_JOURNAL_SCREENING_20270101.md`.

**Not completed in this production turn:** DOCX exports; renderer-produced RGB/depth/mask/GT/trajectory plates; raw JSON/JSONL evidence bundles and immutable release hashes; independent clean-checkout reproduction; final line-by-line reference/DOI sign-off; final journal typesetting; and author approvals/declarations. Existing statistical SVG plots and reported metrics are carried forward from the 2026-12-31 integrated rerun; no experiments were rerun. The three graphical-abstract SVGs are authored summaries and must not be presented as raw experimental image evidence.

**Submission decision remains BLOCKED / NO-GO for C01, C02 and C03.**


## Promotion track creation and official eligibility review — 2027-01-01

Three separate Thai Promotion Track manuscript copies were created from the existing Thai Draft D source manuscripts, with Olarik Surinta excluded and author/affiliation/contribution declarations left pending factual confirmation. Editable DOCX exports were generated for all three English international manuscripts and all three Thai promotion manuscripts. These Word files are editable text exports; Markdown tables are rendered as editable text rows, and journal-specific final typesetting/figure embedding is not complete.

The official OCSC March 2026 consolidated handbook and DOA HR forms were checked. The promotion portfolio is limited to up to three works (subject to committee rules), at least one must relate to the position, works must match those nominated at person-assessment stage, be produced at the level one step below and within five years (subject to stated exceptions), not be part of degree/thesis/training, and require truthful contribution proportions and certifications. The OCSC Q&A clarifies that eligible work must result from assigned duties. See `promotion/PROMOTION_ELIGIBILITY_GATE_20270101.md`.

**Promotion eligibility remains CONDITIONAL / BLOCKED:** PUI89 independent activity is not presumed to be assigned DOA work; the applicant's grade/time window, DOA work assignment, contribution share, relevance to target position, official DOA forms, concept proposal and author approvals remain unverified.


## Word exports and visual-generator source — 2027-01-01

Six editable Word text exports were committed: three English International Track manuscripts and three Thai Promotion Track manuscripts. All six DOCX ZIP containers were fetched back from the repository and checked: expected OOXML package parts present, local ZIP entries have matching CRC-32 values, and central-directory signatures are present. These are editable text exports, not final journal typesetting: Markdown tables are flattened into editable text rows and referenced figures are not embedded.

Added `tools/generate_submission_visual_plates.py`, which calls the repository's deterministic 3D renderer, nuisance renderer, depth-only localizer, first-order covariance propagator, paired planners, 3D hazard schedule generator and generic-arm retreat campaign. It emits source-linked PPM/PGM/SVG and JSON/GT evidence with SHA-256 manifest. **The script has not been executed** in this environment; no generated visual plates or fresh experiment results are claimed. Local repository clone failed because GitHub DNS/network access was unavailable; no Actions run was started.

Added OCSC/DOA promotion eligibility gate. The three promotion manuscripts remain conditional drafts and do not establish eligibility as assigned-duty work, within service-level/time-window requirements, or as the applicant's genuine contribution.
