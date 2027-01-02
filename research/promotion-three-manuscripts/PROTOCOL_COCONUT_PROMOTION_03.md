# Experiment Protocol — COCONUT-PROMOTION-03
**Protocol basis:** `research/three-volume/EXPERIMENT_PREREGISTRATION_AND_EVALUATION_MATRIX.md` and `PROTOCOL_AMENDMENT_2026-12-31.md`  
**Execution evidence:** Coconut Research CI run 52820934589; artifact 18270791114; integrated source commit 567a4e1b8f269dfa977e555997c99b4413ae85e1.  
**Status:** Existing simulation campaigns documented; no physical safety validation.

## Research object and estimand
Fail-closed planner/supervisor decisions under specified synthetic orchard hazards and injected state-vector faults. Each campaign has a distinct scenario definition and denominator; campaigns must not be pooled.

## Frozen commands
Dynamic-grid comparison:
`python research/three-volume/tools/run_v3_planner_comparison.py --scenarios 200 --seed 20261231 --output /tmp/coconut-ci/integrated/v3-planner-comparison.json`

Dynamic retreat:
`python research/three-volume/tools/run_dynamic_retreat_campaign.py --count 500 --seed 902 --output /tmp/coconut-ci/integrated/v3-dynamic-retreat.json`

Compound fault:
`python research/three-volume/tools/run_compound_fault_campaign.py --count 500 --seed 20261231 --max-faults 4 --output-jsonl /tmp/coconut-ci/integrated/v3-compound-faults.jsonl --summary /tmp/coconut-ci/integrated/v3-compound-fault-summary.json`

Additional separate campaigns in the same CI:
`python research/three-volume/tools/fault_campaign.py --count 140 --seed 20261231 --output /tmp/coconut-ci/volume3-fault-campaign.jsonl`
`python research/three-volume/tools/run_grid_safety_campaign.py --count 120 --seed 20261231 --output /tmp/coconut-ci/volume3-grid-campaign.jsonl`

## Campaign results
- Paired dynamic grid: static A* 74/200 collisions (0.370); time-expanded A* 0/200 with and without wait. Time-expanded variants receive known future occupancy (oracle input).
- Grid hazard/fault: 120 scenarios; 42 dynamic hazards; 48/48 injected faults detected; 28 STOP_HOLD and 14 verified replans; no recorded grid collision/exclusion violation/false-safe under the campaign's abstract definitions.
- Fault/recovery: 140 scenarios; 122/122 faults detected; 126 safe stops; 14/18 recovery attempts successful. Four unsuccessful recoveries remain in the result.
- Dynamic retreat: 500 generic DH-arm scenarios; 252 sampled retreats verified; 248 STOP_HOLD; 173 dense-reference collision scenarios; 75 conservative stops; zero false-safe against sampled reference.
- Compound fault: 500 scenarios; 1,400 fault events; STOP_HOLD 500/500; zero actuator-command scenarios.

## Safety interpretation
The time-expanded planner is not a deployable predictor because it receives future occupancy in advance. The retreat verifier is sampled, not a continuous collision proof. Generic DH geometry is not a product robot. Zero observed false-safe events are finite-sample simulation results, not a real-world risk guarantee. No physical braking, base stability, payload, actuator latency, perception, human/animal interaction, or certification was evaluated.

## Reproduction and evidence
Use the exact commands and pinned source commit. Preserve per-scenario logs, all unsuccessful recoveries, planner inputs, decisions, verifier settings, and hashes. The raw artifact was independently re-aggregated; no new planner or physical experiment was run. See `RAW_ARTIFACT_REANALYSIS_20270102.md`.

## Deviations / limitations
This file maps an executed synthetic campaign; it is not a post-hoc preregistration. The original protocol amendment was recorded before the fresh-seed CI campaign. Results remain exploratory and simulator-bounded.


## Supplementary observable dynamic-hazard prediction benchmark — post-CI extension
A separate 20×20 grid experiment was run using only two observations of the moving hazard at t−1=(10,0) and t=0=(10,1). A constant-velocity predictor generated future occupancy, expanded by a Chebyshev uncertainty radius selected on validation. Fifty scenario families with four scripted motion variants each were split by family into 10 validation families (40 scenarios) and 40 test families (160 scenarios). Radius 2 was selected as the shortest radius with zero validation collisions. Held-out static A* collided 88/160; predicted time-expanded A* 0/160; oracle time-expanded A* 0/160. Predicted mean path length was 22 steps versus 17 static and 17.55 oracle. This is an additional exploratory synthetic benchmark, not part of the original CI run or a preregistered confirmatory campaign. The oracle still receives true future occupancy. Full report/raw logs/script are in README.
