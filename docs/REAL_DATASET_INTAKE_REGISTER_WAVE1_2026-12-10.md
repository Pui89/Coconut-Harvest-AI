# Coconut Harvest AI — Real Dataset Intake Register, Wave 1

**Review date:** 2026-12-10  
**Repository:** `Pui89/Coconut-Harvest-AI`  
**Purpose:** Screen publicly documented real-image datasets for no-cost, commercial-use-compatible intake. This register is a source-screening record, not proof that files were downloaded, image pixels were inspected, labels were approved, or any dataset is ready for training.

## Executive decision

The source pages reveal several useful real-image candidates, but **none is promoted to training-ready by this review**. The strongest first candidate is the Mendeley **Coconut tree crown** collection (400 real RGB crown images, 512 × 512, CC BY 4.0). It is relevant to on-tree crown context and harvesting-scene research, but its public description does not establish four-class fruit labels or instance annotations.

The first wave is therefore:

1. Prioritise the 400-image Coconut tree crown archive for a controlled local intake and visual audit.
2. Keep the Tender Coconut archive as an annotation-pipeline/sample-diversity pilot only; its description says 125 views are of **one tender coconut**, so those views are one specimen group, not 125 independent examples.
3. Keep RawRipe as a supplementary two-state fruit-classification candidate only. The repository says its original image dataset is available through IEEE Xplore and the GitHub repository contains structure/conversion scripts, not the original image archive.
4. Hold the Roboflow 908-image coconut detection dataset until the contributor/source provenance and archive contents are independently reviewed.

**Current training eligibility remains 0 approved candidates** in the latest dated repository readiness snapshot. This review does not change any rights ledger, annotation QA flag, or training approval.

## Candidate register

### CH-EXT-001 — Coconut tree crown (priority intake)

- Source: https://data.mendeley.com/datasets/w4t73tvrf8/1
- DOI: `10.17632/w4t73tvrf8.1`
- Contributor: Divyanth L G.
- Institution shown: Indian Institute of Technology Kharagpur.
- Publicly described content: 400 RGB images, 512 × 512 pixels, captured during a harvest season in a commercial coconut plantation; ground-based DSLR capture near the trunk; different elevations, angles and natural-light conditions.
- Licence displayed on the dataset page: **CC BY 4.0**.
- Screening: **PASS — source page and licence label identified. CONDITIONAL — archive/file-level intake and suitability review not complete.**
- PUI89 use: strong candidate for palm-crown scene context, visible bunch discovery and annotation workflow development. Not a pre-labelled four-class maturity dataset; no four-class labels or per-fruit masks are claimed by the source description.
- Required before promotion: retrieve archive from the source page; record exact retrieval date, archive filename/size, file count, file hashes, image dimensions, source attribution and licence copy; inspect native-resolution images; group images by tree/capture session where identifiable; annotate only visible, consistently separable fruit; complete independent human QA and split-leakage audit.
- Do not claim 400 approved training examples. The 400 is the source's reported image count only.

### CH-EXT-002 — Tender Coconut Dataset

- Source: https://data.mendeley.com/datasets/7gsnxrrfkr/1
- DOI: `10.17632/7gsnxrrfkr.1`
- Contributors: Saranitaa Saranitaa M, Shiva Priyadharshanya, Sulakshana Devi, Balasubramaniam V, Krithika K M.
- Institution shown: Sri Ramakrishna Institute of Technology, Coimbatore, Tamil Nadu, India.
- Publicly described content: 125 views (top/front/back/right/left and other angles) of **one tender coconut**.
- Licence displayed: **CC BY 4.0**.
- Screening: **PASS — source page and licence label identified. HOLD — not suitable as an independent training/evaluation set.**
- PUI89 use: controlled pipeline smoke-test, image-review UI testing, viewpoint/appearance exploration, and annotation-policy development only, subject to file inspection.
- Critical split rule: all views of this single physical coconut must share one group ID and remain in one split. Never distribute views of the same coconut across train/validation/test. Do not describe this as 125 independent coconuts or as representative of mature on-tree bunches.
- Required before any use: inspect archive contents and verify that the downloaded files match the source description; preserve creator attribution and licence; record specimen-group identity.

### CH-EXT-003 — RawRipe fruit maturity dataset (coconut subset)

