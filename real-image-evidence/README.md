# Real-image evidence and reproducible perception

**Goal:** a small, high-quality, rights-cleared real-image set—not decorative project images.

## Current gate

This PR adds the evidence and integrity workflow only. The manifest starts empty. Therefore the image count is **0 accepted**, and no AI perception result is claimed.

## Acceptance rules

For every image, record its exact source page and direct file URL, creator, license identifier and canonical license URL, required attribution, capture date, local evidence file (saved license/source-page capture), SHA-256, labels and split. Mark `commercial_use_verified: true` only after a human has checked the source's terms and the specific asset. Mark `third_party_rights_review: "clear"` only after checking privacy/personality, trademark, property and other embedded rights. The validator intentionally blocks unverified, missing, non-commercial, ND, unclear or unsupported licenses.

Allowed license identifiers for this conservative gate: `CC0-1.0`, `CC-BY-4.0`, `CC-BY-2.0`, or `PUBLIC-DOMAIN` with source-specific proof. Attribution must be retained when required. A dataset's general license does not automatically clear each underlying image.

## Repeatable local procedure

1. Put a small set of real files under `real-image-evidence/images/` (do not commit until rights evidence is reviewed).
2. Complete `manifest.json` and retain source/license evidence under `real-image-evidence/rights-evidence/`.
3. With a local Python 3 standard library only, run:

   ```bash
   python real-image-evidence/verify.py --write-hashes
   python real-image-evidence/verify.py
   ```

4. Run an already-installed local model without downloading weights. The predictor command must include `{image}`; `{id}` is optional:

   ```bash
   python real-image-evidence/verify.py --predict-command "python path/to/local_predict.py --image {image}"
   ```

   Outputs are written to `real-image-evidence/runs/predictions.jsonl` and include image ID, hash, command, output and exit code. For a formal benchmark, also pin model name/version, weights SHA-256, preprocessing, threshold, hardware/runtime and ground-truth annotation version in the run record.

## Product-specific image focus

coconut-maturity-4-stage. Use real sensor/camera imagery relevant to the product's target environment; exclude renderings, promotional images and unrelated images. Coconut maturity must use the project's four expert-defined classes, not color-only assumptions.

## Status

- Source/license verified: **0**
- Hash-verified real images: **0**
- AI perception runs on accepted real images: **0**
- Physical prototype validation: **not established by this workflow**
