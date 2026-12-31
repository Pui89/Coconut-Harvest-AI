# Three-Volume Parallel Fast-Track Runner

**Status:** implementation utility added; execution has not yet been performed by this commit.

This runner coordinates the existing C01, C02 and C03 simulation campaigns in
parallel on local CPU. It does not replace their scientific protocols or modify
their model implementations.

## Campaigns launched concurrently

| Paper | Campaign | Default scale |
|---|---|---:|
| PUI89-PSP-C01 | 3D appearance / open-set benchmark | 300 scene families |
| PUI89-PSP-C02 | Depth localization, nominal sensor condition | 180 families |
| PUI89-PSP-C02 | Depth localization, stress condition | 180 families |
| PUI89-PSP-C03 | Static vs time-expanded dynamic planner | 500 scenarios |
| PUI89-PSP-C03 | Dynamic retreat verification | 500 scenarios |
| PUI89-PSP-C03 | Compound fault / fail-closed campaign | 500 scenarios |

The runner uses a deterministic master seed and fixed per-campaign offsets.
Each campaign writes a separate JSON file. The manifest records status,
configuration, elapsed time, byte count and SHA-256 for each completed result.
Failed campaigns remain explicit failures and cause a non-zero process exit.

## Run locally

From the repository root, with the repository's already-approved Python
environment and no new dependencies:

```bash
python research/three-volume/tools/run_all_three_volumes_parallel.py
```

On a 16 GB laptop, keep the default of three workers initially. To reduce
memory pressure, use `--workers 2`; increase only after observing local
resource use. This is CPU-first and does not call GitHub Actions, paid APIs,
cloud GPUs, Kaggle or external model services.

For a quick smoke run (still subject to the runner minimums):

```bash
python research/three-volume/tools/run_all_three_volumes_parallel.py \
  --workers 2 --v1-families 30 --v2-families 30 --v3-scenarios 20 \
  --seed 20270101 --output research/three-volume/artifacts/parallel-smoke
```

## Evidence interpretation

- `COMPLETED` means the existing software campaign returned and its JSON was
  written and hashed; it is not a scientific PASS.
- A failed campaign is not dropped or replaced with a fabricated result.
- The C01 renderer still uses simulator-defined appearance labels and an
  oracle instance-mask ROI.
- C02 remains depth-only; product-specific reachability remains UNKNOWN.
- C03 remains synthetic; known future occupancy, generic robot geometry and
  sampled collision references remain limitations.
- No result from this runner establishes field performance, biological truth,
  physical safety, conformity, certification or journal readiness.

The scientific stop/go gates in
`EXPERIMENT_PREREGISTRATION_AND_EVALUATION_MATRIX.md` remain controlling.
A completed run must be reviewed against those gates before manuscript updates.

## GitHub Actions execution paths

A bounded six-campaign smoke run is part of the lightweight contract workflow. Its
JSON outputs and SHA-256 manifest are retained as a 30-day Actions artifact for
audit and troubleshooting.

The full six-campaign run is available only through the manual workflow
`.github/workflows/three-volume-fasttrack-full.yml`:

1. Open **Actions → Three-Volume Full Synthetic Fast-Track → Run workflow**.
2. Keep the default master seed and **2 workers** initially.
3. Select the preregistered campaign sizes (C01 300 families, C02 180 families
   per condition, and each C03 campaign 500 scenarios) unless a documented
   protocol revision justifies another scale.
4. Download the resulting `three-volume-parallel-full-<run-id>` artifact. It
   contains per-campaign JSON, `EVIDENCE_MANIFEST.json`, and its SHA-256 sidecar.
   The artifact is retained for 90 days.

The full workflow is deliberately manual: a push or pull request does not start
the resource-heavier scientific rerun. A successful workflow means the six
declared synthetic campaigns executed and their output hashes verified; it is
not a scientific PASS, independent reproduction, field validation, or journal
submission approval. Review the full evidence and preregistered gates before
changing manuscript results or claims.
