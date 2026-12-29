# Coconut real-image ingestion v1.0

The local-only intake tool `tools/coconut_image_ingest.py` preserves original image bytes without resizing or re-encoding, computes SHA-256, verifies image decoding, records dimensions/format/byte size and appends a complete row to the existing project manifest. Files are stored content-addressed under `data/real_images/original/<sha256>.<ext>`.

Example:
```powershell
python tools/coconut_image_ingest.py --source "incoming/tree.jpg" --manifest data/coconut_real_image_test_set_v1.csv --image-root data/real_images --record-id IMG-0006 --source-url "https://source.example/page" --creator "Creator name" --license "CC BY-SA 4.0" --license-url "https://creativecommons.org/licenses/by-sa/4.0/" --attribution "Creator, title, licence" --rights-decision PENDING
```

Intake defaults to PENDING and training_approved=false. The tool does not download from URLs, decide legal rights, assign biological maturity, or promote a record automatically. Training approval requires explicit APPROVED, an allowlisted licence, named rights reviewer, split_group and fixed split. Even then, the independent dataset forensics gate and human visual rights review must run before training. Keep original source-page evidence and do not modify the stored original. The 100 MiB intake limit and supported image formats are explicit guardrails.

Do not place private or personal images into a public repository. Store any sensitive originals locally and do not commit image bytes unless the project owner has confirmed the licence and intended public distribution.
