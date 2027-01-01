# PUI89-PSP-C01 — Experimental Evidence Index

**Manuscript:** `../manuscripts/VOLUME_1_MANUSCRIPT_EN.md`  
**Evidence class:** synthetic simulator benchmark only; exploratory, not field validation.  
**Submission status:** BLOCKED.

## Claim-to-evidence map

| Manuscript claim/result | Value currently reported | Primary source / traceability | Qualification |
|---|---:|---|---|
| Dataset scale | 300 scene families / 1,500 scenes | Integrated rerun report dated 2026-12-31; V1 benchmark runner | Confirm exact report path and raw output hash in a clean checkout before submission. |
| Family split | 1,095 train / 190 validation / 215 test | Split manifest and run report; `tools/run_v1_3d_benchmark.py`; `tools/audit_dataset_splits.py` | Family-disjoint; verify manifest hash and exact split totals from retained raw records. |
| Held-out family composition | 43 families; 172 known + 43 unknown records | V1 benchmark summary and held-out prediction records | Report denominator explicitly; not independent orchard samples. |
| Best appearance feature | Moments macro-F1 0.575; family-cluster 95% CI 0.494–0.658 | `figures/v1_macro_f1_ci.svg`; benchmark result JSON required | Existing figure is the retained statistical plot; source result JSON and bootstrap records must be packaged. |
| Known-class coverage | 0.820 | V1 held-out evaluation output | State accepted/abstained denominator and threshold provenance. |
| Accepted-known accuracy | 0.638 | V1 held-out evaluation output | Conditional on accepted known predictions. |
| Unknown rejection / false acceptance | 0.628 / 0.372 (16/43 false acceptances) | V1 open-set output | This is a material negative result; retain prominently. |
| Illumination sensitivity | High illumination macro-F1 0.492; low illumination 0.682 | V1 stratified evaluation output | Report subgroup sizes and thresholds in final table. |

## Source implementation
- `tools/coconut_3d_scene.py` — deterministic point-splat 3D renderer; simulator masks and truth.
- `tools/render_nuisance.py` — deterministic illumination, texture and foreground occlusion.
- `tools/run_v1_3d_benchmark.py` — integrated 3D appearance benchmark.
- `tools/cluster_bootstrap_metrics.py` — family-cluster bootstrap.
- `figures/v1_macro_f1_ci.svg` — retained statistical plot (SHA-256/blob identity to be recorded at release).

## Visual evidence still required
The existing Figure 1 is a statistical summary, not the requested image plate. Add renderer-produced, seed-recorded RGB/mask/GT panels showing lighting and occlusion strata, and classification/open-set examples. Do not fabricate examples or use the renderer output as botanical ground truth.

## Reproduction package required
Freeze commit SHA, Python version, command line, seeds, config, raw JSON/JSONL outputs, split manifest, source hashes, stdout/stderr and exit codes. Run a clean-checkout reproduction on local CPU before submission. No such reproduction is claimed by this index.


## Recovered raw evidence — 2027-01-01
See [Recovered Experimental Evidence Audit](RECOVERED_EXPERIMENTAL_EVIDENCE_AUDIT_20270101.md) for the recovered Actions artifact ID, ZIP SHA-256, exact source/merge commits, raw JSON provenance, and cross-paper limitations.

**Data-derived result figure:** [C01 raw results figure](evidence_figures/C01_RAW_RESULTS_FIGURE.svg). This is a statistical plot from recovered raw JSON, not a new experiment or renderer image plate.
