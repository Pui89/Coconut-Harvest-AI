# Figure Manifest — Coconut Promotion Three Manuscripts

Baseline branch: `promotion/coconut-three-manuscripts-20270102`
Baseline commit inspected: `58fa96e20a4b7cb2497141f70ee7ca23e64592ef`

All three assets below are original editable vector diagrams. They are synthetic/simulated/conceptual illustrations, not field photographs, not measured images, and not new experimental results. Existing result charts are retained separately and are not treated as substitutes for these illustrations.

| Figure ID | Manuscript | Asset | Format | Intended coverage | Evidence class |
|---|---|---|---|---|---|
| S1 | COCONUT-PROMOTION-01 | `research/three-volume/figures/promotion_paper1_appearance_visuals.svg` | SVG vector | Appearance classes; GT/annotation; input-prediction-GT; error review | Synthetic / conceptual |
| S2 | COCONUT-PROMOTION-02 | `research/three-volume/figures/promotion_paper2_3d_reachability_visuals.svg` | SVG vector | Simulated orchard; 3D target frame; reference workspace; reachable/unknown/collision | Simulated / conceptual |
| S3 | COCONUT-PROMOTION-03 | `research/three-volume/figures/promotion_paper3_safety_planning_visuals.svg` | SVG vector | Static/dynamic route; hazards/safety zones; stop and recovery sequence | Simulated / conceptual |

## Integration map

Each figure is embedded in both language versions of its corresponding manuscript:
- Paper 1: Thai and English — Supplementary Figure S1.
- Paper 2: Thai and English — Supplementary Figure S2.
- Paper 3: Thai and English — Supplementary Figure S3.

## Explicit limitations / open gates

- PNG exports at 300 DPI are not included in this commit. SVG is resolution-independent and editable, but this does not satisfy a journal that explicitly requires raster PNG delivery.
- The diagrams are protocol illustrations. They do not add new field data, measured 3D scans, robot CAD, physical safety validation, or empirical performance evidence.
- Text/shape visual inspection in a browser or journal-layout proof remains a human QA task. Automated checks can validate SVG XML structure, dimensions, file existence, and manuscript references, but cannot certify visual legibility at final print size.
- Existing benchmark charts remain in the original figure directory and retain their original evidence caveats.

## Acceptance status

Vector assets created and embedded in all six manuscript files. PNG 300-DPI export and final human print-layout review remain OPEN; therefore the overall visual-completion gate is **HOLD**, not 100% PASS.
