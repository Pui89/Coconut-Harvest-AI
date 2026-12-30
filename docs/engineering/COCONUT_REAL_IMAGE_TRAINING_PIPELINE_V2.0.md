# Real-image SSL training pipeline v2.0

This supplements v1.0; it does not change the rights gate or imply a real model has been trained. Use `tools/coconut_dataset_forensics.py` first, visually review near-duplicate flags, and keep all images from one tree/orchard/burst/source asset in one split. Then use `tools/coconut_real_image_ssl_v2.py --audit-only` to verify the training manifest.

## Train and resume
```powershell
python tools/coconut_real_image_ssl_v2.py --manifest data/coconut_real_image_test_set_v1.csv --image-root data/real_images --output artifacts/real_image_ssl_v2 --epochs 50 --batch-size 16 --image-size 160 --seed 8903
python tools/coconut_real_image_ssl_v2.py --manifest data/coconut_real_image_test_set_v1.csv --image-root data/real_images --output artifacts/real_image_ssl_v2 --epochs 100 --batch-size 16 --image-size 160 --seed 8903 --resume --export-encoder
```
The second command resumes from the last saved epoch and trains to 100 total epochs. Resume is blocked if the manifest digest, seed or image size changes. The checkpoint stores model/optimizer state, completed epoch, history, RNG states and training hashes. Save the exact manifest and source image files with the run.

## Edge export
Exports an encoder-only PyTorch state file and attempts ONNX export. ONNX requires a compatible `onnx` package; if unavailable, the PyTorch encoder is still written and the report records ONNX as not exported. The export is an encoder feature extractor, not a production classifier. Edge runtime integration, quantisation, calibration, latency/power/thermal and target-device validation remain separate gates.

## Scientific limits
Self-supervised representation learning does not train a maturity classifier and has no maturity labels. Validation/test splits are held out from gradient updates but no maturity score can be computed without independent biological truth. Never describe this as harvest-ready AI.
