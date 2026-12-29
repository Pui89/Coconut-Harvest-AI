# Real-image learning pipeline — Coconut Harvest AI

Status: implementation added; real-image training is NOT RUN and remains blocked by the current dataset gate.

## Implemented

The local Python pipeline in tools/coconut_real_image_ssl.py performs rights-gated self-supervised contrastive representation learning on actual image files. It admits only records with explicit APPROVED rights, training_approved=true, source URL, creator, license URL, local bytes, matching SHA-256, split group, and fixed train/validation/test split. It rejects unsafe paths, missing files, hash mismatches, incomplete provenance, unapproved records, and split-group leakage.

The encoder is initialized from random weights. Training uses two augmented views of each real image and an NT-Xent contrastive objective. It uses no pretrained weights, external downloads, synthetic images, human labels, pseudo-labels, paid API, or cloud GPU. It writes a local model checkpoint and a JSON report with run configuration, image hashes, split membership, manifest digest, and loss history.

This is representation pretraining, NOT a coconut maturity classifier. It cannot substantiate Precision/Recall/F1, biological maturity, harvest readiness, or field performance. These require independently established ground truth and separate supervised evaluation. Model-generated pseudo-labels are never ground truth.

## Run locally

First run the fail-closed dataset audit:
python tools/coconut_real_image_ssl.py --manifest data/coconut_real_image_test_set_v1.csv --image-root data/real_images --output artifacts/real_image_ssl --audit-only

Only after enough approved images exist in all three splits:
python tools/coconut_real_image_ssl.py --manifest data/coconut_real_image_test_set_v1.csv --image-root data/real_images --output artifacts/real_image_ssl --epochs 50 --batch-size 16 --seed 8903

No image is downloaded automatically. Obtain each image under documented rights, preserve original bytes, record SHA-256, and group images from the same source asset/tree/orchard/burst into one split. Validation and test images are never used for gradient updates.

## Current status and founder cost

The existing candidate register has five image records; the last audit found zero eligible. Consequently no real-image training run is claimed. This pipeline uses local CPU (CUDA optional), open-source software, no paid compute, no paid model/API, no annotation vendor, and no pretrained-weight license. It does not remove the cost of rights-cleared representative images, independent labels if a supervised maturity claim is required, camera calibration, or field validation.

## Factory handover gates

1. Rights-cleared real image set with per-file provenance and verified hashes.
2. Grouped train/validation/test split without tree/orchard/source leakage.
3. Run and archive the self-supervised checkpoint and report.
4. Define independent biological maturity ground truth if maturity classification is a product requirement; colour alone is insufficient.
5. Validate the frozen encoder on a separate real-world test set and target hardware.
6. Verify camera, lens, lighting, compute, thermal, vibration, ingress, serviceability, and maintainability in the physical system.

The factory package must state the actual gate status and must not claim training, accuracy, or maturity detection before evidence exists.