- Source repository: https://github.com/ai-agriculture-circuits-and-systems/RawRipe
- Original paper/dataset access reference: https://ieeexplore.ieee.org/document/9589215
- Public repository description: 1,630 real RGB fruit images across ten fruit types; coconut subset reported as 72 raw and 78 ripe images. The README describes image-level classification labels and a CC BY 4.0 licence.
- Availability limitation stated by the repository: original dataset is available through IEEE Xplore; the GitHub repository hosts directory structure and conversion scripts only.
- Screening: **CONDITIONAL — repository licence and task metadata identified. HOLD — original image archive and image-level rights/access not independently verified.**
- PUI89 use: possible supplementary two-state coconut-fruit classification research if the original archive is lawfully accessible at no cost and the image rights are confirmed. Not an on-tree detection dataset and not equivalent to PUI89's four visible classes (Young Green, Mature Green, Yellow, Brown).
- Required before intake: verify original archive access terms and image licence; obtain the original data without bypassing access controls; record file hashes and provenance; inspect whether images are detached fruit or on-tree scenes; keep the source's raw/ripe labels separate from PUI89 labels unless qualified review establishes a valid mapping.
- Do not train on repository code/annotations as if the original image files were included.

### CH-EXT-004 — Roboflow Universe coconut object-detection dataset

- Source: https://universe.roboflow.com/fruit-mtdup/coconut-a5ecn
- Contributor shown: `fruit`.
- Public listing: 908 images, one dataset version, one class (`coconut`), object-detection task.
- Licence displayed by Roboflow: **CC BY 4.0**.
- Public project description: not provided.
- Screening: **CONDITIONAL — platform licence label identified. HOLD — source provenance and archive/image contents not sufficiently documented.**
- PUI89 use: potentially useful for generic coconut-object detection and annotation workflow testing, not for four-class maturity recognition without new human labels.
- Required before intake: inspect contributor/source attribution and dataset card; verify export terms and image-level provenance; retrieve only through the permitted source workflow; compare image hashes and perceptual duplicates against existing PUI89 candidates; inspect native resolution and on-tree relevance; record attribution and any modifications.
- No API/serverless inference or paid platform service is required or authorised by this register.

## Excluded from this harvest dataset wave

### Coconut tree disease images

The Mendeley Coconut Tree Disease Dataset reports 5,798 images across five disease categories and CC BY 4.0: https://data.mendeley.com/datasets/gh56wbsnj5/1. This is a plant-disease task, not coconut bunch maturity, fruit localisation or harvest selection. **REJECT for the current harvest/maturity training set.** It may be reconsidered only as a separately scoped plant-health task, with a separate model/data card and approval.

## Mandatory intake record for every downloaded asset

Do not place raw external images in the public Git repository unless redistribution rights are confirmed. Keep source archives in the approved local/private evidence store and commit only non-sensitive metadata and reproducible manifests.

For each asset, record at minimum:

- Stable PUI89 asset ID; source dataset ID; exact source URL and DOI/version.
- Original filename; creator/contributor; institution/country if stated; capture date/location if stated.
- Exact licence name, licence URL, source-page capture date, attribution text, and any dataset-specific terms.
- Commercial-use, derivative/annotation, model-training and redistribution rights as separate fields; use `UNKNOWN` until verified.
- Retrieval timestamp, archive name/size, file size, MIME type, dimensions, SHA-256 and duplicate/perceptual-hash group.
- Subject/specimen/tree/orchard/capture-session group key; height stratum only when supported by source evidence.
- Human visual relevance, class mapping status, annotation status, reviewer and review date.
- Split assignment by group; never split images of the same specimen/tree/session across train/validation/test.
- Explicit promotion decision and reviewer approval.

## Promotion rules

A candidate may enter a training manifest only after all of these are true:

1. Exact image source, creator, licence and commercial-use/derivative/training rights are checked and recorded.
2. Original file bytes are retrieved from the identified source; SHA-256 and image metadata are recorded.
3. Image is relevant to the declared task and passes native-resolution visual inspection.
4. Labels follow the versioned PUI89 taxonomy; raw/ripe or stage1/stage2/stage3 labels are never silently mapped to the four PUI89 visual classes.
5. Annotation is independently reviewed; uncertain/occluded cases remain uncertain or excluded.
6. Duplicate and near-duplicate checks are complete.
7. Group-aware train/validation/test split is assigned by tree/specimen/orchard/session, not by random image row.
8. Existing repository promotion tooling passes, and the candidate is explicitly approved in the source-rights and review ledgers.

**A displayed CC BY 4.0 label is a useful rights-screening result, not a substitute for exact asset provenance, attribution, file inspection or PUI89's promotion gate.** Do not infer training eligibility from image count, public visibility, or a source-page licence badge.

## Wave 1 execution status

| Work item | Status |
|---|---|
| Identify source pages and publicly stated dataset scope | **IMPLEMENTED — DOCUMENTED** |
| Record candidate-level use fit and limitations | **IMPLEMENTED — DOCUMENTED** |
| Download external archives | **NOT DONE** |
| Inspect original image files / verify archive hashes | **NOT DONE** |
| Create or approve annotations | **NOT DONE** |
| Promote candidates into training manifest | **NOT DONE** |
| Run model training, validation or evaluation | **NOT DONE** |

**Next execution gate:** perform a controlled, local intake of CH-EXT-001 first. Do not start model training until actual image files, rights, labels, group splits and the existing promotion gate all pass.
