# Non-Oracle 2D Render Segmentation Audit — 2 January 2027

**Status:** Completed exploratory supplementary audit.  
**Dataset:** Separate 800-scene 2D toy-render audit in CI artifact 18270791114.  
**Not part of:** the primary 3D integrated V1 experiment. Do not pool these metrics with the 3D V1 results.

## 1. Purpose
The primary 3D V1 classification run uses simulator instance masks as an oracle ROI. This supplementary audit tests whether a simple detector/segmenter can find the fruit region from RGB alone in the separate 2D renderer audit. The instance mask is used only for supervised training and evaluation; it is not supplied to the predictor at inference.

## 2. Protocol
- 800 RGB images and binary instance masks from the retained render artifact.
- Family-disjoint split: 635 train images / 127 families; 85 validation / 17 families; 80 test / 16 families.
- Pixel model: diagonal Gaussian RGB likelihood ratio for fruit versus background, with balanced class priors.
- Training sampling: all fruit pixels and every fifth background pixel, deterministic.
- Inference: RGB pixels only, threshold the log-likelihood ratio, then 8-connected component extraction.
- Validation selects the likelihood-ratio threshold and minimum component area. Selected settings: threshold 8 and minimum component area 4 pixels.
- Object detection match: predicted component counts as a true positive when IoU with the single simulator object mask is at least 0.5.
- No real images, pretrained models, external AI models, or oracle masks at inference.

## 3. Results

| Held-out test metric | Result |
|---|---:|
| Test images / families | 80 / 16 |
| Object TP / FP / FN | 80 / 0 / 0 |
| Object precision / recall / F1 | 1.000 / 1.000 / 1.000 |
| Pixel TP / FP / FN | 22,622 / 4,791 / 0 |
| Pixel precision / recall / F1 | 0.825 / 1.000 / 0.904 |
| Pixel IoU | 0.825 |

Validation object detection was also 85/85 TP with no FP/FN. The high object-level score is not evidence of a strong agricultural detector; it indicates that the 2D renderer's fruit/background colours and geometry are highly separable by a simple pixel model. Pixel IoU is lower, reflecting boundary and background errors.

## 4. Interpretation
This supplementary run provides a non-oracle RGB-only detector/segmenter for the 2D toy-render audit. It does **not** remove the oracle ROI limitation from the primary 3D integrated V1 experiment, because the two renderers and datasets differ. The perfect object-level score is a warning that the 2D toy renderer is too easy for meaningful claims about real orchard detection. The correct scientific use is to disclose this result and use it to justify richer 3D morphology, texture, background, lighting, occlusion and sensor modelling—not to claim field readiness.

The primary V1 result remains unchanged: 3D RGB-moments macro-F1 0.5755 with unknown false acceptance 0.3721 and oracle instance-mask ROI. This 2D audit must be presented separately.

## 5. Reproduction and input provenance
```bash
python tools/run_non_oracle_2d_segmentation_audit.py <extracted-artifact-dir> <output.json>
```
Input artifact ZIP SHA-256: `a6563617092098646e0dbe01a428caed2c168e630690640c17061267d3a22b22`

Input file SHA-256:
- `rendered/render_manifest.json`: `bd40f65964dc2ef2e776b182b3ff73aec7c3760a33ff9f6c85eddd8f394bd4ca`
- `appearance-scenes.jsonl`: `8644a7ea608c67abaa53d1c690d0a5eb90b5fe8b59aedcfd451a90176ac32224`
- `render-audit.json`: `d2a8405611521427aa5322a448afc5c31d1c4ff17f31b94739fda178d3a89550`

Local environment: Python 3.13.5, NumPy 2.3.5, Pillow 12.3.0. The script verifies every RGB/mask file hash against the render manifest and checks family-split isolation before fitting.

## 6. Limitations
- Separate 2D toy renderer, not the 3D integrated V1 experiment.
- Renderer uses simple shapes and class-dependent synthetic colours.
- No real orchard imagery, calibrated camera, natural background, cultivar or season variation.
- Diagonal Gaussian pixel classifier is a simple baseline, not a neural detector.
- Perfect object-level detection on this renderer demonstrates simulator separability, not real-world generalization.

**Conclusion:** non-oracle segmentation is implemented and tested for the separate 2D render audit. The primary 3D V1 oracle-ROI limitation remains disclosed and unresolved.
