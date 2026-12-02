# Real-image source register — Coconut Harvest AI

Checked 2026-12-02. Candidate only; no image downloaded or accepted.

## Coconut tree crown
- Source: https://data.mendeley.com/datasets/w4t73tvrf8/1
- DOI: https://doi.org/10.17632/w4t73tvrf8.1
- Creator: Divyanth L G; IIT Kharagpur.
- Dataset page describes 400 RGB 512×512 ground-based DSLR images of coconut crowns in a commercial plantation.
- Page states CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Relevance: potential canopy imagery, but not verified to show fruit clearly or represent all four PUI89 maturity classes.
- Decision: PENDING. Inspect exact archive/files, provenance and image-level terms; expert labels required. No hash exists without actual file.

## Additional candidate triage — RawRipe
- Source page: https://github.com/ai-agriculture-circuits-and-systems/RawRipe
- Original dataset/paper: https://ieeexplore.ieee.org/document/9589215
- Repository describes 1,630 real RGB fruit images; coconut subset: 72 raw and 78 ripe; labels are two maturity states, not PUI89's four stages.
- Repository declares CC BY 4.0: https://creativecommons.org/licenses/by/4.0/ . However, its README says images were collected from search engines and agricultural sources; individual photographers, original source URLs, capture countries and image-level rights are not established by this page.
- Decision: HOLD / NOT ACCEPTED. A repository-level CC BY statement does not resolve third-party rights in the underlying scraped images. No download, attribution assignment or hash. Not on-palm four-stage evidence.

Gate: 0 accepted / 0 downloaded / 0 hashed / 0 perception runs. Source/capture country for individual images: UNKNOWN.

## New exact-asset lead — CC0 fruiting palm photograph (2026-12-02)
- Asset ID: COC-CC0-COMMONS-FRUITING-PALM-CANOPY-20260716
- Source page: https://commons.wikimedia.org/wiki/File:Fruiting_Coconut_Palm_Canopy.jpg
- Direct original file: https://upload.wikimedia.org/wikipedia/commons/6/61/Fruiting_Coconut_Palm_Canopy.jpg
- Creator/uploader: Paul The Writer; source page states own work. Creator country: UNKNOWN. Capture country: UNKNOWN (EXIF contains no GPS).
- Publisher/source: Wikimedia Commons; source country: UNKNOWN.
- Page reports original JPEG, 3072×4080, 3,286,860 bytes; Commons page records a SHA-1, not a PUI89 SHA-256.
- Licence: CC0 1.0, official deed https://creativecommons.org/publicdomain/zero/1.0/ ; source page explicitly permits commercial use.
- Attribution: not required by CC0; retain creator/source metadata as provenance.
- Intended use: palm/bunch visual reference only; not maturity ground truth and not an approved model-evaluation image.
- Rights review: COPYRIGHT LICENCE VERIFIED; country/provenance and full intended-use review remain incomplete under PUI89 no-China-origin gate.
- Decision: DISCOVERED / SOURCE VERIFIED / LICENCE VERIFIED / RIGHTS REVIEW REQUIRED / NOT DOWNLOADED. No accepted image, local SHA-256 or inference result.
- Visual relevance: one upward-looking image with green fruit bunch and canopy; cannot represent the four canonical maturity classes or expert label protocol.
