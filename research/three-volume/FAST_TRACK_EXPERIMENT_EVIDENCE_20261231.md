# Fast-Track Experimental Evidence — 2026-12-31

**Canonical papers:** PUI89-PSP-C01 / C02 / C03  
**Branch:** `docs/full-research-article-standard-20261231`  
**Evidence commit audited:** `86e868c54d5026d4957b460bc746328acde99d3d`  
**Release decision:** software/synthetic and figure-lineage gates substantially improved; all three journal submissions remain **NO-GO**.

## 1. Current GitHub execution evidence

| Workflow | Run ID | Commit | Result |
|---|---:|---|---|
| Coconut Research CI | [52832901588](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52832901588) | `86e868c54d5026d4957b460bc746328acde99d3d` | SUCCESS |
| Automated Verification | [52832901586](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52832901586) | same | SUCCESS |
| Pitfall Detector | [52832901627](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52832901627) | same | SUCCESS |
| Three-Layer Security Baseline | [52832901581](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52832901581) | same | SUCCESS |

Coconut Research CI jobs all completed successfully, including:
- primary standard-library/regression/integrated campaigns;
- C01 paired palette seeds 20261232 and 20261233;
- C02 nominal/intermediate/stress seeds 20261232 and 20261233;
- C03 non-oracle predictor and interval campaigns seeds 20261231 and 20261232;
- fresh-runner clean-checkout replay, explicitly **not** independent third-party reproduction;
- deterministic six-figure regeneration check.

Primary CI artifact: [18275955888](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52832901588/artifacts/18275955888).  
C01 artifacts: [18275055718](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52832901588/artifacts/18275055718), [18275350850](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52832901588/artifacts/18275350850).  
C02 artifacts: [18274302721](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52832901588/artifacts/18274302721), [18274776758](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52832901588/artifacts/18274776758).  
C03 artifacts: [18275010984](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52832901588/artifacts/18275010984), [18274766443](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52832901588/artifacts/18274766443).  
Fresh-runner replay artifact: [18274572971](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52832901588/artifacts/18274572971).

## 2. Reproduced experimental results

### C01 — palette-shortcut intervention

Three paired seeds; 300 / 180 / 180 scene families; 98 held-out families total.

| Seed | Class-correlated histogram macro-F1 | Label-independent macro-F1 | Difference | Paired family-bootstrap 95% interval |
|---|---:|---:|---:|---:|
| 20261231 | 0.5073 | 0.1402 | 0.3671 | 0.2697–0.4664 |
| 20261232 | 0.6190 | 0.2091 | 0.4099 | 0.2850–0.5228 |
| 20261233 | 0.6625 | 0.2467 | 0.4158 | 0.3028–0.5258 |

All three paired intervals exclude zero. This is strong evidence that class-correlated hue is a shortcut in this renderer. It is a negative result for robust appearance-state recognition, not evidence of biological maturity classification.

**Still not passed:** label-independent morphology/texture generation, multiple fruits and orchard context, non-oracle detection instead of oracle ROI, broader unknown/OOD composition, and a new confirmatory split after renderer redesign.

### C02 — depth localization and uncertainty

Pooled family-cluster bootstrap over held-out scene families from the declared seed campaigns:

| Condition | Seeds | Held-out families | Precision (95% CI) | Recall (95% CI) | F1 (95% CI) | Mean centre error | p95 centre error | Raw z-axis 95% coverage |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Nominal 5 mm / 5% | 3 | 99 | 0.260 (0.243–0.278) | 0.851 (0.807–0.898) | 0.399 (0.375–0.422) | 0.1515 m | 0.2231 m | 0.006 |
| Intermediate 10 mm / 15% | 2 | 70 | 0.195 (0.177–0.213) | 0.849 (0.787–0.908) | 0.317 (0.291–0.343) | 0.1506 m | 0.2492 m | 0.000 |
| Stress 20 mm / 25% | 3 | 99 | 0.157 (0.145–0.170) | 0.887 (0.847–0.927) | 0.267 (0.249–0.286) | 0.1533 m | 0.2405 m | 0.017 |

False proposals: 472 nominal, 488 intermediate, 926 stress. Validation-only axis-wise correction raises marginal z-axis coverage but does not establish joint 3D calibration. Product-specific reachability remains **UNKNOWN**.

