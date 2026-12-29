# Coconut Harvest AI — GPT Execution Report

**Date:** 29 December 2026  
**Branch:** `gpt/coconut-harvest-ai-engineering-improvements`

## Executed locally
- Committed GPT implementation tests: **10 passed**; combined local validation workspace: **21 passed** (includes 11 additional local checks).
- C01 synthetic crops: 320 (80/class), seed 8901; 64 held-out synthetic test scenes.
- C01 synthetic metrics: accuracy 0.7500 (UNKNOWN counted as error); macro P/R/F1 0.890476/0.750000/0.786729; micro P/R/F1 0.872727/0.750000/0.806723; UNKNOWN 9/64 = 14.0625%.
- C02 synthetic geometry Auto-GT: 120 scenes, seed 8902; 104 nominal, 7 depth-dropout, 5 stale-timestamp, 4 calibration-missing. Fault cases withhold estimated XYZ. A Gazebo SDF orchard/camera scene and static model-pose GT manifest were added and XML-parsed; no robot reachability labels generated.
- Rights audit: 5 candidate records, 0 metadata-gate passes, 0 training-approved; all HOLD.
- Mechanical sensitivity sweep: 9 scenarios (10/15/20 m x three assumed square hollow sections).
- OpenSCAD 2021.01: conceptual STL exported locally; 2D DXF exported locally and a schematic editable DXF committed. The local OpenSCAD DXF parsed with 70 entities. STL: 1,332 faces, bounds ~8.09 x 4.20 x 20.78 m, non-watertight; concept only.
- Planner/IK fail-closed tests: no waypoints or random IK solutions released.

## C01 synthetic confusion matrix
Rows=simulator truth; columns=prediction.

| Truth | young_green | mature_green | yellow | brown_aging | UNKNOWN |
|---|---:|---:|---:|---:|---:|
| young_green | 8 | 5 | 0 | 0 | 3 |
| mature_green | 0 | 16 | 0 | 0 | 0 |
| yellow | 2 | 0 | 8 | 0 | 6 |
| brown_aging | 0 | 0 | 0 | 16 | 0 |

Synthetic labels are exact only for the rendered appearance parameters. This is not biological maturity ground truth, a trained neural model or real-orchard accuracy.

## 20 m screening case
Uniform 20 m cantilever, 250 x 250 x 10 mm hollow section, steel-like E=200 GPa/density 7,850 kg/m³, 50 kg tip mass, 800 kg base and 2 m outrigger half-span:
- boom mass 1,507.2 kg;
- root moment 157.7 kN·m;
- nominal stress 213.5 MPa;
- elastic tip deflection 0.872 m;
- restoring/overturning ratio 0.100 vs 1.5 screening target;
- **FAIL_SCREENING_ONLY**.
This omits wind, dynamics, telescopic overlap, joint flexibility, fatigue, buckling, soil and tolerances. Not a rated design.

## Blocked / not executed
- No real-image C01 training/evaluation: no approved images or independent valid real-image truth.
- No ROS 2/Gazebo run: neither runtime installed.
- No FreeCAD runtime: no native FreeCAD or STEP AP242 release.
- No supplier/MPN/origin/price evidence; all 25 BOM lines TBD/HOLD.
- No physical prototype, orchard test, harvesting test or safety certification.
- Full existing repository test suite was not run; 11 passes cover the GPT-added local implementation tests only.

## Reproduction commands
```bash
PYTHONPATH=src:. pytest -q tests/test_coconut_gpt_implementation.py
python tools/coconut_auto_gt.py --output out --seed 8901 --samples-per-class 80 --c02-scenes 120
python tools/coconut_rights_audit.py --manifest data/coconut_real_image_test_set_v1.csv --root . --output out/rights_audit.json
python tools/coconut_mechanical_feasibility.py --output out/mechanical_sensitivity.csv
openscad --export-format asciistl -o out/concept.stl cad/coconut_harvester_concept.scad
openscad -o out/elevation.dxf -D 'export_2d=true' cad/coconut_harvester_concept.scad
```
