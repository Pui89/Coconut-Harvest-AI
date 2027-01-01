# Renderer-backed visual evidence generator

Run from the repository root on local CPU:

```bash
python research/three-volume/tools/generate_submission_visual_plates.py --output-dir research/three-volume/submission/generated_plates --source-commit "$(git rev-parse HEAD)"
```

The script imports the existing deterministic 3D renderer, nuisance renderer, depth-only component localizer, covariance propagation, paired static/time-expanded planner, 3D orchard hazard generator and generic-arm retreat campaign. It exports raw PPM/PGM, SVG panels, simulator GT/proposal JSON and a SHA-256 manifest.

**Execution status:** script committed but not executed in this environment. The repository could not be cloned locally because outbound DNS/network access to GitHub is unavailable; no GitHub Actions run was started because the user's policy is local-CPU-first and Actions should be used only when necessary. Consequently, no generated plate is claimed to exist yet. C01/C02 sample plates from this script are illustrative deterministic scenes, not the aggregate benchmark results. C03 path visual is a single seeded scenario and the planner's time-expanded variant receives oracle future occupancy.
