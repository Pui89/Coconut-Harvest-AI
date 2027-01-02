# MASTER EXECUTION AUDIT — Promotion Research Works 01–03
**Audit date:** 2 January 2027  
**Branch baseline inspected:** promotion/coconut-three-manuscripts-20270102  
**Baseline commit at audit start:** 67da5501e977bde283328b18f590a49a81aad995  
**Scope:** exactly the three promotion works. No edits to PUI89-Research Q1 or the separate PSP-C03 journal track.

## 1. Executive result

**Overall status: B/C/D mixed — substantial technical work and Thai working drafts exist, but the package is NOT READY TO SUBMIT and not fully complete.**

This audit implements the current promotion dossier framework and one separate conceptual proposal, and records exact existing CI evidence. It does not fabricate the missing English manuscripts, real-world data, applicant contribution, official authorizations, or HR facts.

## 2. Repository and scope integrity

| Check | Result | Evidence |
|---|---|---|
| Three promotion manuscript files exist | PASS | Three separate Thai manuscript files fetched from branch |
| Three distinct research questions/sections | PASS — structural | Separate Thai manuscript files and topic headings |
| Claim/evidence matrix exists | PASS | CLAIM_TO_EVIDENCE_AND_COMPLETION_MATRIX_20270102.md |
| Official promotion dossier framework exists | PASS | OFFICIAL_PROMOTION_DOSSIER_TH.md |
| Separate conceptual proposal draft exists | PASS — draft only | CONCEPTUAL_PROPOSAL_DOA_WORK_IMPROVEMENT_TH.md |
| PSP-C01/C02 publication withdrawal preserved | PASS — scope control | Promotion README separation notice; publication-plan files unchanged by this promotion dossier work |
| PSP-C03 publication track preserved | PASS — scope control | No PSP-C03 publication-plan changes in this execution |
| PUI89-Research Q1 12 topics | OUT OF SCOPE / NOT MODIFIED | No calls or writes to Pui89/PUI89-Research |

## 3. Existing scientific and software evidence

### 3.1 Exact research CI

The repository's dedicated Coconut Research CI run is:

- Run: https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52820934589
- Tested commit: 0c7dd505fb6a7ac3f5e90d6782855ea86c175853
- Branch at test time: research/three-volume-parallel-plan-20261228
- Workflow: Coconut Research CI
- Job: stdlib-research-tests
- Job conclusion: success
- Steps completed successfully: all three-volume regression suites; shared synthetic metadata generation/split audit; V1 render/evaluate; V2 camera/kinematics smoke fixture; V3 fault campaign; integrated V1/V2/V3 synthetic benchmark campaigns; evidence upload.
- Reported test totals in protocol amendment: 24 standard-library tests + 116 three-volume tests = 140/140.
- Reported 12/12 PR workflow checks succeeded.
- Evidence artifact: 18270791114; ZIP SHA-256 a6563617092098646e0dbe01a428caed2c168e630690640c17061267d3a22b22.

**Important provenance qualification:** the promotion branch descends from the tested commit and has 31 commits after it. The GitHub compare shows the only research-code file changed after the tested commit is research/three-volume/tools/run_v2_depth_stress.py, and its patch changes a description string only; the algorithm/test sources were not changed in the promotion branch. The exact promotion branch has not had the dedicated Coconut Research CI manually dispatched. Therefore record this as strong inherited code/test evidence, not as a new rerun of the current promotion branch.

### 3.2 Current promotion-branch checks

On baseline commit 67da5501e977bde283328b18f590a49a81aad995:
- PUI89 Automated Verification: success. Its actual steps were Python compilation and dependency-free observability smoke test; it did not run the 140 research tests.
- PUI89 Pitfall Detector Checks: success.
- PUI89 Three-Layer Security Baseline: success.

These green checks must not be described as research experiment validation or physical/field validation.

### 3.3 Scientific result interpretation

