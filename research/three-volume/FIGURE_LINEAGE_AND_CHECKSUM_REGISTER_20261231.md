# Figure Raw-Output Lineage and Checksum Register — 2026-12-31

**Scope:** six publication figures referenced by C01/C02/C03.  
**Current decision:** **HOLD — figure raw-output lineage is not yet fully verified.**

## Figure inventory

| Figure | File | Paper | Required raw source |
|---|---|---|---|
| 1 | `v1_macro_f1_ci.svg` | C01 | C01 per-seed prediction bundles, feature-ablation metrics and paired palette bootstrap output |
| 2 | `v2_localization_precision_recall.svg` | C02 | C02 held-out scenario logs and pooled family-cluster summaries for all three conditions |
| 3 | `v2_uncertainty_coverage.svg` | C02 | C02 raw and validation-corrected per-axis coverage logs |
| 4 | `v3_planner_collision_rate.svg` | C03 | C03 static/oracle and non-oracle prediction scenario logs |
| 5 | `v3_dynamic_retreat_outcomes.svg` | C03 | C03 retreat verifier outcomes and sampled-reference outcomes |
| 6 | `v3_compound_fault_outcomes.svg` | C03 | C03 compound-fault scenario summary |

## Current evidence boundary

The six SVG files exist in the repository, but their exact source JSON-to-figure mapping, generation script, source JSON SHA-256 values and final SVG SHA-256 values have not yet been recorded together in a deterministic regeneration manifest. File existence or embedded SVG title metadata alone is not proof of raw-output lineage.

## Required closure procedure

1. Add one standard-library-only figure-generation script that reads retained raw JSON metrics and writes all six SVG files deterministically.
2. Add a versioned figure-input manifest containing each source artifact ID, raw JSON path, raw JSON SHA-256, source commit and relevant metric keys.
3. Regenerate all six SVGs from that manifest.
4. Record SHA-256 for the generator, input manifest, every raw JSON input and each generated SVG.
5. Add a CI verification step that regenerates figures and fails if the committed SVG bytes differ from generated output.
6. Keep any figure whose raw source cannot be traced marked HOLD; do not claim its lineage PASS.

No figure checksum or lineage PASS is asserted by this register.