**Still not passed:** proposal selectivity/association, sensor-specification-grounded noise and calibration, joint 3D uncertainty calibration, expanded range/occlusion tests, frozen product geometry, and an independently validated reachability checker.

### C03 — non-oracle planning and collision screening

- Oracle comparator: static A* collided in 74/200 scenarios (37%); time-expanded A* had 0/200 only with exact future occupancy supplied.
- Non-oracle predictor: 400 scenarios across two seeds; predictor saw only two past observations. It collided in 148/400 (37%), exactly matching static A*; oracle comparator was 0/400. Mean forecast error 2.147 cells. The constant-velocity predictor did not improve the static baseline.
- Interval-bounded planar two-link screening: 480 scenarios; 1,000-step dense numerical reference; 298 COLLISION, 182 CERTIFIED_CLEAR, 0 UNCERTAIN_STOP, zero false-certified-clear outcomes. This is conditional on declared planar geometry and linear interpolation; dense sampling is not a mathematical oracle.
- Generic-arm retreat: 500 scenarios; 173 sampled-reference collision scenarios, 252 accepted retreats, 248 STOP_HOLD, 75 conservative stops, zero false-safe against the sampled reference. It is not continuous-time or product-robot proof.
- Compound-fault supervisor: 500 scenarios / 1,400 injected fault events; 500/500 STOP_HOLD, zero false-safe, and no actuator commands.

**Still not passed:** a calibrated predictor with uncertainty bounds and matched-information baselines; product-specific 3D geometry; continuous swept-volume proof for the actual robot; validated sensor/actuator/stopping-distance/base-stability models; independent safety-engineering review; and physical validation.

## 3. Figure lineage and checksum verification

The source manifest contains 21 raw JSON/JSONL SHA-256 entries across seven retained Actions artifacts. The seven original artifacts were downloaded and checked against the manifest; **21/21 raw-file digests matched**. One apparent mismatch during the audit was resolved: the C03 fault-summary digest refers to `v3-compound-fault-summary.json`, not the separate event-level `v3-compound-faults.jsonl`.

All six committed SVGs were independently read back from the GitHub commit and SHA-256 checked; **6/6 matched** the values recorded in the figure register. The deterministic generator also passed on both the primary and fresh-runner jobs.

A new `FIGURE_SHA256SUMS_20261231.txt` file and CI `sha256sum -c` step have now been added. Their run on the new documentation commit is pending; the already-completed regeneration and manual source/hash checks are recorded separately from that pending additional CI assertion.

## 4. Runner and dependency evidence

Captured on the successful primary CI run:
- Ubuntu 26.04.1 LTS;
- Linux `7.0.0-1024-azure`, x86_64;
- Python 3.11.18;
- `pip freeze --all`: pip 26.3.1 and setuptools 79.0.1 only;
- source commit `86e868c54d5026d4957b460bc746328acde99d3d`.

The research workflow pins checkout, setup-python and upload-artifact actions to immutable commit SHAs. The fast-track campaigns use Python standard-library modules only; repository-root optional dependencies are not installed by this workflow. Repository-wide dependency/SBOM/licence/origin-control review remains open.

## 5. References and publication gates

The three English manuscripts contain 8 / 11 / 14 references. A deterministic author-year heuristic found all journal-article references represented in their manuscript bodies; ISO corporate-author citations were checked separately. Publisher/index records were checked for 26 unique DOI-bearing works, and official ISO catalogue records were checked for ISO 12100:2010 and ISO 18497-1/-2/-3/-4:2024. The reference audit log was corrected for the C02 publication years: Fu et al. (2025), Zheng et al. (2024), and Hu et al. (2026). This is a targeted metadata audit, not independent human sign-off or a Crossref API export.

Still open:
- independent third-party reproduction;
- paper-specific scientific redesign and validation described above;
- repository-wide dependency SBOM, licence and ownership/control review under ZCOR-6;
- generated dataset/figure licence and author ownership declaration;
- final line-by-line DOI/reference and reuse-rights sign-off;
- confirmed author names/order, affiliations, ORCIDs, corresponding author, funding, conflicts, ethics and AI-use declarations;
- journal selection, current indexing/category/year verification, journal-specific formatting and no-mandatory-fee route confirmation.

**Final decision: NO-GO for journal submission for C01, C02 and C03.**
