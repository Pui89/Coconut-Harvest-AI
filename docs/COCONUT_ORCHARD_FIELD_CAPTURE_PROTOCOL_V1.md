# PUI89 Coconut Harvest AI — Orchard Field-Capture Protocol v1.0


**C01 research title (Founder-approved 13 December 2026):** Automatic Coconut Appearance-Stage Classification Using Visual and Temporal Features.  
**ชื่อภาษาไทย:** การจำแนกระยะลักษณะปรากฏของมะพร้าวโดยอัตโนมัติด้วยคุณลักษณะภาพและข้อมูลตามเวลา.  
**Scope:** appearance-only classification from measurable visual features and temporal observations; no human annotation or expert-assigned labels. Machine-generated labels are pseudo-labels, not independent ground truth. `UNKNOWN` is used when evidence is insufficient. No claim of biological maturity, internal quality or harvest readiness.

**Status:** PROPOSED protocol; not field-tested or approved by an agronomist.
**Purpose:** collect original, traceable orchard imagery for automatic appearance-feature analysis and temporal observation. C01 uses no human annotation or expert-assigned labels.
**Constraints:** zero-cost; written landowner/participant permission; privacy by design; no China-origin/control equipment or services; no training until source, privacy, annotation and compute gates pass.

## 1. Scientific boundary

The four PUI89 labels are visual appearance categories, not universal physiological maturity stages and not automatic harvest instructions:

- `young_green`
- `mature_green`
- `yellow`
- `brown_aging`

Coconut maturity depends on intended use, cultivar and growing conditions. Published horticultural guidance distinguishes tender/immature coconuts from mature nuts and uses multiple indicators, including time from flowering, fruit appearance, the rachilla/calyx region, flesh development and expert assessment. Colour alone is insufficient to establish internal maturity or harvest suitability. Sources: Paull & Ketsa, *Coconut: Postharvest Quality-Maintenance Guidelines* (2015), https://www.growables.net/information/TropicalFruit/documents/CoconutCTAHR.pdf; Thai Agricultural Standard TAS 1001-2008, https://tas2go.acfs.go.th/upload_standard/36_en.pdf; Jarimopas & Kusol (2009), https://doi.org/10.1016/j.biosystemseng.2009.03.006.

Before collection begins, a qualified coconut agronomist/grower must review the operational label guide and define the intended market/use case. Do not use this protocol to certify harvest readiness.

## 2. Permissions and ethics gate

Before entering an orchard or capturing images:

1. Obtain documented permission from the landowner/operator covering location, date range, capture purpose, permitted image use, commercial AI research and publication/display scope.
2. Obtain separate informed permission from any identifiable person who may appear. Prefer not to capture people at all.
3. Do not photograph private homes, vehicle plates, identity documents, phone screens or unrelated private property.
4. Do not record names, phone numbers, precise home addresses or unnecessary personal details in the dataset. Use a non-identifying site code.
5. Confirm whether any local institutional, legal, workplace or community approvals are required. This protocol is not legal advice or a substitute for required approvals.
6. If permissions are incomplete, stop capture and mark the site `NOT_AUTHORISED`.

Permission to enter an orchard is not automatically permission to publish or commercially train on every image. Keep the permission record separate from the public dataset and restrict access.

## 3. Equipment and origin gate

Use only equipment already available at zero additional cost and approved by the project owner. Before capture, record manufacturer, exact model, country of manufacture/origin evidence where available, firmware/app version and storage medium. Unknown origin or prohibited China-origin/control dependencies mean HOLD; do not assume a brand's headquarters establishes manufacturing origin.

Prefer a camera that can save original RGB files with metadata. Disable cloud sync, automatic upload, face recognition, geotagging and vendor AI enhancement. Do not install new apps or firmware for this protocol without separate review. Keep original files unchanged.

## 4. Sampling design

Use a non-identifying site code and collect across independent trees and capture sessions. Do not treat many frames of the same bunch as independent examples.

For each site, record where available:
- site code (not a public precise address);
- capture date/time and session code;
- cultivar/variety, only if confirmed by the grower;
- tree code and bunch code;
- approximate fruit height band (e.g. 0–5 m, 5–10 m, 10–20 m; do not infer exact height from image);
- intended use/market category, if known;
- flowering/pollination date or fruit age only when supported by grower records;
- weather/lighting, viewpoint, camera model and capture operator code;
- whether the image is RGB, video frame or another modality.

Sample multiple trees, bunches, viewpoints and lighting conditions. Include natural variation and difficult examples (occlusion, backlight, mixed-stage bunches) without staging or manipulating fruit. Capture individual fruits clearly enough to support per-fruit annotation, while also retaining context images of the whole bunch/tree. Never harvest, cut, climb or move machinery for the purpose of this imaging protocol.

## 5. Capture checklist

For each tree/bunch session, capture when safe and authorised:
- context view of the whole tree/crown;
- context view of each selected bunch;
- medium view showing fruit arrangement and surrounding rachilla/calyx region;
- close view of representative individual fruits from more than one angle where feasible;
- a small set of difficult/uncertain cases for reviewer calibration.