The currently recorded numerical results remain synthetic/simulation evidence:
- Work 01: macro-F1 0.575; known coverage 0.820; unknown false acceptance 0.372; oracle instance-mask ROI remains.
- Work 02: nominal precision 0.266 / stress precision 0.152; raw depth-axis coverage poor; product-specific robot reachability remains UNKNOWN.
- Work 03: static A* dynamic collision 74/200; time-expanded 0/200 uses known future occupancy; dynamic retreat and fault campaigns are simulated; no physical safety validation.

Preserve all negative results and denominators. Do not retune on the held-out test data.

## 4. Manuscript completeness audit

| Deliverable | Current state | Gate |
|---|---|---|
| Thai Work 01 | 23,383 characters / 202 lines; has abstract, introduction, methods, results, discussion, limitations, conclusion, declarations and references | DRAFT / EVIDENCE-ALIGNED PARTIAL |
| Thai Work 02 | 24,881 characters / 208 lines; has corresponding full research sections | DRAFT / EVIDENCE-ALIGNED PARTIAL |
| Thai Work 03 | 26,440 characters / 220 lines; has corresponding full research sections | DRAFT / EVIDENCE-ALIGNED PARTIAL |
| English Work 01 | Not present in promotion folder | NOT COMPLETED |
| English Work 02 | Not present in promotion folder | NOT COMPLETED |
| English Work 03 | Not present in promotion folder | NOT COMPLETED |
| Full per-claim raw result links in manuscript | Matrix exists; per-claim links to every raw scenario/log not fully audited | HOLD |
| Journal-ready formatting | Not performed; no journal selected for this promotion package | NOT REQUIRED unless separately directed |
| DOA full-report formatting | Framework created; official form-specific transfer not yet performed | HOLD |

The Thai documents are substantial full-length working drafts, but their presence and length alone do not establish completeness or eligibility.

## 5. Citation and literature integrity

The three Thai drafts contain reference lists (8, 11 and 14 entries respectively). During this execution, an independent item-by-item DOI resolution and publisher-metadata audit was not completed. The manuscripts' own note that references were checked is not accepted as sufficient evidence without a retained reference audit log.

**Gate: HOLD.** Required: resolve each DOI/standard URL; compare title, authors, year, journal, volume, issue, pages/article number and publication status against publisher or authoritative registry; retain access date and result; correct or remove only after verification. In particular, future-dated 2026 sources must be checked against actual publication records as of the audit date.

## 6. Promotion-rule mapping

Official public materials reviewed:
- OCSC Circular ว 5/2567 and its assessment guidance for professional/special professional: https://ops.mhesi.go.th/th/personnel-services/personnel-evaluation/item/10455-11-2567
- OPM/MHESI announcement dated 12 September 2025 and associated special-professional forms/guidance: https://ops.mhesi.go.th/th/personnel-services/personnel-evaluation/item/13285-12-2568-2
- DOA Human Resources Division download page: https://www.doa.go.th/human/?page_id=28646
- DOA academic promotion procedure manuals: https://www.doa.go.th/human/?page_id=354

General criteria include no more than three works (or as committee determines), all in same round, at least one related to target position, one separate conceptual proposal, work-date/level and degree/thesis restrictions, contributor proportions and certifications, two-level supervisor certification, and 40/30/30 assessment weighting with 60% minimum in each component and overall. Special-professional work quality standard is "very good". Current DOA internal announcement, exact job family/group, deadline and forms still require confirmation by HR.

**Gate: HOLD.** Applicant's current grade, target position, date eligibility, official job description, group 4–7 applicability, same works at person-assessment stage and personnel record are not present in this repository.

## 7. Quality gates

