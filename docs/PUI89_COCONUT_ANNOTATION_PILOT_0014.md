# PUI89 Coconut Annotation Pilot — Candidate 0014

Date: 2026-12-07
Status: **ANNOTATION QUEUED — NOT ANNOTATED / NOT TRAINING-APPROVED**

## Why candidate 0014 is first in the queue

The existing candidate review ledger marks candidate 0014 as a `positive_candidate` and `provisional_only`. Its review note reports multiple attached coconut clusters, with overlap and partial frond occlusion. This makes it a useful first manual detection/occlusion review candidate, not a confirmed gold-label image.

- File: `0014_1280px-Liberia_2C_Africa_-_panoramio__28272_29.jpg`
- Source page: https://commons.wikimedia.org/wiki/File:Liberia,_Africa_-_panoramio_(272).jpg
- Creator attribution recorded in the ledger: blk24ga
- Source page displays CC BY 3.0 Unported. Commercial reuse and adaptation are allowed subject to attribution and other licence conditions; preserve creator, source URL, licence link and modification notice.
- Camera metadata on the Commons page: Canon PowerShot G12.
- The existing local image manifest records 630,841 bytes and SHA-256 `29aaffd531cc03095e76b8afd66e27aeb808a7ae7ae5ef0a425408d4c00d695e`.

## Important byte-integrity caveat

The current Commons page describes a 2,736 × 2,736 original file of about 2.58 MB. The repository candidate filename indicates a 1280px derivative and the existing manifest records 630,841 bytes. Do not assume the local derivative is byte-identical to the Commons original. Verify which exact source rendition was used, retain its exact source URL and calculate/check SHA-256 against the local bytes before annotating. Do not overwrite or guess hashes.

## Annotation task — C02 first, C01 only if independently supported

### C02 detection / instance localization
- Draw a tight box or polygon around each individually distinguishable attached coconut.
- Do not draw a single box around an entire bunch if individual fruit boundaries are visible.
- Mark heavily occluded or ambiguous fruit as `NOT_ASSESSABLE`; do not infer hidden fruit.
- Record occlusion/visibility and reviewer confidence.
- Preserve image-native coordinates and record width/height.

### C01 maturity
- Do **not** assign one of the four PUI89 maturity classes from this image unless an expert can adjudicate each fruit from adequate evidence.
- The source is a single RGB image and does not establish harvest age, internal maturity, or independent maturity ground truth.
- If evidence is insufficient, use `UNKNOWN`; colour alone is not an acceptable maturity basis.

## Human review protocol

1. Verify exact file bytes, source rendition, source hash and attribution.
2. Open the original-resolution local image in the existing local annotator.
3. Create first-pass boxes/masks with annotator code and ontology version.
4. Have a second annotator independently review without seeing the first labels.
5. Adjudicate missed, duplicate, loose and incorrect boxes; preserve both original annotations and the adjudication note.
6. Update rights and candidate ledgers only after the evidence is complete.
7. Keep training promotion blocked until all repository gates pass and explicit experiment approval is recorded.

## Current status

| Gate | Status |
|---|---|
| Source page and creator recorded | RECORDED |
| CC BY 3.0 displayed on source page | SOURCE-VERIFIED; retain attribution |
| Commercial annotation rights | CONDITIONALLY COMPATIBLE with CC BY 3.0; exact rendition/source chain still needs confirmation |
| Exact local bytes / SHA-256 | NOT RE-VERIFIED in this task |
| Visual annotation | NOT STARTED |
| Independent review | NOT STARTED |
| Adjudication | NOT STARTED |
| C02 gold labels | 0 evidenced |
| C01 maturity labels | NOT APPROVED |
| Training | NOT APPROVED |

## Scope and governance

Documentation-only preparation. No image download, file import, real annotation, model training, dependency installation, Actions run, or main-branch change was performed. This document does not mark candidate 0014 as PASS or authorize training.
