# Independent Cluster-Statistics Reanalysis — 2 January 2027

**Status:** COMPLETED for reproducibility of the stored family-cluster interval algorithms and selected paired sensitivity analyses.  
**Input:** Original CI artifact 18270791114 (ZIP SHA-256 `a6563617092098646e0dbe01a428caed2c168e630690640c17061267d3a22b22`).  
**Method:** Independent Python standard-library implementation of the bootstrap algorithms found in the pinned source. No model, renderer, generator, planner or physical robot was rerun.

## 1. Reproduction of stored confidence intervals

All reproduced intervals matched the values stored in the raw artifact to numerical tolerance 1e-12.

### V1 — scene-family bootstrap (500 replicates)
| Feature | Recomputed macro-F1 95% interval | Stored interval | Match |
|---|---:|---:|---|
| RGB histogram | 0.435617–0.583832 | 0.435617–0.583832 | Yes |
| RGB moments | 0.493699–0.658050 | 0.493699–0.658050 | Yes |
| Combined | 0.461339–0.620568 | 0.461339–0.620568 | Yes |

The bootstrap excludes unknown records from the four-known-class macro-F1 estimand; unknown rejection is reported separately. The point-estimate and interval definitions must not be conflated.

### V2 — scene-family bootstrap (500 replicates)
All four intervals (precision, recall, F1, mean matched-centre error) were reproduced for both nominal and stress conditions.

| Condition | Metric | Recomputed 95% interval |
|---|---|---:|
| Nominal | Precision | 0.235294–0.299465 |
| Nominal | Recall | 0.800000–0.944444 |
| Nominal | F1 | 0.369811–0.448000 |
| Nominal | Mean centre error (m) | 0.143035–0.161381 |
| Stress | Precision | 0.128440–0.172619 |
| Stress | Recall | 0.809524–0.964912 |
| Stress | F1 | 0.223377–0.291457 |
| Stress | Mean centre error (m) | 0.138593–0.166724 |

### V3 — scenario-family bootstrap (2,000 replicates)
| Planner | Recomputed collision-rate 95% interval | Stored interval | Match |
|---|---:|---:|---|
| Static A* | 0.335–0.405 | 0.335–0.405 | Yes |
| Time-expanded A* with wait | 0–0 | 0–0 | Yes |
| Time-expanded A* without wait | 0–0 | 0–0 | Yes |

The time-expanded planners receive known future occupancy. These intervals quantify variation across generated scenario families only and do not represent real orchard collision risk.

## 2. Exploratory paired family sensitivity analyses

These paired resamples were added after the original run for sensitivity description; they were not preregistered confirmatory tests and are not multiplicity-adjusted.

### V1 feature-ablation differences
- RGB moments minus RGB histogram macro-F1: point difference 0.0682; paired family-bootstrap 95% interval −0.0110 to 0.1460.
- RGB moments minus combined features: point difference 0.0301; paired family-bootstrap 95% interval −0.0450 to 0.1014.

Both intervals include zero. Therefore the data do not establish a statistically clear superiority of RGB moments over the other feature sets in this held-out synthetic sample.

### V2 nominal versus stress
- Precision difference (nominal minus stress): 0.1148; paired family-bootstrap 95% interval 0.0821 to 0.1483.
- Recall difference: −0.0179; interval −0.1176 to 0.0909.
- F1 difference: 0.1493; interval 0.1032 to 0.1935.

This is a sensitivity comparison between the declared noise/dropout settings, not an independent field estimate. The same family identifiers permit paired resampling; no confirmatory causal claim is made.

## 3. V3 paired planner test and finite-sample bound
From the 200 paired dynamic-grid scenarios, there were 74 discordant cases in which static A* collided and time-expanded A* with wait did not, and zero discordant cases in the reverse direction. The two-sided exact McNemar/binomial p-value is (2/2^{74}=1.058	imes10^{-22}). This comparison remains conditioned on the time-expanded planner receiving known future occupancy.

For zero false-safe observations in 500 synthetic retreat scenarios, the exact one-sided 95% binomial upper bound is (1-0.05^{1/500}=0.005974). It is not a bound on real-world robot risk.

## 4. Interpretation and remaining limits
- Stored family-cluster bootstrap intervals are reproducible from raw artifact rows.
- V1 paired feature comparisons do not establish a clear best feature set; the oracle ROI and unknown false acceptance remain.
- V2 nominal/stress sensitivity confirms precision/F1 degradation under the stress configuration; recall intervals overlap substantially.
- V3's zero collision/false-safe observations are limited to oracle/sampled synthetic settings.
- No multiple-comparison-adjusted confirmatory claim is made across exploratory ablations or slices.
- No clean-checkout experiment rerun, independent external reviewer reproduction, real sensor calibration, physical robot, field data, or safety certification is supplied by this reanalysis.

**Statistical gate:** stored CI calculations reproduced. Full statistical integrity remains **HOLD** until the research team finalizes a preregistered confirmatory analysis plan, multiple-comparison policy, independent clean-checkout reproduction, and any required external validation.
