# Figure Raw-Output Lineage and Checksum Register — 2026-12-31

**Scope:** six publication figures referenced by C01/C02/C03.  
**Status:** <strong>LOCAL REGENERATION PASS; CI BYTE-FOR-BYTE CHECK PENDING</strong>.

## Reproducible generation chain

- Generator: `research/three-volume/tools/generate_paper_figures.py`
- Generator Git blob SHA-1: `b4f7a4bf0c97f60308806e7bbdc7abfbf4f6e8cb`
- Versioned input manifest: `research/three-volume/figure_inputs_20261231.json`
- Manifest SHA-256: `7647d273b754399214416e481fa497936105ca384bfdd7eb2a4a8937a741e40f`
- Manifest Git blob SHA-1: `8e9b88b99a49767bd4f3f8b4e01f9ab452b7a05a`
- The manifest records source commits `730af211dce3db7dbefe2f68476de332f5cb136f` and `1b0cf8a40530e59df0b3d2e7c6cb221ef0dc1de9`, seven Actions artifact IDs, and SHA-256 for 21 raw JSON source files.
- Each generated SVG embeds the manifest SHA-256, source commit IDs and source artifact IDs in its metadata.
- The generator's local `--check` mode completed successfully against all six committed SVG byte streams in the working container. CI has now been amended to run the same check in both the primary and fresh-runner jobs; the latest workflow result is required before final PASS.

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

The manifest contains the SHA-256 digest for each raw JSON file inside these artifacts. The artifact IDs are stable links to the original Actions evidence.

## Final SVG SHA-256

| Figure | File | SHA-256 |
|---|---|---|
| 1 | `v1_macro_f1_ci.svg` | `770e87b928e3cc41e3401c681907ecce95cf7c9a7a43cc651aa285e60e90ba37` |
| 2 | `v2_localization_precision_recall.svg` | `30378e4a40f3ae1900a72db31c77f81e8959c3918a0ec0f8d25b53672f28ac8f` |
| 3 | `v2_uncertainty_coverage.svg` | `b5de9f216a776c700ec3a51a7f273ace003f2ab6f961971b302e2ec1d16b80b4` |
| 4 | `v3_planner_collision_rate.svg` | `6c4856c27441ce6d73eae64be7874baae467f3f96de20107dc8dfa11207e4376` |
| 5 | `v3_dynamic_retreat_outcomes.svg` | `4d539e20d61f339579a6734de6cfc4c1329e376daf0b43aae032662c33a8654d` |
| 6 | `v3_compound_fault_outcomes.svg` | `9577be019f38e56894da0ae074a802621f70cad1f92c4a663376200169fedbe1` |

## Figure meaning and limits

- Figure 1 now plots the paired macro-F1 difference (class-correlated minus label-independent hue) across three seeds, not the obsolete single-seed feature ablation. The C01 English/Thai captions were updated accordingly.
- Figure 2 plots pooled precision, recall and F1 across nominal/intermediate/stress conditions with family-cluster intervals.
- Figure 3 plots raw versus validation-only corrected marginal z-axis coverage. It is explicitly not joint 3D coverage.
- Figure 4 separates static, oracle and predicted planner collision rates; oracle receives exact future occupancy.
- Figure 5 reports generic-arm retreat verifier outcomes against a sampled reference.
- Figure 6 reports injected fault events, STOP_HOLD outcomes and false-safe count.

## Final closure gate

The raw-source SHA-256 mapping, input manifest, deterministic generator and six final SVG SHA-256 values are recorded. The remaining gate is successful CI byte-for-byte regeneration on the latest pinned-action workflow. Until that workflow succeeds, this register remains partial rather than final PASS.
