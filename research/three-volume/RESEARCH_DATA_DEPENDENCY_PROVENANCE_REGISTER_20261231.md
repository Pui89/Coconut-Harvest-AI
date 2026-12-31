# Research Data, Dependency, Licence and Origin/Control Register — 2026-12-31

**Scope:** PUI89-PSP-C01/C02/C03 synthetic research pipeline in `research/three-volume/`.  
**Decision:** synthetic-data and active-pipeline provenance **PASS for the declared scope**; runner environment capture **PASS**; full repository-wide dependency, SBOM, licence/ownership and origin/control review remains **HOLD**.

## 1. Data provenance

| Data class | Source | Status | Boundary |
|---|---|---|---|
| C01 scenes/images | In-repository deterministic 3D point-splat generator and nuisance renderer | PASS for code lineage | Synthetic-only; one fruit/scene; oracle ROI; not field imagery |
| C01 labels | Simulator-assigned operational appearance codes | PASS for deterministic generation | Not botanical maturity, quality or harvest readiness |
| C02 scenes/targets | In-repository procedural scene generator and camera/depth perturbation | PASS for deterministic generation | Synthetic sensor model; simulator geometry used only for scoring |
| C03 hazard/fault scenarios | In-repository deterministic grid, arm and state-vector scenario generators | PASS for deterministic generation | Prescribed synthetic hazards/faults; no physical sensors or actuators |
| Human annotations | None | N/A | No human labelling or manual relabelling used |
| External datasets/images | None in the three paper campaigns | PASS for declared scope | Does not audit unrelated repository assets outside this research scope |
| Pretrained weights/model downloads | None used by the three paper campaigns | PASS for declared scope | GPT assisted planning/review; it is not an executable dependency in the research pipeline |

The 21 raw JSON/JSONL files used by the six figures were independently downloaded from seven immutable GitHub Actions artifact IDs and SHA-256 checked; 21/21 matched the committed input manifest. The six SVG outputs were independently read from the audited GitHub commit and SHA-256 checked; 6/6 matched the figure register. See `FIGURE_LINEAGE_AND_CHECKSUM_REGISTER_20261231.md`.

## 2. Active runtime dependencies

The C01/C02/C03 fast-track campaign entrypoints and their directly imported scene, renderer, localization, planner, prediction, interval-checking and statistical modules use Python standard-library modules only. No third-party Python package is installed by the paper-specific CI workflow.

The root `requirements.txt` separately declares NumPy, Transformers, Accelerate, Hugging Face Hub and PyYAML for broader project utilities. They are not imported by the paper-specific campaign modules and are not installed by this workflow. Their package-owner, transitive dependency, licence and origin/control review is incomplete. Do not treat the entire repository dependency stack as cleared.

Pillow is excluded from the root requirements pending an upstream security fix, as documented in that file. The three fast-track pipelines do not import Pillow.

## 3. CI actions and execution environment

The research workflow pins its GitHub-maintained actions to immutable upstream commit SHAs:

- `actions/checkout`: `11bd71901bbe5b1630ceea73d27597364c9af683` (v4.2.2)
- `actions/setup-python`: `a26af69be951a213d495a4c3e4e4022e16d87065` (v5.6.0)
- `actions/upload-artifact`: `ea165f8d65b6e75b540449e92b4886f43607fa02` (v4.6.2)

Captured by successful exact-PR-head CI run [52925257707](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52925257707), source commit `e5dcffa7de3d0ecc297df83f68756a5633df0535`: The primary job passed 24 research-tool tests + 125 three-volume regression tests (149 total); the fresh-runner clean-checkout replay also succeeded. This replay is not independent third-party reproduction.

- Ubuntu 26.04.1 LTS;
- Linux `7.0.0-1024-azure`, x86_64;
- Python 3.11.18;
- `pip freeze --all`: pip 26.3.1 and setuptools 79.0.1 only.

The successful fresh-runner job performed a clean checkout and replayed regression/miniature campaigns. This is a reproducibility replay, not independent third-party reproduction.

GitHub is the action publisher/platform operator. Runner image and preinstalled OS packages are maintained outside this repository and may change between runs. No claim is made that every runner component has a verified country of origin.

## 4. Licence and ownership

- Repository source code has an MIT licence file, copyright notice naming Nuanmanee Phromnil.
- The three synthetic papers do not import third-party image datasets, model weights or externally licensed training assets.
- A separate explicit licence/rights statement for generated datasets, JSON evidence artifacts and publication figures has not yet been approved and recorded.
- Author copyright, contribution ownership and permission to submit/publish the three manuscripts require author confirmation.
- Citation of a third-party paper does not grant rights to reuse its figures, tables, datasets or code.

**Status:** repository source-code licence identified; dataset/figure licence and author ownership declarations remain HOLD.

## 5. COO / origin and control

No physical sensor, camera, robot component or other hardware is used in these three synthetic software campaigns; hardware COO is not applicable to the reported experiments.

The active paper-specific code is in this repository and uses the Python standard library. GitHub-maintained workflow actions are controlled by GitHub. Country of origin is not a meaningful or reliably declared attribute for every transitive software component or hosted runner package. Under PUI89 ZCOR-6, any material dependency/component whose ownership, control or origin is unresolved remains HOLD and must not be represented as cleared.

## 6. Remaining audit actions

1. Generate a machine-readable SBOM for the broader repository dependency stack and review transitive licences.
2. Complete repository-wide dependency origin/control review separately from the paper-specific standard-library pipeline.
3. Decide and document generated dataset/figure licence and copyright ownership.
4. Confirm author contribution/copyright declarations.