| Gate | Status | Reason |
|---|---|---|
| G1 Scope integrity | PASS | Exactly three separate promotion works retained; other tracks protected |
| G2 Source integrity | PASS — inherited technical source evidence | Dedicated CI ran source/tests; promotion changes after tested commit are documentation plus one descriptive string change |
| G3 Data integrity | PASS — synthetic metadata audit only | Existing CI performed 5,000-record metadata/split audit and 800 render audit per report; no real field dataset |
| G4 Experiment integrity | PASS — synthetic campaigns only | Dedicated CI completed all V1/V2/V3 campaigns; not physical or field experiments |
| G5 Statistical integrity | HOLD | Need independent raw-output recomputation, full denominator audit, confidence-interval and multiple-comparison review |
| G6 Scientific integrity | HOLD | Novelty, real-world validity and unresolved method limitations need further review |
| G7 Manuscript integrity | HOLD | Three Thai working drafts exist; three English manuscripts absent; DOA-format summaries not fully populated |
| G8 Reference integrity | HOLD | Independent item-by-item DOI/publisher audit not retained |
| G9 Authorship and rights | HOLD | Applicant contribution, coauthor consent, licences, data rights and government-resource use not verified |
| G10 Official promotion compliance | HOLD | Exact DOA announcement/job group/eligibility and authorized forms not confirmed |
| G11 Independent reproduction | PASS — inherited run, not independent rerun | One CI run at pinned source commit; no separate independent environment/reviewer reproduction |
| G12 Final release audit | HOLD | Multiple mandatory evidence and external authorization items remain |

## 8. External actions that cannot be completed by repository automation

1. Applicant/HR: provide or confirm personnel history, current and target position, job family/group, job description, eligibility dates, prior submission and current DOA announcement/deadline.
2. Applicant and contributors: certify actual contribution and percentages, authorship, consent, and any joint-work forms.
3. Supervisors: provide the required certifications at the appropriate levels and confirm relevance to assigned duties.
4. Data/software owners and agency authorities: confirm data rights, source licences, government-resource separation and permissions.
5. Unit management: confirm the conceptual proposal aligns with actual unit strategy and is feasible/authorized.
6. Physical/field partners: if any real-world agricultural or robot-performance claims are desired, conduct authorized field experiments and preserve raw records. No such claims may be made from synthetic campaigns.

## 9. Immediate next implementation order

1. Build/verify full English translations only after the Thai scientific text and references are frozen.
2. Run item-by-item DOI/reference audit and correct manuscripts.
3. Recompute all published metrics from retained raw artifact outputs; preserve negative results.
4. Complete statistical sensitivity and multiple-comparison checks.
5. Add non-oracle V1 detection/segmentation evaluation; improve V2 precision and joint uncertainty; remove oracle future occupancy from deployable V3 comparisons and improve collision verification.
6. Prepare one DOA-format work-summary volume per eligible work using the official template.
7. Finalize one conceptual proposal only after job-duty/strategy confirmation.
8. Complete contribution, rights, authorization and supervisor forms.
9. Conduct a fresh dedicated CI run on the promotion branch only when source changes warrant it and quota is available; no need to rerun after documentation-only changes.
10. Perform final independent audit and release only when every mandatory item is evidence-backed.

## 10. Final release decision

**A. COMPLETED AND VERIFIED:** repository scope separation; three Thai working drafts exist; claim-to-evidence matrix; dossier framework; conceptual-proposal draft; inherited dedicated CI evidence and current-branch lightweight checks.

**B. COMPLETED WITH DISCLOSED LIMITATIONS:** synthetic benchmark campaigns and reported metrics; software tests at pinned commit; official public criteria source review.

**C. EXTERNAL ACTION REQUIRED:** applicant personnel/eligibility records, exact DOA position/group/announcement confirmation, contributor and supervisor certification, rights/permissions, actual operational benefit and any physical/field validation.

**D. NOT COMPLETED:** three English manuscripts; independent DOI audit; full independent statistical reanalysis from raw artifacts; complete DOA-format work summaries with verified applicant contribution; final promotion-ready dossier.

**Release label: NOT READY TO SUBMIT.**
