# Historical Post-hoc Reanalysis of Retained Synthetic CI Artifacts — 2026-12-29 (superseded by the 2026-12-31 fresh-seed rerun)

## Historical snapshot notice

This report preserves the analysis of the earlier CI artifact and is retained for audit history only. Its metrics are superseded as current manuscript results by [INTEGRATED_RERUN_REPORT_2026-12-31.md](INTEGRATED_RERUN_REPORT_2026-12-31.md). Do not cite this report as the latest experiment.

## Provenance
- CI run: https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52489931567
- Artifact ID: `18131602879`
- Artifact ZIP SHA-256: `319635e19b14e28c3b260c2afec20abd2597101a663596dd691df3302a1d5016`
- Workflow merge commit: `0c0d85e0f68f3c397d0764255481f8e963961852` (includes source commit `301804beea3dd747623609fbb29e0869297c9900`).
- Analysis used 10,000 family-cluster bootstrap replicates where applicable and Python standard library only.
- **This is a post-hoc audit of retained raw outputs, not a new simulator campaign, preregistered experiment or independent reproduction.**

## Shared integrity
- Shared metadata: 5,000 records / 1,000 families; train 3,940, validation 550, test 510; split audit passed.
- Render manifest: 800 scenes; audit passed.
- A separate low-fidelity 2D palette smoke classifier scored perfectly on 74 known records, but is a trivial renderer fixture and not scientific evidence. The 3D nuisance benchmark below is the relevant pilot.

## Volume 1 — 3D appearance and OOD
Held-out set: 45 test families; 180 known-class scenes plus 45 unknown scenes.

| Ablation | Macro-F1 | 95% family-cluster interval | Known coverage | Accepted-known accuracy | Unknown rejection | Unknown false acceptance |
|---|---:|---:|---:|---:|---:|---:|
| RGB histogram | 0.606 | 0.551–0.654 | 0.889 | 0.644 | 0.556 | 0.444 |
| RGB moments | 0.569 | 0.486–0.647 | 0.956 | 0.581 | 0.556 | 0.444 |
| Combined | 0.562 | 0.493–0.626 | 0.894 | 0.596 | 0.556 | 0.444 |

Histogram illumination slices: low 70 scenes, macro-F1 0.748 (0.602–0.861); mid 77 scenes, 0.572 (0.462–0.668); high 78 scenes, 0.497 (0.385–0.584). Low occlusion: 70 scenes, 0.616 (0.473–0.736); higher occlusion: 155 scenes, 0.597 (0.526–0.663).

Tightening the validation-derived OOD threshold to 70% of its original value changed known coverage to 0.806, macro-F1 to 0.579 and unknown rejection to 0.644 (false acceptance 0.356). This is a post-hoc trade-off; the stored predictions do not retain raw labels for already-abstained known cases, so the sweep is one-way conservative tightening.

**Interpretation:** within-simulator discrimination is above the simple class-prior reference, but OOD rejection is weak and illumination sensitivity is material. Robustness/OOD hypotheses are not supported. Oracle instance-mask ROI and simplified image formation remain.

## Volume 2 — depth-only localization
Only the 29 held-out test families per condition were included in the bootstrap; train/validation rows were excluded.

| Condition | Precision (95% CI) | Recall (95% CI) | F1 (95% CI) | False proposals | Mean false proposals / family | Matched 3D error (95% family CI) |
|---|---:|---:|---:|---:|---:|---:|
| Nominal (σ=5 mm, dropout 5%) | 0.280 (0.238–0.323) | 0.900 (0.814–0.979) | 0.427 (0.372–0.481) | 139 | 4.79 | 0.141–0.159 m |
| Stress (σ=20 mm, dropout 25%) | 0.160 (0.139–0.181) | 0.883 (0.800–0.963) | 0.270 (0.239–0.302) | 279 | 9.62 | 0.152–0.174 m |

Raw depth-axis 95% marginal uncertainty coverage remained 0/54 nominal and 0/53 stress. Validation-calibrated marginal coverage was nominal x 54/54, y 53/54, z 54/54; stress x 52/53, y 52/53, z 48/53. Calibration used only 37 nominal and 44 stress matched validation targets per axis. These are marginal axis-wise results, not joint 3D calibration.

**Interpretation:** high recall does not compensate for low precision and many false proposals. Raw depth-axis uncertainty is invalid in this pilot; calibration is preliminary. Localization quality is not supported at a useful precision level. Product reachability remains UNKNOWN because the full boom/tool/stabilizer/mass/CoG/payload/soil model is absent.

## Volume 3 — paired dynamic planning and fail-closed campaigns
- Paired planner campaign: 200 scenarios / 50 families. Static A*: 77 dynamic collisions. Time-expanded A* with supplied exact future occupancy: 0 collisions, with and without waiting. Exact paired McNemar p = 1.32 × 10⁻²³.
- Waiting and no-wait variants had identical outcomes. The comparison is conditional on an **oracle future-occupancy schedule** and does not demonstrate real forecasting or uncertain occupancy.
- Dynamic retreat: 500 generic-arm scenarios; 166 sampled-reference collision scenarios; 248 verified retreats; 252 STOP_HOLD; zero false-safe cases against a 50-subdivision-per-interval sampled reference. Exact one-sided 95% upper bound for 0/500 is 0.00597.
- Compound faults: 500 scenarios, 1,426 injected fault events, 500/500 STOP_HOLD, zero false-safe outcomes, no actuator commands. Exact one-sided 95% upper bound for 0/500 is 0.00597.

**Interpretation:** fail-closed responses are supported only within the finite injected fault set and generic simulator. Retreat checking is sampled, not a continuous-time proof. Neither result is a product safety case, physical validation or standards compliance.

## Hypothesis status
| Volume | Decision |
|---|---|
| V1 | Partial support for simulator separability only; robustness/OOD not supported. |
| V2 | Localization-quality hypothesis not supported; reachability untested/UNKNOWN. |
| V3 | Supported only within this simulator/scenario set; general dynamic and physical safety not established. |

**No new confirmatory experiments were run in this post-hoc pass.** A new confirmatory campaign requires a new protocol version, untouched test families/scenarios and retained raw artifacts.
