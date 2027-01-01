# Recovered Experimental Evidence Audit — 2027-01-01

**Repository:** `Pui89/Coconut-Harvest-AI`  
**Working branch:** `research/submission-first-fullpapers-20270101`  
**Branch HEAD before this audit commit:** `1dac503a38305a70801ee53c4c8396c1e0a10962`

## 1. Source artifact recovered

The existing GitHub Actions artifact was recovered from the completed workflow run; no new experiment was run for this audit.

- Workflow: [Coconut Research CI run 52820934589](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52820934589)
- Run source commit: `0c7dd505fb6a7ac3f5e90d6782855ea86c175853`
- PR merge/checkout commit recorded in artifact: `567a4e1b8f269dfa977e555997c99b4413ae85e1`
- Post-run code synchronization commit identified in the run report: `7ae83aa139e7eaaf56940ccfada53310457975f9`
- Artifact ID: `18270791114`
- Artifact ZIP SHA-256: `a6563617092098646e0dbe01a428caed2c168e630690640c17061267d3a22b22`
- ZIP integrity: 2,422 entries; 58,904,323 uncompressed bytes.
- Rendered metadata-audit bundle: 800 RGB PPM + 1,600 depth/mask PGM files; render audit reports 800 scenes and no errors.

The artifact is historical evidence from the 2026-12-30 CI run, not a fresh run on the current working branch. The exact source and merge commits are recorded above to prevent attribution to the current branch HEAD.

## 2. Evidence recovered by paper

### C01 — 3D appearance/open-set benchmark

Raw source: `integrated/v1-3d.json`; seed 20261231; 300 families; 1,500 scenes; split train/validation/test = 1,095/190/215. Held-out test contains 43 families, 172 known records and 43 unknown records.

| Metric | Recovered value |
|---|---:|
| RGB-moments macro-F1 with abstention penalty | 0.5755 |
| Family-cluster 95% interval | 0.494–0.658 |
| Known coverage | 0.8198 |
| Accepted-known accuracy | 0.6383 |
| Unknown rejection | 0.6279 |
| Unknown false acceptance | 0.3721 (16/43) |
| High-illumination macro-F1 | 0.4915 |
| Low-illumination macro-F1 | 0.6825 |

**Qualification:** simulator-provided instance masks define oracle ROIs; this is not end-to-end detection. Labels are simulator appearance codes, not botanical maturity. The recovered 800-scene RGB/depth/mask bundle belongs to a separate procedural render-integrity audit and is **not** represented as the C01 3D benchmark imagery. C01 still needs matching 3D renderer-produced RGB/mask/GT plates.

### C02 — depth-only localization

Raw sources: `integrated/v2-nominal.json` and `integrated/v2-stress.json`; seed 20261231; 180 families; 29 held-out families per condition.

| Metric | Nominal | Stress |
|---|---:|---:|
| Precision | 0.2663 | 0.1515 |
| Recall | 0.8750 | 0.8929 |
| F1 | 0.4083 | 0.2591 |
| False proposals | 135 | 280 |
| Raw marginal z-axis 95% coverage | 0.0204 | 0.0000 |
| Validation-calibrated marginal z coverage | 0.8980 | 1.0000 |

The raw JSON `matching` descriptor is stale and says greedy matching. I inspected `tools/run_v2_depth_stress.py` at the workflow's tested source commit `0c7dd505fb6a7ac3f5e90d6782855ea86c175853` (Git blob SHA `41340c9f498926fdf7cae67c8f1e878f1d282108`): its actual `_match` implementation is exact maximum-cardinality one-to-one assignment followed by minimum total 3D distance, and the same implementation is present in post-run synchronization commit `7ae83aa139e7eaaf56940ccfada53310457975f9` and current working branch (blob SHA `03203f4e7f92470b652da6f49adb37cc3468281d`). Therefore the numeric V2 outputs are attributable to the exact matcher in the tested source; only the JSON metadata string is stale. This correction is source-inspected, not a new rerun. Marginal axis coverage is not joint 3D calibration; reachability remains UNKNOWN.

### C03 — dynamic planning, retreat and fail-closed supervision

Raw sources: `integrated/v3-planner-comparison.json`, `integrated/v3-dynamic-retreat.json`, and `integrated/v3-compound-fault-summary.json`.

- Paired planner: 200 scenarios / 50 families; static A* dynamic collisions 74/200 (0.370; Wilson 95% CI 0.306–0.439); time-expanded A* 0/200 (Wilson upper 0.01885), with exact future occupancy supplied as oracle.
- Retreat: 500 generic two-link DH-arm scenarios; 252/500 verified sampled retreats; 248/500 STOP_HOLD; 0 false-safe against a 50-subdivision sampled reference; 173 dense-reference collision scenarios. This is not continuous-time proof or product geometry.
- Compound-fault supervisor: 500 scenarios, 1,400 injected events, 500/500 fail-closed; no actuator commands. Synthetic state-vector logic only.

## 3. Visuals created in this audit

The three SVGs in this folder are **data-derived statistical result figures** generated from the recovered raw JSON values. They are not photographs, renderer plates, or new experiments.

- `C01_RAW_RESULTS_FIGURE.svg`
- `C02_RAW_RESULTS_FIGURE.svg`
- `C03_RAW_RESULTS_FIGURE.svg`

## 4. Remaining scientific and release gates

1. C01: execute the committed 3D plate generator on the exact compatible source tree; preserve per-panel seeds/configuration/hashes; do not substitute the 800-scene orthographic audit images.
2. C02: resolve the artifact/source matcher-version discrepancy and reconcile reported outputs; retain false proposals and poor raw uncertainty coverage.
3. C03: preserve oracle future-occupancy, generic-arm, sampled-reference and recovery-failure limitations.
4. All papers: independent clean-checkout reproduction, final citation-by-citation DOI audit, publisher/journal format checks, contributor approvals and declarations.
5. Promotion: obtain DOA-specific assigned-duty, time-window, grade-level, contribution-share and form evidence. The current PUI89 repository cannot establish those administrative facts.

**Audit decision:** recovered raw experiment JSON and historical artifact provenance are now documented; this does not change any manuscript to SUBMISSION-READY. C01/C02/C03 remain scientifically BLOCKED for journal submission; Promotion drafts remain CONDITIONAL pending eligibility and contribution evidence.