Keep the source image at native resolution. Avoid digital zoom, filters, recolouring, artificial sharpening, compositing or in-camera beauty modes. If exposure or focus is poor, retain the original and record the quality issue; do not silently edit the source.

## 6. Ground truth and annotation

A qualified reviewer should assess each selected fruit using the agreed operational guide and, where available, independent context such as grower records, fruit age, intended use and non-destructive expert assessment. Record which evidence was actually available; do not fabricate age or internal measurements.

If internal flesh thickness, water content, soluble solids, weight, or other destructive/measurement-based checks are used, they require a separate sampling plan, permission, instrument calibration and chain-of-custody record. Link measurements to fruit IDs without treating them as available for every image.

For each fruit annotation, record:
- image ID and fruit instance ID;
- one of the four labels, or `uncertain` / `needs_review`;
- reviewer code, review date and class-guide version;
- evidence basis (visual-only, grower record, fruit-age record, measured property, other);
- occlusion, overlap, blur, backlight, damage and visibility flags;
- disagreement and resolution notes.

Use uncertain/needs-review rather than forcing a label. Keep reviewer disagreement blocked until resolved. Require independent second-person review before training promotion.

## 7. File naming and manifest

Use opaque identifiers, not personal names or precise addresses.

Suggested filename:
`TH_<SITE>_<TREE>_<BUNCH>_<SESSION>_<SEQUENCE>.jpg`

Maintain a CSV/JSONL manifest with:
`image_id, relative_path, sha256, capture_date, site_code, tree_id, bunch_id, session_id, camera_make, camera_model, origin_evidence_ref, image_width, image_height, lighting, viewpoint, cultivar_if_confirmed, fruit_age_if_documented, intended_use_if_known, permission_record_ref, privacy_review, annotation_version, reviewer_status, class_counts, inclusion_decision, exclusion_reason`.

Do not put personal data or private permission documents in a public Git repository. Keep permission records securely and separately. Calculate SHA-256 from original file bytes after authorised transfer; never invent hashes or alter originals before hashing.

## 8. Privacy, security and storage

- Store originals on an approved local device with access controls.
- Keep at least one verified backup if available; record its location without exposing it publicly.
- Remove GPS/EXIF from any publication copy only after the original is fingerprinted and retained under the approved access policy. Record every derivative and its relationship to the original.
- Inspect images for faces, plates, house numbers and other identifying details. Exclude or appropriately redact publication copies; preserve only what is necessary and authorised.
- Never upload raw images to public dataset hosts, social media, cloud drives or third-party annotation services without a separate rights, privacy, security and origin review.

## 9. Dataset split and evaluation safeguards

Deduplicate exact files using SHA-256 and near-duplicates using a documented perceptual method. Group by site/tree/bunch/session/source before splitting; do not split adjacent frames or views of the same bunch across train and test. Freeze the test split before model selection. Report independent site/tree/session counts and per-class counts, not only image totals.

## 10. Fail-closed status values

- `PROPOSED`: protocol exists; not yet approved or field-tested.
- `NOT_AUTHORISED`: required site/participant permission absent.
- `HOLD_RIGHTS`: commercial/ML permission unresolved.
- `HOLD_ORIGIN`: equipment or source origin unresolved or prohibited.
- `HOLD_PRIVACY`: privacy/consent review incomplete.
- `HOLD_AUTO_LABEL`: automatic feature/pseudo-label rules or reproducibility checks incomplete.
- `ACCEPTED_FOR_REVIEW`: metadata complete; not yet training-approved.
- `APPROVED_FOR_TRAINING`: only after every separate gate is evidenced and approved.

No status in this document grants training approval. No field collection, download, training, model test, harvesting or product validation is claimed.

## 11. Field session close-out

Before leaving the site, verify permission scope, file count, original-file integrity, missing metadata, accidental personal data, backup status and automated metadata and integrity checks. Record failures and exclusions honestly. Do not delete or overwrite source originals to make a session appear complete.

## References

- Paull, R.E. & Ketsa, S. (2015). *Coconut: Postharvest Quality-Maintenance Guidelines*. University of Hawai‘i CTAHR. https://www.growables.net/information/TropicalFruit/documents/CoconutCTAHR.pdf
- National Bureau of Agricultural Commodity and Food Standards, Thailand. *TAS 1001-2008: Good Agricultural Practices for Aromatic Coconut*. https://tas2go.acfs.go.th/upload_standard/36_en.pdf
- Jarimopas, B. & Kusol, P. (2009). Physical properties of fresh young Thai coconut for maturity sorting. *Biosystems Engineering*, 103(2), 208–216. https://doi.org/10.1016/j.biosystemseng.2009.03.006
- Kasetsart University Knowledge Repository. *Harvest and postharvest technologies in coconut production*. https://kukr.lib.ku.ac.th/kukr/Detail/info/439566
