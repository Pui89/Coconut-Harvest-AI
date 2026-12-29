

## Integrated pilot execution evidence — 2026-12-29

**GitHub Actions run:** [Coconut Research CI #52481289334](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52481289334)  
**Executed source commit:** `ca8fb3fb86aa828d6785fa6173381d625898f360`  
**Artifact:** `coconut-research-ci-evidence`, ID `18126574193`, SHA-256 `1f93d4c6084ecef2d54eb1af9f1195dff01bae5ea07563b5cce6892fcdcfb446`.

All steps completed successfully: repository regression suite, 5,000-record shared metadata generation/audit, existing V1/V2/V3 smoke suites, integrated V1/V2/V3 runners, and artifact upload. This is one clean CI checkout and a bounded exploratory run; it is not independent third-party reproduction or confirmatory evidence.

| Workstream | Pilot result | Remaining limitation |
|---|---|---|
| V1 — 3D appearance | 80 families / 400 scenes; train/validation/test = 270/70/60; 12 test families. Moments macro-F1 0.560 (95% family-cluster interval 0.437–0.685); histogram 0.517 (0.382–0.653); combined 0.468 (0.312–0.614). Best-ablation known coverage 0.938; unknown rejection 0.667. | Small test-family count; simulator-defined labels; oracle instance-mask ROI; low-fidelity renderer; no biological or field validation. |
| V2 — depth-only localization | 60 families / 15 test families. Nominal σ=5 mm, dropout 5%: P=0.320, R=0.939, F1=0.477, mean centre error 0.146 m, p95 0.187 m. Stress σ=20 mm, dropout 25%: P=0.163, R=0.879, F1=0.275, mean error 0.162 m, p95 0.228 m. | High recall but many false proposals (66 nominal, 149 stress). Raw depth-axis 95% marginal coverage was 0.0. Validation-only correction (8 nominal / 11 stress matched targets per axis) improved marginal coverage but is not joint 3D sensor calibration. No product robot geometry; reachability UNKNOWN. |
| V3 — paired dynamic-grid planners | 100 scenarios: static A* 38/100 dynamic collisions; time-expanded A* with/without waiting 0/100. | Time-expanded planners receive exact future occupancy (oracle); discrete grid only. |
| V3 — dynamic retreat verifier | 500 generic DH-arm scenarios; dense sampled reference flagged 166 collision scenarios; 248 retreats verified; 252 STOP_HOLD; 0 false-safe vs sampled reference; 86 conservative stops; 22,723 hazard pairs checked. | Generic two-link arm and sampled reference, not continuous proof. |
| V3 — compound faults | 500 scenarios; 1,426 injected fault events; 500/500 fail-closed STOP_HOLD; 0 false-safe; no actuator commands. | Synthetic state-vector supervisor only, not physical fault response. |

All six English/Thai working drafts now include these bounded results. They remain Draft B / **NOT APPROVED FOR SUBMISSION** pending larger frozen confirmatory experiments, independent reproduction, literature/novelty closure, final figures/tables and journal-specific checks.


## Manuscript figure package — 2026-12-29

Five data-derived SVG figures were added under `figures/` and referenced in all three English and Thai manuscripts. The figures visualize the same exploratory CI artifact cited above; they do not add new observations or change the scientific status of the pilot.
