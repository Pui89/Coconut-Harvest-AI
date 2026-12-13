# Coconut 0–30 m Real-Image Collection Specification


**C01 research title (Founder-approved 13 December 2026):** Automatic Coconut Appearance-Stage Classification Using Visual and Temporal Features.  
**ชื่อภาษาไทย:** การจำแนกระยะลักษณะปรากฏของมะพร้าวโดยอัตโนมัติด้วยคุณลักษณะภาพและข้อมูลตามเวลา.  
**Scope:** appearance-only classification from measurable visual features and temporal observations; no human annotation or expert-assigned labels. Machine-generated labels are pseudo-labels, not independent ground truth. `UNKNOWN` is used when evidence is insufficient. No claim of biological maturity, internal quality or harvest readiness.

**Status:** Proposed data-collection and evaluation specification; not a verified height capability, approved dataset, or physical harvesting specification.  
**Scope:** Coconut Harvest AI only.  
**Decision:** The target coconut-palm height range is **0–30 metres inclusive**. Palms verified to exceed 30 m are outside the core target set. Palms with unknown height must remain `height_unknown` until measured or supported by reliable metadata.

## 1. Height range and strata

Use the measured or evidence-supported height of the whole palm, from ground level to the top of the crown, in metres. Assign one primary stratum using these half-open intervals (the final interval includes 30 m):

| Stratum | Tree height | Collection purpose |
|---|---:|---|
| H0 | 0 m to <5 m | Short palms, young palms and low viewpoints |
| H1 | 5 m to <10 m | Short-to-medium palms |
| H2 | 10 m to <15 m | Medium-height palms |
| H3 | 15 m to <20 m | Medium-to-tall palms |
| H4 | 20 m to <25 m | Tall palms |
| H5 | 25 m to 30 m inclusive | Very tall palms within the project limit |

These are sampling strata, not claims about the frequency of each height in any region. Do not infer exact height from apparent image size, perspective, or a search-result caption. If height is estimated rather than measured, record the method, estimate, uncertainty/range, and reviewer. Keep unknown-height images in a separate pool; do not silently count them as 0–30 m.

## 2. Required visual coverage

For each stratum, seek genuine real-world images across the following views:

1. **Whole-tree view:** ground-to-crown context, trunk, crown and surrounding orchard.
2. **Crown view:** fronds, crown structure, visibility and occlusion.
3. **Bunch view:** attached bunches, stalk/attachment point, bunch orientation and occlusion.
4. **Fruit-instance view:** individually distinguishable fruits, including overlapping and partially occluded examples.
5. **Operational context:** ground access, orchard spacing, grass/weeds, terrain, lighting, weather and safe operator viewpoints.

Prioritise ground-level upward views for tall palms, but include varied camera distances, angles, focal lengths and lighting. A close-up fruit photo does not count as whole-tree or tall-canopy coverage. A whole-tree image does not automatically provide usable fruit-level labels.

## 3. Hierarchical annotation

Keep linked but separate annotation levels:

- `tree_id`: whole palm and height evidence.
- `crown_id`: crown region and visibility/occlusion.
- `bunch_id`: attached bunch, position and attachment visibility.
- `fruit_id`: individual fruit instance and visible appearance.

Keep the four PUI89 appearance groups—`young_green`, `mature_green`, `yellow`, `brown`—separate from biological maturity, cultivar, harvest suitability and visible husk colour. C01 uses automatic visual features and temporal evidence only; no human annotation or expert class assignment. Do not infer biological maturity from appearance. Use UNKNOWN where evidence is insufficient.

## 4. Minimum source and height metadata

For every candidate, record:

- stable candidate/image ID and original filename;
- source page URL and original asset URL;
- creator/photographer, source organisation and capture country when known;
- exact licence, licence URL, attribution and commercial AI/ML permission evidence;
- source review date, file dimensions, file type and original-byte SHA-256 after approved acquisition;
- `tree_id`, orchard/session grouping and whether the image shows whole tree, crown, bunch or fruit;
- height value or range in metres, height method, measurement date, uncertainty and reviewer;
- camera/device and capture height when known;
- cultivar and harvest context when known;
- attached-to-palm / harvested / market / close-up context;
- automatic feature/pseudo-label algorithm version, reproducibility status and exclusion reason;
- split group to prevent related images from the same tree/orchard/session leaking across train, validation and test.

Use explicit null/unknown values rather than inventing missing metadata.

## 5. Rights and acquisition gates

A publicly viewable image is not automatically reusable. Before any image is acquired or used for model training, verify the individual asset's creator, provenance, exact licence and permission for commercial AI/ML use, derivative works and redistribution where relevant. Resolve ShareAlike and third-party-content obligations before acceptance. Reject non-commercial, research-only, personal-use, unclear-rights or incompatible-origin resources under PUI89 policy.

Do not download, scrape, import, re-host or add candidate images to the repository as part of this specification. Candidate discovery is not approval. Keep each candidate at `HOLD` until all required evidence and human review are complete. Only mark `APPROVED` after the existing fail-closed rights and data-quality gates pass.

## 6. Dataset balance and evaluation

Track counts separately by height stratum, view type, orchard/source group, cultivar when known, lighting, occlusion and task. Do not claim balance based only on total image count. Keep train/validation/test splits grouped by tree/orchard/session/source; near-duplicates and augmented variants must stay in the same split.

Evaluate the tasks separately:

- tree/crown detection and localisation;
- bunch detection/counting and attachment-point visibility;
- fruit-instance detection/segmentation/counting;
- four-class visible-appearance assessment with human-reviewed labels;
- uncertainty, abstention and out-of-distribution handling.

Report sample counts and per-stratum/per-class Precision, Recall, F1 and suitable detection/segmentation metrics, plus failure cases and runtime/RAM when actually measured. No accuracy or F1 target is claimed by this specification. Do not report a 0–30 m capability until a leakage-safe, independently reviewed real-image evaluation demonstrates it across the required strata.

## 7. Status at specification creation

- Target height range: **0–30 m inclusive — specified**.
- Height strata: **six bands — specified**.
- Verified 0–30 m image coverage: **not yet established**.
- Height-verified image count: **not yet established**.
- Newly acquired images: **0**.
- Newly training-approved images: **0**.
- Real-data model evaluation across height strata: **not yet performed**.
- Physical reach or harvesting tests: **not performed / not claimed**.

This document changes the collection specification only. It does not authorise purchases, external contact, image acquisition, model training, hardware construction, or claims of a working 30 m harvesting system.


## 8. Candidate register

Use the [0–30 m image candidate register](COCONUT_0_30M_IMAGE_CANDIDATE_REGISTER.csv) as a discovery ledger. Current records are leads only: none has a verified tree-height measurement or is approved for training. Assign H0–H5 only after the height evidence is recorded. The register deliberately preserves `height_unknown` as blank height/stratum fields and keeps Thailand-origin material distinguishable from international supplementary leads.
