# Research Data, Dependency, Licence and Origin/Control Register — 2026-12-31

**Scope:** PUI89-PSP-C01/C02/C03 synthetic research pipeline in `research/three-volume/`.  
**Decision:** Partial PASS for synthetic-data provenance and active Python runtime dependencies; full licence/ownership/COO audit remains **HOLD**.

## 1. Data provenance

| Data class | Source | Status | Boundary |
|---|---|---|---|
| C01 images/scenes | In-repository deterministic 3D point-splat generator and nuisance renderer | PASS for code lineage | Synthetic-only; one fruit/scene; oracle ROI; not field imagery |
| C01 labels | Simulator-assigned operational appearance codes | PASS for deterministic generation | Not biological maturity, quality or harvest readiness |
| C02 scenes/targets | In-repository procedural scene generator and camera/depth perturbation | PASS for deterministic generation | Synthetic sensor model; simulator geometry used only for scoring |
| C03 hazard/fault scenarios | In-repository deterministic grid, arm and state-vector scenario generators | PASS for deterministic generation | Prescribed synthetic hazards/faults; no physical sensors or actuators |
| Human annotations | None | N/A | No human labelling or manual relabelling used |
| External datasets/images | None in the three paper campaigns | PASS for declared scope | Does not audit unrelated repository assets outside this research scope |
| Pretrained weights/model downloads | None used by the three paper campaigns | PASS for declared scope | GPT assisted planning/review; it is not an executable dependency in the research pipeline |

Synthetic output manifests and per-run JSON evidence are retained in GitHub Actions artifacts. The exact artifact IDs and SHA-256 digests are recorded in `FAST_TRACK_EXPERIMENT_EVIDENCE_20261231.md`. The figure-specific source-to-SVG chain is tracked separately and remains open until the regeneration script and checksums are committed.

## 2. Active runtime dependencies

The fast-track experiment entrypoints and their directly imported scene, renderer, localization, planner, prediction, interval-checking and statistical modules use Python standard-library modules only (for example: argparse, hashlib, heapq, json, math, pathlib, random and statistics). No third-party Python package is installed by the fast-track workflow. The Python interpreter is supplied by the GitHub-hosted runner.

The repository-level `requirements.txt` also declares NumPy, Transformers, Accelerate, Hugging Face Hub and PyYAML for broader project utilities. These packages are not imported by the C01/C02/C03 fast-track campaign modules listed above and are not installed by the synthetic research workflow. Their package-owner, transitive dependency, licence and origin/control audit is not complete; do not treat the repository-wide dependency stack as cleared by this paper-specific review.

Pillow is explicitly excluded from the root requirements file pending an upstream security fix, as documented in that file. The three fast-track paper pipelines do not import Pillow.

## 3. CI actions and execution infrastructure

The research workflow now pins every GitHub-maintained action to an immutable upstream commit SHA:

- `actions/checkout`: `11bd71901bbe5b1630ceea73d27597364c9af683` (v4.2.2)
- `actions/setup-python`: `a26af69be951a213d495a4c3e4e4022e16d87065` (v5.6.0)
- `actions/upload-artifact`: `ea165f8d65b6e75b540449e92b4886f43607fa02` (v4.6.2)

GitHub is the action publisher/platform operator; the runner image and its preinstalled operating-system packages are maintained outside this repository and may change between runs. The primary CI and fresh-runner replay jobs now capture `uname -a`, `/etc/os-release`, exact Python version, `pip freeze --all` and source commit into the evidence artifact. The workflow run must complete successfully before the environment-capture gate is marked PASS.

A successful clean-checkout replay on a separate GitHub-hosted runner is a reproducibility check only. It is not an independent third-party reproduction.

## 4. Licence and ownership

- Repository source code has an MIT licence file.
- The three synthetic papers do not import third-party image datasets, model weights or externally licensed training assets.
- A separate explicit licence/rights statement for generated datasets, JSON evidence artifacts and publication figures has not yet been approved and recorded.
- Author copyright, contribution ownership and permission to submit/publish the three manuscripts require author confirmation.

**Status:** repository source-code licence identified; dataset/figure licence and author ownership declarations remain HOLD.

## 5. COO / origin and control

No physical sensor, camera, robot component or other hardware is used in these three synthetic software campaigns; hardware COO is therefore not applicable to the reported experiments.

For software, the active Python research code is in this repository and uses the Python standard library. GitHub-maintained workflow actions are controlled by GitHub. Country of origin is not a meaningful or reliably declared attribute for every transitive software component or GitHub-hosted runner package. No claim is made that every preinstalled runner component has a verified country of origin. Under PUI89 ZCOR-6, any dependency or component whose ownership/control/origin is material but unresolved remains HOLD and must not be represented as cleared.

## 6. Remaining audit actions

1. Verify the pinned-action CI run completes and that both primary and fresh-runner environment inventories are present in the artifact.
2. Produce a machine-readable SBOM for the workflow environment and review package licences and transitive dependencies.
3. Decide and document dataset/figure licence and copyright ownership.
4. Complete repository-wide dependency origin/control review separately from the paper-specific standard-library pipeline.
