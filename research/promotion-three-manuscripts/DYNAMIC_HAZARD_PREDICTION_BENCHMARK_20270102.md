# Observable Dynamic-Hazard Prediction Benchmark — 2 January 2027

**Status:** Completed supplementary synthetic benchmark. It is separate from the original CI V3 campaign.  
**Purpose:** Replace an oracle-only comparison with an observable-information baseline using two hazard observations and a constant-velocity predictor with validation-selected uncertainty inflation.

## Protocol
- 20×20 grid; robot start (1,10), goal (18,10); 30-step horizon.
- Predictor receives only hazard observations at t−1=(10,0) and t=0=(10,1).
- Four deterministic hazard motion patterns: constant velocity; slowdown after a turn time; reversal after a turn time; lateral deflection after a turn time.
- 50 scenario families × 4 variants = 200 scenarios.
- Family-disjoint split: 10 validation families (40 scenarios), 40 test families (160 scenarios).
- Compare static A*, predicted time-expanded A* with wait and Chebyshev uncertainty inflation, and oracle time-expanded A* with true future occupancy.
- Tune the smallest uncertainty radius with zero validation collisions; selected radius = 2 cells.
- A* checks both cell occupancy and edge-swap conflicts. Test outcomes are evaluated against actual future hazard trajectories.

## Validation selection

| Inflation radius | Predicted collisions / 40 | Mean path length |
|---:|---:|---:|
| 0 cells | 4 | 18 |
| 1 cell | 2 | 20 |
| 2 cells | 0 | 22 |
| 3 cells | 0 | 24 |

Radius 2 was selected as the shortest-path option among radii with zero validation collisions.

## Held-out test results

| Planner | Actual collisions / 160 | Collision rate | Wilson 95% interval | Mean path length |
|---|---:|---:|---:|---:|
| Static A* | 88/160 | 0.550 | 0.473–0.625 | 17.00 |
| Predicted time-expanded A* | 0/160 | 0.000 | 0.000–0.023 | 22.00 |
| Oracle time-expanded A* | 0/160 | 0.000 | 0.000–0.023 | 17.55 |

For zero predicted collisions in 160 test scenarios, the exact one-sided 95% binomial upper bound is 0.01855. The predicted hazard trajectory RMSE is 6.59 grid cells, maximum error 19 cells; the uncertainty inflation is therefore doing substantial conservative work. Predicted planning incurs five extra steps on average compared with the static shortest path and 4.45 extra steps compared with oracle planning.

## Interpretation
This experiment demonstrates a minimal observable-information time-expanded planner and validation-selected uncertainty inflation. It reduces collisions in this controlled benchmark compared with static A*, at the cost of longer paths. It does not show that constant-velocity prediction is generally safe: the benchmark has only one hazard, no sensor noise/occlusion, no robot dynamics, and four scripted motion patterns. The validation and test sets are family-disjoint but share the same four motion-pattern types and turn-time range. The oracle planner is a non-deployable upper bound.

The result is separate from the original V3 CI campaign and must not be pooled with its metrics. It is not an orchard, robot, human/animal interaction, braking, or certification result.

## Reproduction
```bash
python tools/run_dynamic_hazard_prediction_benchmark.py <output.json>
```
The script emits 160 held-out per-scenario records, validation radius sensitivity, summary metrics and limitations. No external model or paid service is used.
