# Full Fast-Track Remediation Register — PUI89-PSP-C01/C02/C03

**Created:** 2026-12-31  
**Branch:** `docs/full-research-article-standard-20261231`  
**Scope:** Complete research/software/manuscript remediation. This register is a control document, not evidence that any open scientific gate has passed.

## User-confirmed portfolio priority

- **Primary promotion-preparation papers:** PUI89-PSP-C01 and PUI89-PSP-C02.
- **Backup paper:** PUI89-PSP-C03. Retain and develop it as a genuine fallback; do not silently retire it.
- **Journal objective:** all three papers remain intended for journal publication.
- **Administrative status:** these papers have not been registered as Department of Agriculture research projects and have no Department approval/recognition letter. Treat them as independently initiated research; do not backdate or imply endorsement.
- **Scope protection:** permanent IDs and titles remain unchanged unless the author explicitly approves a change.

## Evidence boundary

The latest reviewed CI head is `eff9760a110b65a5931ac35381243250bbcf6981`. GitHub Actions run `52986620010` reported successful software CI, and run `52986620043` reported successful automated verification. The audited test count was 153/153 (129 three-volume tests + 24 research-tool tests). This establishes only that the executed software checks passed on that commit. It does not establish scientific adequacy, independent reproduction, journal readiness, position-promotion eligibility, or physical performance.

The latest manuscript/gap register explicitly records **NO-GO for journal submission**. The scientific findings below are retained, not erased.

## Remediation workflow (mandatory)

1. GPT-first: inspect the exact current source, protocol, test, raw result, figure lineage and manuscript claim before changing anything.
2. State the failure mode and a falsifiable acceptance criterion before implementing a fix.
3. Add a regression test that fails on the old defect and passes only when the correction works.
4. Run deterministic/unit/schema tests on the cheapest available CPU path.
5. Run a bounded pilot; inspect raw outputs and denominators before scaling.
6. Freeze new confirmatory splits/seeds/configuration before opening final test results.
7. Run the complete declared multi-seed campaign; retain every seed, failed case, raw output, config, environment and hash.
8. Regenerate all affected tables/figures from machine-readable outputs and verify checksums.
9. Update Thai and English manuscripts together; every numerical claim must map to a retained result and exact code/config revision.
10. Run GitHub Actions only for tests/replay that cannot be verified reliably in the GPT-side/local path. Inspect logs; fix root causes; run a new full workflow after substantive fixes.
11. Re-run the claim-to-evidence, provenance, reference, author and journal gates. Do not mark PASS from documentation edits or green CI alone.

## C01 — Appearance phenotype from synthetic images

**Current finding:** class-correlated hue shortcut demonstrated; robust appearance recognition is NOT established.

| Open item | Required remediation | Acceptance evidence | Status |
|---|---|---|---|
| Label–palette confounding | Added explicit `palette_mode=label_independent` to the 3D scene renderer; hue is drawn independently of class while geometry remains unchanged, with counterfactual regression tests. Still required: multi-seed palette-overlap audit, morphology/texture factor independence, metadata-only and colour-only negative controls, and confirmatory retraining/evaluation | Renderer-mode provenance, deterministic counterfactual tests, per-class palette overlap, negative controls, frozen family-disjoint confirmatory results | PARTIAL — counterfactual renderer implemented; campaign and statistical audit NOT PASS |
| Scene realism / diversity | Extend from isolated proxy/ROI to multiple fruits and orchard context; document all assumed geometry/material ranges | Retained rendered images, masks, scene parameters and family-disjoint split audit | NOT PASS |
| Oracle dependence | A separate class-agnostic RGB-D detector consumes only RGB/depth; simulator truth is used only after inference for scoring. Scoring uses exact maximum-cardinality one-to-one IoU assignment. Added detector-only execution mode that skips the oracle-ROI classifier, and a five-seed campaign runner retaining per-seed locked-test metrics and family-cluster bootstrap intervals plus descriptive pooled counts. | Inference-input contract tests, exact assignment adversarial fixture, detector-only isolation test, five frozen seeds, per-seed 95% family-cluster intervals, validation-only threshold selection and locked test metrics | PARTIAL — campaign runner implemented; confirmatory five-seed campaign not yet executed; classifier remains oracle-ROI upper bound |
| OOD/unknown | Predeclare unknown compositions and nuisance ranges; choose thresholds on validation only | Locked test results, AUROC/AUPRC where valid, coverage-risk curve and confusion matrix | NOT PASS |
| Confirmatory evaluation | Use new frozen family-disjoint confirmatory split and multiple seeds after renderer redesign | Raw outputs, cluster-aware intervals, exact config/source hashes | NOT PASS |

**Prohibited claims:** biological maturity, harvest readiness, fruit quality, yield, real-image accuracy or field generalization.

## C02 — 3D bunch localization and measurement uncertainty

**Current finding:** low proposal precision/false proposals and inadequate raw depth-axis uncertainty coverage remain. Current proposal benchmark is not a robot reachability claim.

