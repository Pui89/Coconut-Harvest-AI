# PUI89 Coconut Four-Stage Image Source Register


**C01 research title (Founder-approved 13 December 2026):** Automatic Coconut Appearance-Stage Classification Using Visual and Temporal Features.  
**ชื่อภาษาไทย:** การจำแนกระยะลักษณะปรากฏของมะพร้าวโดยอัตโนมัติด้วยคุณลักษณะภาพและข้อมูลตามเวลา.  
**Scope:** appearance-only classification from measurable visual features and temporal observations; no human annotation or expert-assigned labels. Machine-generated labels are pseudo-labels, not independent ground truth. `UNKNOWN` is used when evidence is insufficient. No claim of biological maturity, internal quality or harvest readiness.

**Created:** 14 November 2026  
**Status:** research and image-source candidates identified; no new image bytes imported; no new image is approved for training.  
**Purpose:** build a rights-traceable real-image collection for the project's four operational classes without confusing fruit colour, biological maturity, and variety.

## 1. PUI89 operational labels

The product currently uses these four classes:

| Class ID | PUI89 label | Operational description | Important limitation |
|---|---|---|---|
| C1 | `young_green` | Young/immature fruit, usually green | Green colour alone cannot prove young age. |
| C2 | `mature_green` | Developed fruit that remains predominantly green | Requires maturity evidence; do not infer from size or colour alone. |
| C3 | `yellow` | Fruit with clearly yellow/yellowing husk appearance | Yellow may be a cultivar trait (including tender-coconut varieties), not a universal maturity stage. |
| C4 | `brown` | Mature, dry or aging fruit with brown husk | Distinguish attached fruit from harvested/processed product when the task is canopy detection. |

These are **PUI89 operational image labels**, not a claim that all coconut cultivars pass through four visually separable colour stages. C01 does not ask a person or agronomist to assign or correct these image groups. A versioned automatic procedure groups observable appearance only; retain measured colour/texture/shape features and temporal evidence. Record biological stage only when independently present in source metadata; never infer it from the appearance group. Use UNKNOWN for ambiguous fruit; never force a label.

## 2. Research basis

1. **CUSAT PhD thesis, Chapter 4, Figure 4.12, printed page 89 / PDF page around 90.** The thesis describes and illustrates young, tender, mature and dry/brown coconut images. It explains tender fruit by endosperm development and mature fruit by hardening/thickening of the meat and husk. This supports a four-development-stage reference, but its figure images are research references only: the thesis page does not establish an open image-reuse licence for PUI89. Do not extract or redistribute the figure without permission.
   - https://events.cusat.ac.in/xmlui/bitstream/handle/purl/5481/Dyuthi%20T-2523.pdf?sequence=1
2. **Paull & Ketsa, University of Hawai‘i at Mānoa / Kasetsart University, Coconut: Postharvest Quality-Maintenance Guidelines (2015).** Describes immature and mature market stages and typical development timing; use as agronomic context, not as a four-class visual labelling authority.
   - https://www.growables.org/information/TropicalFruit/documents/CoconutCTAHR.pdf
3. **Fruit Biology of Coconut (Cocos nucifera L.), Plants (2022).** Documents cultivar and developmental variation; supports separating colour phenotype from maturity interpretation.
   - https://pmc.ncbi.nlm.nih.gov/articles/PMC9738799/

## 3. Wikimedia Commons image-source candidates

The following are source-page candidates, not imported dataset records. The licence and attribution shown below were visible on the source pages when checked on 14 November 2026. Recheck the exact file revision and licence immediately before downloading or reuse. A source-page licence does not prove that a particular fruit has the required biological stage.

