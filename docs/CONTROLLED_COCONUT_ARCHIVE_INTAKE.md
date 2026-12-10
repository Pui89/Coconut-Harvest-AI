# Controlled coconut archive intake — local audit

Use this after manually downloading a dataset archive from its identified source page. For Wave 1, the priority source is the Mendeley **Coconut tree crown** dataset (DOI: 10.17632/w4t73tvrf8.1). Its public record describes 400 RGB crown images at 512 × 512 pixels and displays CC BY 4.0; the published count and licence label are source metadata, not proof that the archive has been inspected or that each image is eligible for PUI89 training. See the [dataset page](https://data.mendeley.com/datasets/w4t73tvrf8/1).

## 1. Manual source and rights check

1. Open the original source page and confirm the dataset version, DOI, contributor, displayed licence and current access terms.
2. Download only through the source's normal public download control. Do not bypass sign-in, access controls, rate limits or terms.
3. Keep the original ZIP unchanged in a local/private evidence folder. Do not commit raw images or archives to the public repository unless redistribution rights have been separately confirmed.
4. Record retrieval date/time, original archive filename, byte size, source URL, creator, licence, attribution and commercial-use/training/derivative rights. Use `UNKNOWN` until each right is actually verified.

## 2. Read-only archive inventory

From the repository root:

```powershell
python tools/inspect_coconut_archive.py "C:\\path\\to\\coconut_dataset.zip" --output reports/coconut-wave1-archive-audit.json
```

The standard-library tool does not extract or modify the archive. It records archive SHA-256, image file paths, byte sizes, per-image SHA-256, supported dimensions (PNG/JPEG/BMP), exact-byte duplicates and suspicious archive paths. It has entry-count and uncompressed-size limits.

A non-zero exit code means the report contains findings that require review. Even a clean report is only an archive-integrity/inventory result.

## 3. Human review and training gate

- Inspect every candidate image at native resolution.
- Determine whether it contains on-tree coconut bunches and individually distinguishable fruit suitable for the intended task.
- Record tree/orchard/capture-session group identity where supported; keep every group wholly inside one split.
- Define and apply the four visible classes only with qualified human review. The source dataset is not described as pre-labelled with PUI89's four classes.
- Complete licence/attribution review, annotation QA, near-duplicate review and the existing dataset promotion gate before any training manifest is promoted.

The report intentionally sets `rights_review=not_completed`, `annotation_qa=not_completed`, `training_approved=false` and `training_ready=false`. The tool cannot approve rights, labels or model training.

## Evidence status

**IMPLEMENTED:** local ZIP inventory, file hashing, limited dimension parsing, duplicate-byte checks, unsafe-path flags, JSON report and unit tests.  
**NOT YET DONE:** actual Mendeley archive download, pixel inspection, annotation, rights approval, training promotion, model training or evaluation. No cloud GPU, paid service, GitHub Actions or deployment is required.
