# Synthetic image figures register — 2026-12-31

**Purpose:** add one vector scientific illustration to each paper while retaining the six quantitative result plots (Figures 1–6).

## Figure inventory

| Figure | Paper | Asset | Content | Evidence class |
|---|---|---|---|---|
| 7 | PUI89-PSP-C01 | `figures/v1_synthetic_scene_and_mask.svg` | Four simulator appearance-code ellipsoids and instance-mask convention | Illustrative synthetic visualization |
| 8 | PUI89-PSP-C02 | `figures/v2_synthetic_depth_and_pointcloud.svg` | RGB-D scene proxy, depth raster and pinhole point-cloud schematic | Illustrative synthetic visualization |
| 9 | PUI89-PSP-C03 | `figures/v3_synthetic_hazard_and_arm.svg` | Time-indexed occupancy-grid route and generic two-link arm/hazard schematic | Illustrative synthetic visualization |

## Provenance and interpretation

- Generator: `tools/generate_synthetic_science_figures.py` (Python standard library only).
- Generator version: 1.0.0; CI runs the generator in read-only `--check` mode.
- Source baseline: `eff9760a110b65a5931ac35381243250bbcf6981`.
- No random seed applies: these are deterministic hand-authored vector templates; previous seed fields were metadata-only and have been removed.
- The SVGs are editable vector assets and include embedded metadata with permanent paper ID, figure ID, generator version and evidence classification.
- These panels are **not raw benchmark RGB/depth frames**, not new experimental observations, not field photographs and not physical robot or sensor evidence. They explain simulator concepts and coordinate conventions only.
- The six existing quantitative figures remain unchanged. Do not interpret these three illustrations as adding accuracy, calibration, biological validity, product reachability or safety evidence.
- C01's instance mask is an oracle/simulator illustration; it does not establish end-to-end detection.
- C02's point cloud is schematic; product-specific reachability remains UNKNOWN.
- C03's arm is a generic planar schematic; no product dimensions, continuous-time proof or physical safety claim is made.

## Reproduction

From the repository root:

```bash
python research/three-volume/tools/generate_synthetic_science_figures.py
python research/three-volume/tools/generate_synthetic_science_figures.py --check
```

The default command rewrites the three SVG assets and `figures/synthetic_figure_manifest.json`, including SHA-256, Git blob SHA-1 and byte counts. `--check` verifies exact byte identity without modifying files. no network, paid API, external model or third-party image service is required.

## Reproducible generated example frames — 2027-01-01

The repository now includes a standard-library generator at `tools/generate_synthetic_benchmark_assets.py` and one checked-in preview frame for each permanent paper ID under `synthetic_benchmark_assets/C01/`, `C02/` and `C03/`. The preview bundle uses seed `20270101` and records scene-level ground truth in `synthetic_benchmark_assets/ground_truth.jsonl`, a compact `index.csv`, and `SHA256SUMS.json`.

The generator can create six frames per paper using:

```bash
python research/three-volume/tools/generate_synthetic_benchmark_assets.py --out research/three-volume/synthetic_benchmark_assets --seed 20270101 --per-paper 6
```

The checked-in three-frame preview bundle is a smoke example, not the full six-per-paper expansion and not the raw data used in the reported benchmark campaigns. C01 labels are simulator appearance codes, C02 noise/dropout are assumed synthetic parameters rather than physical sensor calibration, and C03's route is illustrative with `planner_verified=false`. The generator, ground truth and manifest make these examples reproducible; they do not close the scientific NO-GO gates.
