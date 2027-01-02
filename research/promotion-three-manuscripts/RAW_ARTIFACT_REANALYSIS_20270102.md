# Independent Raw-Artifact Reanalysis — 2 January 2027

**Status:** COMPLETED for aggregation checks; NOT a fresh experiment rerun.  
**Input artifact:** GitHub Actions artifact 18270791114 from Coconut Research CI run 52820934589.  
**ZIP SHA-256:** `a6563617092098646e0dbe01a428caed2c168e630690640c17061267d3a22b22`  
**Run head SHA:** `0c7dd505fb6a7ac3f5e90d6782855ea86c175853`  
**Integrated source commit recorded inside artifact:** `567a4e1b8f269dfa977e555997c99b4413ae85e1` (merge commit whose second parent is the tested run SHA).  
**Method:** downloaded original ZIP, extracted raw JSON/JSONL, independently recomputed summary ratios from prediction and scenario records using Python standard library. Script and machine-readable output are included alongside this report.

## 1. Recomputed V1 — synthetic appearance classification

The raw prediction bundle contains 215 held-out records: 172 known-class records and 43 unknown records, from 43 held-out scene families. Recomputed from prediction rows:

| Feature | Known coverage | Accuracy among accepted known | Unknown rejection | Unknown false acceptance | Recorded macro-F1 with abstention |
|---|---:|---:|---:|---:|---:|
| RGB histogram | 0.7849 | 0.5778 | 0.6512 | 0.3488 | 0.5073 |
| RGB moments | 0.8198 | 0.6383 | 0.6279 | 0.3721 | 0.5755 |
| Combined | 0.7849 | 0.6222 | 0.6512 | 0.3488 | 0.5454 |

RGB moments family-cluster 95% interval for macro-F1 is 0.4937–0.6580 (500 family-bootstrap replicates as recorded in the artifact). The 0.3721 unknown false-acceptance rate is 16/43, not an acceptable open-set result for deployment. The ROI remains an oracle simulator instance mask; this is not end-to-end detection or biological maturity classification.

## 2. Recomputed V2 — depth-only localization

Ratios were recomputed from retained TP/FP/FN counts; geometric proposals and assignments were not regenerated.

| Condition | TP | FP | FN | Precision | Recall | F1 | Mean centre error | p95 error |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Nominal | 49 | 135 | 7 | 0.2663 | 0.8750 | 0.4083 | 0.1519 m | 0.2414 m |
| Stress | 50 | 280 | 6 | 0.1515 | 0.8929 | 0.2591 | 0.1524 m | 0.2405 m |

Raw marginal 95% axis coverage (x,y,z) is [0.816, 0.980, 0.020] nominal and [0.740, 0.880, 0.000] stress. Validation-only adjusted marginal coverage is [0.918, 0.980, 0.898] nominal and [0.980, 0.940, 1.000] stress. These are axis-wise marginal coverages, not joint 3D coverage. Robot product reachability remains UNKNOWN because critical arm/tool/stabilizer/mass/CoG/soil inputs are missing.

**Matching provenance reconciliation:** the integrated source file `research/three-volume/tools/run_v2_depth_stress.py` at source commit `567a4e1b8f269dfa977e555997c99b4413ae85e1` implements `_match` as exact maximum-cardinality one-to-one assignment followed by minimum total distance (bitmask dynamic programming). The JSON result's `matching` description still says “greedy one-to-one”; this is a stale hard-coded descriptor. The manuscript's explanation of this discrepancy is consistent with the source implementation, but the raw artifact metadata must remain disclosed. The reported metrics are from the run's stored counts and are not newly re-generated here.

## 3. Recomputed V3 — planning and safety campaigns

| Campaign | Raw-log recomputation | Interpretation |
|---|---|---|
| Static A* | 74/200 dynamic collisions; 0.370 | Static planning failed against dynamic occupancy in this synthetic campaign |
| Time-expanded A* without wait | 0/200 collisions | Uses supplied future occupancy schedule (oracle information) |
| Time-expanded A* with wait | 0/200 collisions | Uses supplied future occupancy schedule (oracle information) |
| Dynamic retreat | 252 RETREAT_VERIFIED_SAMPLED; 248 STOP_HOLD; 173 dense-reference collision scenarios; 0 false-safe among 500 | Generic DH arm; sampled reference, not continuous proof |
| Compound fault | 500/500 fail-closed; 1,400 injected fault events; 0 actuator-command scenarios | Synthetic supervisor state-vector test only |

For the retreat campaign, 75 scenarios were conservative stops despite no dense-reference collision. A zero observed false-safe count in 500 synthetic scenarios has a finite-sample exact one-sided 95% upper bound of approximately 0.00597; it does not imply zero real-world risk.

## 4. Artifact integrity

ZIP hash was recomputed and matches the recorded SHA-256. The machine-readable outputs used include:
- `integrated/v1-3d.json` SHA-256 `388e230b5ae253efd1496496b2a0fe467779c7f73ac36115be1e61cec6c2fb41`
- `integrated/v2-nominal.json` SHA-256 `5381bfcaa96ea272abfae1b1242a382aed6672f83cec2fea1132a82f4bcd519a`
- `integrated/v2-stress.json` SHA-256 `82e87ee47ab2c862ed2296cf4c5cf8dab907b1c4e47b81d820109b3a7d5ceda1`
- `integrated/v3-planner-comparison.json` SHA-256 `4b33d28248f40ae87c806af1b365fa51ab6884bd7299701dd3e19fdcd2825d17`
- `integrated/v3-dynamic-retreat.json` SHA-256 `97ab2174ada6a2d20ef3ebf3b9bc86f3755852bf777bf755382d4ab86d4a86cb`
- `integrated/v3-compound-faults.jsonl` SHA-256 `a766d611006ad5f0d3dae22f50a500359dca36f122e63ccab882e25e07a24c1d`

## 5. Limitations and final interpretation

This audit independently checks aggregation from raw artifact records. It does not re-run source experiments, render images, regenerate the 3D scenes, re-evaluate each geometric match, verify source-to-artifact execution inside an isolated environment, or prove the synthetic scenarios represent actual coconut orchards. It does not close the need for physical validation, product-specific geometry, authorship, permissions, benefit evidence, or HR eligibility.

**Result:** aggregation consistency checks completed for the retained outputs; all scientific and promotion claims remain bounded by the limitations above.
