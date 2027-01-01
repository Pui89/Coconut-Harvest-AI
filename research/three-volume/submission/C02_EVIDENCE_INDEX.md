# PUI89-PSP-C02 — Experimental Evidence Index

**Manuscript:** `../manuscripts/VOLUME_2_MANUSCRIPT_EN.md`  
**Evidence class:** synthetic depth-camera/localization benchmark only.  
**Submission status:** BLOCKED.

## Claim-to-evidence map

| Manuscript claim/result | Value currently reported | Primary source / traceability | Qualification |
|---|---:|---|---|
| Scene families | 180 families | V2 run output and `tools/run_v2_depth_stress.py` | 29 held-out families per condition; attach raw family manifest. |
| Camera model | 96×72; fx=fy=85 px; cx=47.5; cy=35.5 | `tools/coconut_3d_scene.py`, V2 runner/config | Pinhole virtual camera; not hardware calibration. |
| Nominal localization | Precision 0.266; recall 0.875; F1 0.408 | `figures/v2_localization_precision_recall.svg`; V2 summary JSON | 135 false proposals; report matching and denominator details. |
| Stress localization | Precision 0.152; recall 0.893; F1 0.259 | Same figure and V2 summary JSON | 280 false proposals; negative result must remain. |
| Raw marginal 95% depth-axis coverage | 0.020 nominal; 0.000 stress | `figures/v2_uncertainty_coverage.svg`; V2 calibration output | Raw z-axis marginal calibration failure; do not hide. |
| Validation-corrected marginal coverage | Nominal x/y/z 0.918/0.980/0.898; stress 0.980/0.940/1.000 | V2 calibration output and Figure 3 | Validation-only marginal correction; not joint 3D calibration. |
| Robot reachability | UNKNOWN | Manuscript §2.6 and §4; no complete product robot model | Must not be described as reachable or harvest-ready. |

## Source implementation
- `tools/coconut_3d_scene.py` — geometric scene and simulator truth.
- `tools/render_nuisance.py` — deterministic image/depth nuisance.
- `tools/run_v2_depth_stress.py` — depth-only multi-target benchmark.
- `tools/depth_component_localization.py` — non-oracle depth component proposals.
- `tools/pose_uncertainty.py` — first-order pinhole covariance propagation.
- Figures: `v2_localization_precision_recall.svg`, `v2_uncertainty_coverage.svg`.

## Visual evidence still required
RGB/depth/GT coordinate overlays, depth-only proposals including false positives, 3D localization error distributions, and uncertainty interval/calibration examples must be generated from the renderer and retained raw outputs. Existing charts do not satisfy this image-plate requirement.

## Reproduction package required
Freeze commit SHA, commands, seeds, configs, camera intrinsics, raw scene records, predictions, one-to-one matching output, per-axis residuals, calibration split, bootstrap records, logs and hashes. Clean-checkout reproduction remains open.


## Recovered raw evidence — 2027-01-01
See [Recovered Experimental Evidence Audit](RECOVERED_EXPERIMENTAL_EVIDENCE_AUDIT_20270101.md) for the recovered Actions artifact ID, ZIP SHA-256, exact source/merge commits, raw JSON provenance, and cross-paper limitations.

**Data-derived result figure:** [C02 raw results figure](evidence_figures/C02_RAW_RESULTS_FIGURE.svg). This is a statistical plot from recovered raw JSON, not a new experiment or renderer image plate.


## Matcher provenance correction — 2027-01-01
The recovered V2 JSON contains a stale `matching` descriptor ("greedy"). Source inspection at tested commit `0c7dd505fb6a7ac3f5e90d6782855ea86c175853` verified that the actual `_match` implementation performs exact maximum-cardinality one-to-one assignment, then minimum total 3D distance (source blob `41340c9f498926fdf7cae67c8f1e878f1d282108`). The same implementation exists at post-run synchronization commit `7ae83aa139e7eaaf56940ccfada53310457975f9` and current branch source blob `03203f4e7f92470b652da6f49adb37cc3468281d`. This resolves the metadata/source discrepancy by source inspection; no new experiment is claimed.
