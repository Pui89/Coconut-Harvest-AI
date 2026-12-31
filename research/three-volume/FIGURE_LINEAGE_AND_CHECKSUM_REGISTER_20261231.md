# Figure Raw-Output Lineage and Checksum Register — 2026-12-31

**Scope:** six quantitative publication figures plus three separately classified illustrative synthetic figures (Figures 7–9) referenced by C01/C02/C03.  
**Status:** raw-source lineage **PASS (21/21)**; final SVG checksums **PASS (6/6)**; deterministic regeneration **PASS** on primary and fresh-runner CI jobs at commit `86e868c54d5026d4957b460bc746328acde99d3d`. A separate `sha256sum -c` CI assertion has been added in the following commit and awaits its own run result.

## Reproducible generation chain

- Generator: `research/three-volume/tools/generate_paper_figures.py`
- Versioned input manifest: `research/three-volume/figure_inputs_20261231.json`
- Manifest SHA-256: `7647d273b754399214416e481fa497936105ca384bfdd7eb2a4a8937a741e40f`
- Manifest Git blob SHA-1: `8e9b88b99a49767bd4f3f8b4e01f9ab452b7a05a`
- Generator Git blob SHA-1: `b4f7a4bf0c97f60308806e7bbdc7abfbf4f6e8cb`
- The manifest records two source commits, seven source artifact IDs, and SHA-256 for 21 raw JSON/JSONL source files.
- All seven original source artifacts were downloaded from GitHub Actions. The 21 file hashes were recomputed independently and matched the manifest exactly.
- Each generated SVG embeds the manifest SHA-256, source commit IDs and source artifact IDs in its metadata.
- The generator's `--check` passed in both primary and fresh-runner CI jobs on commit `86e868c54d5026d4957b460bc746328acde99d3d`.

## Source artifact IDs

| Campaign evidence | Run ID | Artifact ID |
|---|---:|---:|
| C01 primary paired palette / C02 primary / C03 planner-retreat-fault raw JSON | 52823458393 | 18270487707 |
| C01 paired seed 20261232 | 52825227533 | 18269779662 |
| C01 paired seed 20261233 | 52825227533 | 18270773457 |
| C02 sensitivity seed 20261232 | 52825227533 | 18271187708 |
| C02 sensitivity seed 20261233 | 52825227533 | 18271033068 |
| C03 predictor and interval seed 20261231 | 52825227533 | 18272615039 |
| C03 predictor and interval seed 20261232 | 52825227533 | 18271506315 |

The C03 fault-summary SHA-256 entry refers to `integrated/v3-compound-fault-summary.json`; it does not refer to the separate event-level JSONL. This distinction was checked against the downloaded source artifact.

## Final SVG SHA-256

| Figure | File | SHA-256 |
|---|---|---|
| 1 | `v1_macro_f1_ci.svg` | `770e87b928e3cc41e3401c681907ecce95cf7c9a7a43cc651aa285e60e90ba37` |
| 2 | `v2_localization_precision_recall.svg` | `30378e4a40f3ae1900a72db31c77f81e8959c3918a0ec0f8d25b53672f28ac8f` |
| 3 | `v2_uncertainty_coverage.svg` | `b5de9f216a776c700ec3a51a7f273ace003f2ab6f961971b302e2ec1d16b80b4` |
| 4 | `v3_planner_collision_rate.svg` | `6c4856c27441ce6d73eae64be7874baae467f3f96de20107dc8dfa11207e4376` |
| 5 | `v3_dynamic_retreat_outcomes.svg` | `4d539e20d61f339579a6734de6cfc4c1329e376daf0b43aae032662c33a8654d` |
| 6 | `v3_compound_fault_outcomes.svg` | `9577be019f38e56894da0ae074a802621f70cad1f92c4a663376200169fedbe1` |

The six SVG byte streams were independently read from the audited GitHub commit and hashed; all six matched this table. The same values are also recorded in `FIGURE_SHA256SUMS_20261231.txt`.

## Figure meaning and limits

- Figure 1 plots paired histogram macro-F1 differences (class-correlated minus label-independent hue) across three seeds, with family-cluster intervals.
- Figure 2 plots pooled precision, recall and F1 across nominal/intermediate/stress conditions with family-cluster intervals.
- Figure 3 plots raw versus validation-only corrected marginal z-axis coverage; this is not joint 3D coverage.
- Figure 4 separates static, oracle and predicted planner collision rates; oracle receives exact future occupancy.
- Figure 5 reports generic-arm retreat verifier outcomes against a sampled reference.
- Figure 6 reports injected fault events, STOP_HOLD outcomes and false-safe count.

## Remaining limitations

- The raw outputs and figures are synthetic-only.
- A dense numerical reference is not a mathematical oracle.
- Figure checksums prove byte identity, not scientific validity or the correctness of the source model.
- A fresh GitHub-hosted runner replay is not independent third-party reproduction.


## Additional illustrative synthetic figures — added 2026-12-31

These are separate from the six quantitative figures above. They are explanatory vector illustrations, not raw benchmark outputs.

| Figure | Asset | SHA-256 | Git blob SHA-1 | Bytes |
|---|---|---|---|---:|
| 7 (C01) | `v1_synthetic_scene_and_mask.svg` | `bb1cd9eb11c9a4a8fc82207f486263464769b347c46d430a08a3b8b2313df069` | `dad00b393b0ef42ba2ec0f068d3d180b7e3d4739` | 3,200 |
| 8 (C02) | `v2_synthetic_depth_and_pointcloud.svg` | `060f8ccfe2360ce0cb78362587debc42c3433373dacf8d68508433f9114a7eb0` | `e887b076a17f8bdfff2d7928903d132468d93fba` | 4,474 |
| 9 (C03) | `v3_synthetic_hazard_and_arm.svg` | `de0e754ea72e88c8c779e311debee48cbab3aa4df28008b473b2c98d80fc5800` | `af399e6a885f3d922eaddfb95838df739a99df67` | 3,609 |

Generator: `tools/generate_synthetic_science_figures.py`, v1.0.0. The generator is deterministic and writes the SVGs and `figures/synthetic_figure_manifest.json`. The generator's `--check` mode is enforced in both the primary CI and clean-runner replay. The embedded SVG metadata records the permanent paper ID, figure ID, generator version and illustrative classification. No RNG seed applies to these deterministic templates.

**Interpretation boundary:** Figure 7 uses simulator appearance-code palettes and an oracle-mask schematic; Figure 8 is a schematic depth raster and pinhole point cloud, not a sensor capture; Figure 9 uses a generic planar arm and illustrative moving hazard. None is raw benchmark imagery, field measurement, product geometry, reachability proof or physical safety evidence. The six quantitative plots remain the only figures reporting the current numeric campaign outcomes.