| Candidate | Source page / creator | Displayed licence | Possible use | Status |
|---|---|---|---|---|
| WMC-01 | [Coconut in Coconut Tree.jpg](https://commons.wikimedia.org/wiki/File:Coconut_in_Coconut_Tree.jpg) — Sarmi~Kili | CC BY-SA 4.0 | Attached green-looking fruit; canopy/occlusion and detection practice | Existing project candidate 0032; source metadata checked previously; original-byte hash and automatic appearance-feature extraction still pending. |
| WMC-02 | [Mature Coconut Palm with Coconuts](https://commons.wikimedia.org/wiki/File:Mature_Coconut_Palm_with_Coconuts_%28Cocos_nucifera%29.jpg) — Johnnybam | CC BY-SA 4.0 | Mature palm with fully grown coconuts; inspect individual fruit colour and visibility | New source candidate; appearance-feature extraction and visual suitability not yet machine-checked. |
| WMC-03 | [Coconut Yellow Gourigatram.jpg](https://commons.wikimedia.org/wiki/File:Coconut_Yellow_Gourigatram.jpg) — Giri1234 | Public domain as stated by uploader | Yellow-coloured cultivar / colour-variation reference | New source candidate; page describes a yellow variety mainly used as tender coconut. Do **not** label as biologically mature solely because it is yellow. |
| WMC-04 | [Coconut Yellow.JPG](https://commons.wikimedia.org/wiki/File:Coconut_Yellow.JPG) — Iaminfo | CC BY-SA 3.0; GFDL also offered | Yellow-husk appearance and cultivar variation | New source candidate; biological maturity and orchard-attached context are not established by metadata. |
| WMC-05 | [The fruit of coconut.jpg](https://commons.wikimedia.org/wiki/File:The_fruit_of_coconut.jpg) — Lotadegbemijowa | CC BY-SA 4.0 | Brown / ripened plucked fruit; close-up maturity appearance | New source candidate; plucked fruit is not a canopy-detection example. |

**Important:** these five records do not mean that all four PUI89 classes are already represented by validated, labelled, orchard-attached images. In particular, the separation of the two green appearance groups must be demonstrated through reproducible measurable features; if the data do not support a stable distinction, merge/rename the visual clusters or return UNKNOWN rather than claiming biological maturity.

## 4. Required source-record fields

For each image actually acquired, record at minimum:

- stable candidate ID and unchanged original filename;
- source page URL, direct original-file URL, creator and source-page review date;
- exact licence name, licence URL, attribution text and any share-alike obligations;
- original dimensions, byte size, file format, SHA-256 of local original bytes;
- cultivar, orchard/tree/session and capture context when known;
- attached-to-palm / harvested / close-up / market / other domain label;
- automatically derived appearance group (if any), visible husk colour/features, algorithm version and evidence/rationale;
- pseudo-label rule/version, reproducibility/consistency outcome, inclusion/exclusion reason;
- split group (orchard/tree/session), never a random frame-only split.

Do not put image files into the public repository by default. Keep originals in the local data workspace and commit only non-sensitive metadata or documentation that is safe to publish. Preserve the source bytes unchanged for hashing.

## 5. Collection and approval workflow

1. Open the original Commons file page and recheck creator, exact licence, revision and attribution.
2. Download only after the operator approves the source and local collection action. Do not automatically treat search results as permitted or relevant.
3. Calculate and record the local original-file hash; do not re-encode before hashing.
4. Visually inspect at native resolution. Reject irrelevant, non-coconut, collage, market-only or unidentifiable images for the canopy task; retain out-of-domain images only in a separately identified auxiliary set.
5. Annotate each individually distinguishable fruit. Record detection visibility and maturity class separately; mark uncertain/occluded fruit as uncertain/ignore.
6. Require independent human label review and rights review before dataset promotion.
7. Group by orchard/tree/source/session before train/validation/test splitting. Keep a frozen, independent test set.
8. Run the existing fail-closed dataset promotion and leakage gates. Training remains blocked until every required gate passes.

## 6. Current status and next action

- Four-class taxonomy: documented as an operational proposal; qualified agronomy review still required.
- Research reference for four developmental stages: found (CUSAT thesis); reuse permission for thesis figures not established.
- Wikimedia source-page candidates: 5 recorded above; all need image-by-image suitability review, and the new candidates need to be added to the canonical ledgers only after actual review.
- New image downloads/imports in this change: **0**.
- New human-reviewed labels: **0**.
- New training-approved images: **0**.

**Next action:** review the candidate pages and acquire approved original files in a controlled local batch; then annotate and independently review examples for each class. Do not change existing approval flags or claim a four-class dataset is ready.


## 7. External research dataset candidates reviewed on 20 November 2026

These records extend the research shortlist only. They are not imports, approvals, training records or additions to the canonical image-rights ledger. Recheck source revisions and terms before any acquisition.

| Candidate | Source and observed facts | PUI89 relevance | Provenance / rights assessment | Decision |
|---|---|---|---|---|
| EXT-ORCH-01 | [Coconut tree crown — Mendeley Data, DOI 10.17632/w4t73tvrf8.1](https://data.mendeley.com/datasets/w4t73tvrf8/1). Contributor Divyanth L G; source page identifies IIT Kharagpur. 400 RGB images, 512×512, taken in a commercial coconut plantation during harvest season, daylight 08:00–17:00, handheld DSLR, varied elevation, angle and frontal/back/scattered lighting. Source page states CC BY 4.0. | Strong candidate for orchard/canopy context, viewpoint, lighting variation and harvesting-environment research. It is **not** described as an individual-fruit maturity dataset and does not establish four-class labels. | Indian institutional affiliation is stated on the dataset page. Licence is stated as CC BY 4.0 on the dataset record; verify the exact version, creator attribution and any third-party content before acquisition. Image-level labels, source-byte hashes and fruit-instance annotations have not been reviewed. | **CANDIDATE_FOUND — rights/source review required before acquisition; context-only until visually assessed.** |
| EXT-MAT-01 | [RawRipe dataset repository](https://github.com/ai-agriculture-circuits-and-systems/RawRipe), original paper [IEEE 9589215](https://ieeexplore.ieee.org/document/9589215). Repository README reports 150 coconut images: raw 72 (54 train / 18 test) and ripe 78 (58 train / 20 test); RGB classification, two maturity labels, full-image boxes only. The README states the GitHub repository contains structure/conversion scripts and the original dataset is available through IEEE Xplore. | Potential auxiliary raw/ripe coconut classification research only. Two labels cannot be mapped directly to PUI89's four operational classes; full-image boxes are not fruit-instance detection annotations. Not orchard-attached coverage by default. | Paper authorship includes Koteswar Rao Jerripothula, whose IIT Kanpur profile confirms India affiliation. The dataset README describes image collection from search engines and agricultural sources; image-by-image original creators and permissions are not supplied in the summary. The repository states CC BY 4.0, but that alone is not sufficient to clear underlying third-party images. Remaining author affiliations and complete image lineage require verification under PUI89's origin policy. | **HOLD — no download or training use. Resolve all creator/affiliation, image-level provenance and underlying reuse rights first.** |

### Research interpretation

- EXT-ORCH-01 is the strongest next external candidate for orchard scene context, not for maturity classification.
- EXT-MAT-01 may inform a future two-state auxiliary comparison only if provenance and rights gates pass. Never relabel `raw` / `ripe` as the four PUI89 classes without expert-reviewed source evidence.
- Neither candidate changes the current approved-image count. Both remain outside the training-approved set until the existing fail-closed ledger and promotion process records all required evidence.
- No image files were downloaded or imported during this review.
