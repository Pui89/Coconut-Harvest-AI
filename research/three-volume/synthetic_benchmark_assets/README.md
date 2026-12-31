# Reproducible synthetic benchmark assets — PUI89-PSP C01/C02/C03

This package adds a deterministic, standard-library-only generator for supplementary synthetic frames. It is separate from the raw benchmark campaigns and must not be treated as new empirical results.

## Reproduce

From the repository root:

```bash
python research/three-volume/tools/generate_synthetic_benchmark_assets.py --out research/three-volume/synthetic_benchmark_assets --seed 20270101 --per-paper 6
```

The command creates 18 SVG frames (six per paper), `ground_truth.jsonl`, `index.csv`, and `SHA256SUMS.json`. Re-running the same generator version with the same seed and arguments should produce byte-identical output. The generator uses Python's standard library only.

## Content

- **C01:** appearance-code scenes with independently sampled palette, varied background, view angle, illumination, texture and occlusion. Labels are simulator appearance codes, not biological maturity labels.
- **C02:** synthetic depth raster, invalid pixels/dropout, noise assumptions, camera intrinsics and ground-truth 3D centre in the declared camera coordinate frame. Sensor parameters are simulator assumptions, not physical calibration.
- **C03:** occupancy grids, static obstacles and a dynamic hazard position. The route is explicitly illustrative and marked `planner_verified=false`; it is not a verified planner output.

## Evidence boundary

All generated assets are marked synthetic. They are supplementary demonstration data, **not** the raw frames/scenarios used to calculate the reported benchmark results. They do not close the known scientific gaps: C01 renderer shortcut and non-oracle detection; C02 proposal precision and joint 3D uncertainty calibration; C03 matched-information prediction and product-specific 3D collision verification. No biological maturity, field performance, physical reachability, safety, certification or journal readiness is claimed.
