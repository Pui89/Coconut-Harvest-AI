# Publication Readiness and Parallel Workplan — 2026-12-31

**Papers:** PUI89-PSP-C01 / C02 / C03  
**Current state:** journal-neutral full-text working manuscripts; **NO-GO for submission**.  
**Policy:** strict zero-cost publication route. No mandatory APC, page charge, subscription or new paid service may be accepted.

## 1. Current verified baseline

- Six English/Thai full-text manuscripts are present and have been updated to reflect the multi-seed C01/C02 and non-oracle/interval C03 campaigns.
- C01 demonstrates a large palette-shortcut effect across three paired seeds; this is a negative result for robust appearance recognition.
- C02 has nominal/intermediate/stress multi-seed evaluation and pooled family-cluster intervals; precision remains low and product reachability is UNKNOWN.
- C03 includes an oracle planner comparison, a non-oracle predictor that does not improve static A*, interval-bounded planar screening, sampled retreat and compound-fault campaigns.
- Six publication SVGs have a deterministic generator, versioned input manifest, raw JSON source hashes and final SVG SHA-256 values. CI byte-for-byte regeneration is now part of the workflow and must complete successfully before the figure gate is closed.
- GitHub Actions are pinned to immutable commit SHAs. Primary and fresh-runner jobs capture runner OS/kernel/Python/package inventory; latest pinned-action run must complete before the environment provenance gate is closed.
- The latest run and artifact references are recorded in `FAST_TRACK_EXPERIMENT_EVIDENCE_20261231.md`.

## 2. Work completed in the fast-track cycle

| Workstream | Result | What the result means |
|---|---|---|
| C01 palette intervention | 3 paired seeds, 10,000 family-cluster bootstrap replicates per pair | Strong class-hue shortcut detected; not robust appearance recognition |
| C02 noise sensitivity | 3 seeds nominal/stress; 2 seeds intermediate; 10,000 pooled family-cluster resamples | Stress behaviour quantified; low precision and poor raw depth coverage remain |
| C03 non-oracle prediction | 400 scenarios, two seeds | Constant-velocity predictor matches static A* collision rate; negative result retained |
| C03 interval screening | 480 planar intervals, two seeds, 1,000-step dense numerical cross-check | Zero false-certified-clear in the declared planar model; not physical/3D proof |
| CI supply chain | Immutable action SHAs and runner inventory steps added | Pending latest successful workflow run |
| Figure provenance | Generator, manifest, raw JSON hashes, six SVG hashes committed | Local regeneration PASS; CI byte-for-byte gate pending |

## 3. Parallel closure plan

### A. Software and reproducibility gates

1. Complete the latest pinned-action CI run.
2. Require the figure regeneration check to pass byte-for-byte in both the main and fresh-runner jobs.
3. Confirm all six manuscript structure audits and regression suites pass.
4. Inspect the runner environment artifact and retain OS release, kernel, Python version, package inventory, action SHAs and source commit.
5. Perform one independent clean checkout on a separately provisioned environment. A GitHub-hosted replay is not third-party reproduction; obtain an independent researcher or institution for the latter.

### B. Scientific gates

**C01**
- Redesign the generator so hue, morphology, texture and class are independently controllable.
- Add multiple fruits per scene, more realistic orchard context and broad unknown/OOD composition.
- Replace oracle ROI with a non-oracle proposal/detection path.
- Freeze a new confirmatory family split before test generation; do not tune against the current held-out set.
- Keep biological maturity claims out unless an independently governed biological reference is introduced.

**C02**
- Improve proposal selectivity and target association; current false-proposal counts are high.
- Use sensor-specification-grounded depth noise, dropout, calibration drift, range and occlusion models.
- Evaluate joint 3D uncertainty, not only axis-wise marginal coverage.
- Freeze product-specific robot CAD/geometry and independently validate a reachability checker before changing UNKNOWN.