| Open item | Required remediation | Acceptance evidence | Status |
|---|---|---|---|
| Proposal selectivity | Compare predeclared depth-only baselines and a robust alternative; explicitly report candidate burden, abstention and association | Precision/recall/F1 with exact denominators and family-clustered intervals; per-scene error audit | NOT PASS |
| Sensor realism | Identify a concrete non-China-origin sensor model and obtain public manufacturer datasheet/specification for range, noise, quantization and invalid depth; if unavailable, retain simulator assumptions explicitly | Source-cited sensor parameter table and provenance/COO evidence, or clear simulator-only limitation | HOLD |
| Calibration | Extended first-order propagation to accept full 7×7 symmetric positive-semidefinite covariance and added seeded correlated-Gaussian Monte Carlo. Validator now measures joint 3D chi-square ellipsoid coverage at 50/80/90/95/99% against the analytic first-order covariance, centred at the nominal pinhole projection; singular analytic covariance is reported as undefined. Added correlated-error, PSD/symmetry, deterministic-replay, closed-form, Monte Carlo agreement and 95% joint-coverage regression checks. Still required: execute tests, inspect coverage across frozen seeds/ranges and justify covariance from an independently characterized sensor model | Full-covariance provenance, PSD/symmetry tests, correlated Monte Carlo replay, closed-form fixture, Monte Carlo agreement, joint ellipsoid coverage, calibration plots and frozen multi-seed results | PARTIAL — joint coverage metric and regression check implemented but unexecuted; sensor calibration NOT PASS |
| Geometry / reachability | Define a named, dimensioned robot/tool/camera model; no generic DH model may be treated as the product robot | Versioned geometry, coordinate-frame tests, independent collision/IK verification; otherwise reachability=UNKNOWN | HOLD |
| Robustness | Expand range, occlusion, target-separation, calibration-offset and correlated-error tests | Frozen multi-seed test campaign and raw result lineage | NOT PASS |

**Prohibited claims:** physical reach, harvest success or real-world safety without hardware validation.

## C03 — Safety planning and recovery in simulated orchard

**Current finding:** non-oracle predictor does not outperform static A* in the reported campaign; oracle future occupancy is diagnostic only. Planar collision screening is not physical safety evidence.

| Open item | Required remediation | Acceptance evidence | Status |
|---|---|---|---|
| Non-oracle prediction | Existing two-frame constant-velocity/reflection baseline retained; added a separate out-of-family sensitivity campaign for direction reversal, stop-go and acceleration, with forecast-error and actual-collision accounting. Next: execute on frozen independent seeds, then develop/calibrate uncertainty-aware prediction and compare with matched-information baselines | OOD per-scenario logs, deterministic replay, forecast-error distributions, collision/abstention rates and family-cluster intervals; calibrated uncertainty remains outstanding | PARTIAL — implementation added; execution and calibration NOT PASS |
| 3D collision model | Extend planar checks to product-specific 3D robot/tool/base/stabilizer geometry and continuous swept-volume checks | Independent geometric fixtures, adversarial boundary cases and retained trajectory traces | NOT PASS |
| Dynamic constraints | Include sensor/actuator latency, stopping distance, stability and fault timing with sourced assumptions | Parameter provenance and bounded worst-case tests | HOLD |
| Recovery validity | Count recovery only when independently verified feasible and completed without constraint violation | Per-scenario event log and independent verifier; request alone is not success | NOT PASS |
| Independent safety review | Obtain review by a qualified independent safety engineer before any safety claim | Signed review record and issue disposition | HOLD |

**Prohibited claims:** real-world safety, certification, standards conformity or field reliability.

## Cross-cutting gates

| Gate | Required evidence | Status |
|---|---|---|
| Independent third-party reproduction | Independent operator/environment reproduces from clean checkout and retained raw data | NOT PASS |
| Dataset provenance and rights | Dataset/asset ownership, licence, generation provenance and reuse rights documented separately from source-code licence | HOLD |
| Dependency SBOM/licence/COO | Direct and transitive dependency inventory; licences; origin/control evidence under ZCOR-6 | HOLD |
| Reference verification | DOI/title/author/venue metadata, retraction/correction check, citation-to-claim coverage and reuse permissions | PARTIAL |
| Author declarations | Actual author names/order, affiliations, contributions, funding, conflicts, ethics and AI-use disclosures confirmed by authors | HOLD |
| Journal selection | Official scope, indexing/category/year, article type, peer-review model and mandatory charges checked | NOT STARTED |
| Promotion eligibility | Written clarification from Department personnel office on independently initiated work, duty relevance, authorship, publication and evidence requirements | HOLD |
| Full-paper quality | Complete methods, results, discussion, limitations, reproducibility supplement, references, figures and declarations in Thai/English | WORKING DRAFT — NOT SUBMISSION READY |

## Completion decision rules

- A green CI run cannot close a scientific, rights, independent-reproduction, author, journal or promotion-eligibility gate.
- A negative result is retained and discussed; it is not rewritten as a success.
- A failed experiment triggers root-cause analysis, code/test correction and a new preregistered confirmatory run.
- If a dependency, sensor specification, robot geometry, data right or author fact cannot be verified, status remains HOLD; do not substitute an unverified item.
- No paper is declared complete until all claims are traceable to immutable evidence and all relevant gates are independently checked.
- C01/C02 remain the promotion-preparation priorities; C03 remains the protected backup.
