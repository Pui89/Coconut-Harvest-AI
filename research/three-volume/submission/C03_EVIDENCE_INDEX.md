# PUI89-PSP-C03 — Experimental Evidence Index

**Manuscript:** `../manuscripts/VOLUME_3_MANUSCRIPT_EN.md`  
**Evidence class:** synthetic planner, retreat and supervisor campaigns only.  
**Submission status:** BLOCKED.

## Claim-to-evidence map

| Manuscript claim/result | Value currently reported | Primary source / traceability | Qualification |
|---|---:|---|---|
| Paired planner campaign | 200 scenarios / 50 hazard families | `tools/run_v3_planner_comparison.py`; `figures/v3_planner_collision_rate.svg` | Discrete grid; time-expanded planners receive exact future occupancy (oracle). |
| Static A* collision rate | 74/200 = 0.370; family-cluster interval 0.335–0.405 | Figure 4 and planner result JSON | Collision rate among paths found; preserve denominator. |
| Time-expanded A* | 0/200 collisions under exact oracle occupancy | Figure 4 and planner result JSON | Wilson upper 95% bound 0.0188; not a safety proof or non-oracle forecast. |
| Dynamic retreat campaign | 252/500 accepted; 248/500 STOP_HOLD | `tools/run_dynamic_retreat_campaign.py`; `figures/v3_dynamic_retreat_outcomes.svg` | Generic two-link DH fixture; dense temporal sampler is not continuous proof. |
| Retreat reference collisions | 173/500 | Figure 5 / campaign output | Sampled reference only; distinguish from STOP_HOLD outcomes. |
| Compound-fault campaign | 500/500 STOP_HOLD after 1,400 injected events | `tools/run_compound_fault_campaign.py`; Figure 6 | Supervisor logic only; no actuator commands and no physical response. |
| Separate event/recovery campaign | 122/122 injected faults detected; 14/18 recovery attempts succeeded | Retained integrated report / manuscript result table | Different campaign from the 500-scenario retreat and compound-fault campaigns; do not merge denominators. |

## Source implementation
- `tools/run_v3_planner_comparison.py` and its grid/time-expanded planner modules.
- `tools/orchard_hazard_3d.py` — deterministic 3D synthetic hazard schedule; oracle future schedule is explicit.
- `tools/run_dynamic_retreat_campaign.py` — generic two-link DH retreat verification with dense sampled reference.
- `tools/run_compound_fault_campaign.py` — synthetic state-vector fault injection and fail-closed supervisor.
- Figures: `v3_planner_collision_rate.svg`, `v3_dynamic_retreat_outcomes.svg`, `v3_compound_fault_outcomes.svg`.

## Visual evidence still required
Add reproducible hazard scenario snapshots, paired static/time-expanded trajectories, explicit collision examples, retreat accepted/STOP_HOLD cases, and fault-state transition traces. Existing plots are statistical summaries only and do not satisfy the visual plate requirement.

## Reproduction package required
Freeze exact source commit, scenario seeds/families, hazard schedules, planner configurations, robot fixture, fault event logs, trajectory samples, dense-reference settings, raw JSONL, stdout/stderr and hashes. Independent clean-checkout reproduction remains open.


## Recovered raw evidence — 2027-01-01
See [Recovered Experimental Evidence Audit](RECOVERED_EXPERIMENTAL_EVIDENCE_AUDIT_20270101.md) for the recovered Actions artifact ID, ZIP SHA-256, exact source/merge commits, raw JSON provenance, and cross-paper limitations.

**Data-derived result figure:** [C03 raw results figure](evidence_figures/C03_RAW_RESULTS_FIGURE.svg). This is a statistical plot from recovered raw JSON, not a new experiment or renderer image plate.
