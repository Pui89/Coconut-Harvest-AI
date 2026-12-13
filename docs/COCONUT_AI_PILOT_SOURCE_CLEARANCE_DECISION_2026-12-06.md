# Coconut Harvest AI — Pilot Source-Clearance Decision (2026-12-06)

**Status: DISCOVERY UPDATED — ZERO SOURCES APPROVED FOR TRAINING**
**Scope:** first software-only pilot; no download, installation, training, model execution, or physical harvesting is authorised by this record.
**Policy:** zero-cost, commercial-use-only, non-China origin/control, source-level provenance, privacy review, and fail-closed admission.

## Decision

Do not start training. The current public candidates do not yet establish a complete, independently verified four-class dataset for PUI89's operational labels:

- `young_green`
- `mature_green`
- `yellow`
- `brown_aging`

These are visual appearance labels, not proof of physiological maturity or harvest suitability. Ambiguous examples must remain uncertain/needs-review and must not be forced into a class.

## Candidate triage

| Candidate | Publicly stated evidence | Pilot fit | Decision |
|---|---|---|---|
| [Mendeley Coconut tree crown](https://data.mendeley.com/datasets/w4t73tvrf8/1), DOI 10.17632/w4t73tvrf8.1 | 400 RGB 512×512 images; commercial plantation; daylight; handheld DSLR; page declares CC BY 4.0 | Useful orchard/crown context; no declared per-fruit four-class labels or instance masks | **HOLD — first archive-inspection priority** |
| [RawRipe](https://github.com/ai-agriculture-circuits-and-systems/RawRipe) / [original IEEE paper](https://ieeexplore.ieee.org/document/9589215) | Repository states 72 raw + 78 ripe coconut images; two states; CC BY 4.0; repository says original images are available through IEEE Xplore and the GitHub repo contains structure/scripts | Supplementary two-state classification only; not four-class orchard detection | **HOLD — not a pilot foundation** |
| [Coconut Bunch Intelligence System](https://xplorestaging.ieee.org/document/11497814/) | Search-indexed abstract reports 3,000 images and four labels (Immature, Mature, Over-mature, Unknown), plus 240 bunch images | Potentially relevant, but exact dataset release, archive access, licence, source rights, label definitions, privacy and origin are not verified | **HOLD — investigate publication/data availability only** |
| [Coconut-Mature-Classification](https://github.com/TruongTrongTien/Coconut-Mature-Classification) | README describes Young/Mature/Old/Other counts and says images came from Roboflow, Kaggle and real-world data | Mixed/aggregated source provenance; licence and individual source rights not established | **HOLD — do not ingest** |

A public licence badge or abstract is a discovery lead, not proof that the exact image files and upstream sources may be used for commercial AI training.

## Immediate work sequence

1. **Source-level rights review:** capture the exact dataset version, rights holder, licence text, commercial and ML-training permissions, attribution/derivative conditions, access terms, and any upstream source restrictions.
2. **Origin and privacy review:** identify camera/device and acquisition country where available; check for China-origin/control risks; inspect people, faces, plates, property and other personal data. Unknown facts remain HOLD.
3. **Archive integrity inspection:** only after rights and access review, obtain an authorised zero-cost copy; inventory filenames, dimensions, byte sizes, hashes, corrupt files, duplicates and near-duplicates. Preserve originals.
4. **Label suitability:** verify that each image supports individual-fruit labels. Do not map source labels to PUI89 classes without documented definitions and qualified human adjudication.
5. **Original field collection:** prepare a consent/permission-based Thailand orchard collection protocol with tree, bunch, fruit, cultivar (if known), capture session, height band, camera metadata, lighting, occlusion and expert ground-truth records. Do not collect worker/bystander personal data unless strictly necessary and authorised.
6. **Intake gate:** only images passing every required gate can be promoted. Keep rejected/uncertain files out of training and record reasons.
7. **Baseline:** only after an approved dataset, approved model/checkpoint, and measured local compute profile exist. Start with a reproducible CPU baseline; no automatic weight download.

## Required per-source evidence

- Canonical source URL, DOI, exact version/revision, creator/rightsholder and access date.
- Exact licence text and separate confirmation of commercial use, ML training/evaluation, modification, publication/display and redistribution.
- Upstream image origins and any third-party rights/terms.
- Device make/model and origin evidence where available; unresolved hardware origin remains HOLD under PUI89 policy.
- Privacy/consent review and documented minimisation/redaction decision.
- Original archive inventory and SHA-256 for each accepted file.
- Human annotation decisions, reviewer/date, class guide version and disagreement resolution.
- Grouping metadata for leakage-safe splits (orchard/tree/bunch/session/source).

## Gate status

| Gate | Status | Evidence needed to advance |
|---|---|---|
| Candidate discovery | IMPLEMENTED / DOCUMENTED | Candidate pages and claims recorded above |
| Commercial rights | NOT YET VERIFIED | Exact terms and upstream rights for each file |
| No-China provenance | NOT YET VERIFIED | Source/device/control-chain evidence |
| Privacy and consent | NOT YET VERIFIED | File-level review and collection permissions |
| Archive integrity | NOT RUN | Authorised archive and local inventory |
| Four-class annotation | NOT APPROVED | Qualified human labels and independent QA |
| Leakage-safe split | NOT RUN | Group metadata, deduplication and frozen split |
| Local compute suitability | NOT MEASURED | User-run local hardware diagnostic |
| Model/checkpoint approval | NOT APPROVED | Exact revision, licence, dependencies, weights and training-data provenance |
| Training/evaluation | NOT RUN | All preceding gates pass |

## Explicit non-actions

- No dataset or model files were downloaded.
- No dependency was installed.
- No model was trained or evaluated.
- No accuracy, field performance, or harvesting capability is claimed.
- No paid service, cloud GPU, GitHub Actions run, purchase, merge or deployment was used.

## Next human input

The highest-value next evidence is either (a) an authorised, rights-cleared source archive for inspection, or (b) a small original orchard image set collected with landowner permission and expert maturity labels. The local hardware diagnostic is also required before selecting a model or training configuration.

**Rule:** free access is not commercial permission; unknown is not pass; no evidence means no admission.