**C03**
- Replace the constant-velocity baseline with an uncertainty-aware predictor and matched-information planner comparison.
- Evaluate prediction under adversarial motion, occlusion and sensor latency.
- Extend interval collision screening to the actual robot's 3D geometry, including base, tool, stabilizers, compliance and stopping distance.
- Obtain independent safety engineering review and governed physical validation before any machine safety or risk-reduction claim.

### C. Data, dependency, licence and origin/control gates

1. Generate a machine-readable SBOM for the runner environment and audit transitive licences.
2. Keep the paper-specific standard-library dependency review separate from repository-wide optional dependencies in `requirements.txt`.
3. Confirm dataset/figure licence and copyright ownership; the repository MIT licence alone is not a complete data/figure rights statement.
4. Complete ownership/control/origin review under ZCOR-6. Unknown material origin/control remains HOLD.
5. Preserve raw source artifacts, source commits, hashes and deterministic regeneration instructions.

### D. References, authors and journal gates

1. Complete citation-to-reference and reference-to-citation coverage for all six manuscripts.
2. Verify every DOI against Crossref and publisher canonical metadata; update online-first/in-press references if final pagination appears.
3. Confirm author names/order, affiliations, ORCIDs, corresponding author, funding, conflicts, ethics and AI-use declarations. Do not invent any author or institutional information.
4. Select a target journal for each paper only after checking its current aims/scope, article type, submission rules, indexing database/category/year and official journal ranking evidence.
5. Confirm a no-mandatory-fee subscription route before formatting or preparing cover letters. Optional paid open access must not be selected.

## 4. Preliminary journal-fit and fee screen (not journal selection)

The following official publisher pages were checked on 2026-12-31. The subscription routes explicitly state **no publication fee charged to authors**; optional open-access APCs are not compatible with the current zero-cost policy and must not be selected.

| Paper | Venue to investigate | Scope / fee evidence | Current decision |
|---|---|---|---|
| C01 | [Computers and Electronics in Agriculture](https://www.sciencedirect.com/journal/computers-and-electronics-in-agriculture) | Scope includes agricultural computer vision, AI, sensors, machine vision and simulation. Subscription route: no author publication fee; optional OA APC USD 3,500. The journal explicitly says synthetic/prototype-only ML work is preliminary and encourages a more scientifically rigorous author-generated dataset. | HOLD — C01 still has palette shortcut, oracle ROI and low-fidelity renderer. |
| C02 | [Biosystems Engineering](https://www.sciencedirect.com/journal/biosystems-engineering) | Scope includes engineering science, quantitative modelling, machinery and instrumentation for biological systems. Subscription route: no author publication fee; optional OA APC USD 3,350. | HOLD — localization precision, uncertainty calibration and product-specific reachability remain inadequate/unknown. |
| C03 | [Robotics and Autonomous Systems](https://www.sciencedirect.com/journal/robotics-and-autonomous-systems) | Scope includes theoretical, computational and experimental autonomous-system methods. Subscription route: no author publication fee; optional OA APC USD 2,940. | HOLD — non-oracle predictor does not improve static A*; generic planar model only; no product/physical validation. |
| C03 | [Journal of Field Robotics](https://onlinelibrary.wiley.com/journal/15564967) | Field robotics is a plausible topical venue, but the present simulation-only evidence is not yet a fit for a field-validated claim. Fee route not verified in this screen. | Do not select now |
| C01 / C02 / C03 | [Journal of Agricultural Engineering](https://www.agroengineering.org/) | Official APC page states EUR 600 per article plus applicable tax; this conflicts with PUI89 strict zero-cost publication policy. | EXCLUDE unless the fee policy changes or a full waiver is confirmed in writing. |

No venue has been selected. No Q1/Q2 or indexing claim is made. Scopus/Clarivate category and ranking year must be verified from official database records immediately before selection; this screen is only scope and author-fee-route evidence. No paid OA option or mandatory APC may be accepted.

## 5. Release criteria

A paper may move from NO-GO only when its scientific gates, independent reproduction, raw-output/figure lineage, provenance/licence, DOI/reference audit, author declarations and journal-specific requirements are all supported by evidence. Passing CI alone is insufficient.

**Current release decision: NO-GO for C01, C02 and C03.**
