# PUI89 Fast-Track Real Image & Video Intake Policy v2.0

**Product:** Coconut Harvest AI  
**Status:** PROPOSED IN DRAFT PR — not merged; operational intake remains subject to available storage and source access.  
**Scope:** Real still images, video files, and lawfully extractable video frames.

## 1. Core rule: intake is not training approval

PUI89 separates **Acquisition/Quarantine (Gate A)** from **Training/Use (Gate B)**. A source must not be blocked from lawful quarantine merely because commercial AI-training rights are still being reviewed. Conversely, quarantine status never grants training, publication, redistribution, or product-validation rights.

## 2. Three intake decisions

| Decision | Minimum conditions | Permitted action |
|---|---|---|
| PASS — QUARANTINE | Lawful access and lawful download/copy are established; no known prohibited origin/control; no obvious privacy/security prohibition. | Download the original asset into restricted Quarantine; record provenance and hash. |
| HOLD — RESTRICTED QUARANTINE | Access/download appears lawful, but licence scope, AI-training rights, provenance, sensor/hardware origin, privacy, or redistribution terms are unresolved. | May retain a lawfully obtained copy in restricted Quarantine for rights review only. No training, inference benchmark, public sharing, or redistribution. If lawful copying itself is uncertain, do not download; retain metadata/link only. |
| REJECT | Access or copying is unlawful/prohibited; source is known China-origin or China-controlled under PUI89 policy; licence expressly prohibits the intended acquisition; or credible malware/security risk. | Do not acquire. If already acquired, isolate and arrange lawful deletion/return as appropriate. |

## 3. What must not block Gate A unnecessarily

- Do not require commercial AI-training permission to be fully resolved before restricted quarantine, provided the copy itself is lawful.
- Do not require per-image human review when a dataset has a single clearly applicable licence and consistent provenance; review the dataset-level terms and sample-check assets.
- Do not require all six products to clear together. Intake is independent by product, source, and batch.
- Do not require a complete annotation schema, model choice, benchmark design, or paper plan before lawful acquisition.
- Do not reject a dataset solely because it is large, contains video, uses an unfamiliar format, or needs later conversion. Record capacity and format constraints instead.
- Do not treat an access-request form, account requirement, or click-through condition as permission to bypass it. If access is conditional, follow the condition or HOLD.

## 4. Mandatory exclusions and controls

- No China-origin or China-controlled datasets, models, hardware, upstream providers, hosting, or supply-chain components.
- Commercial-use-only remains mandatory for any asset used in training, evaluation, derivative models, or commercial product development.
- No Kaggle. No paid dataset, paid service, paid cloud GPU, or purchase without separate Founder approval.
- No scraping, circumvention, credential sharing, DRM removal, or bypassing rate limits/access controls.
- No GitHub repository/LFS as bulk media storage. Store media in a separately controlled Quarantine location; GitHub may hold manifests, scripts, and documentation only.
- Do not publish, redistribute, or expose quarantined source media.
- Minimise personal data. Faces, licence plates, homes, children, biometric identifiers, and sensitive locations require privacy review and appropriate minimisation/redaction before any permitted use.
- Preserve original files unchanged. Any transcoding, frame extraction, resizing, annotation, or augmentation creates a derived asset with a parent-child record and separate rights check.

## 5. Minimum intake manifest

For each dataset batch, record: product/task ID; source title and canonical URL; publisher/rightsholder; acquisition date; exact licence/version and relevant terms; access/download basis; country and provenance evidence; known capture device/sensor/platform and origin/control where relevant; original filename; media type; byte size; SHA-256; privacy/security notes; intake decision; reviewer; and storage locator.

Missing metadata is recorded as UNKNOWN, not guessed. Unknown fields alone do not prevent restricted quarantine if copying is lawful; they do prevent Gate B clearance where material to rights, origin, privacy, or safety.

## 6. Gate B — separate approval to train

Training/evaluation use requires documented permission for commercial machine-learning use, derivatives and model outputs as applicable; verified provenance and non-China status; privacy review; licence obligations/attribution/ShareAlike assessment; dataset quality and task fit; and explicit Founder approval for the dataset batch and experiment. A licence allowing commercial use does not automatically permit every ML use or remove attribution/share-alike obligations.

## 7. Batch-level efficiency

- Approve a homogeneous dataset batch once; do not ask for repeated approval for every file covered by the same verified terms.
- Re-review only when licence, source, version, purpose, processing, or material risk changes.
- Use automated file inventory, duplicate detection, SHA-256, format validation, and manifest generation where available; report tool failures rather than marking checks complete.
- Split train/validation/test by source group, subject, site, trip, orchard, vehicle, or recording session as appropriate; prevent near-duplicate and adjacent-video-frame leakage.
- Keep a separate status for each batch: DISCOVERED, ACCESS-CHECKED, QUARANTINED, HASHED, RIGHTS-HOLD, GATE-B-PASS, TRAIN-APPROVED, TRAINED, TESTED, VALIDATED.

## 8. Execution order

Discover source → check lawful access/copying → classify PASS/HOLD/REJECT → acquire lawful PASS or restricted-HOLD copy → quarantine → inventory/hash → complete rights/privacy/provenance review → Founder Gate B approval → train → test → validate.

## 9. Honest reporting

Never report media as imported unless the original binary files are present in the approved Quarantine store and the manifest identifies them. Never report a hash, download, training run, test, or validation without tool evidence. Documentation changes do not count as media intake.

## 10. Current execution blockers to track, not hide

A working persistent Quarantine destination and a permitted binary download/transfer route must be available. If either is unavailable, source discovery and rights screening may continue, but no binary intake may be claimed. The absence of a storage connector is an operational blocker, not a reason to tighten the legal intake rules.

**Policy relationship:** This v2.0 fast-track supersedes any Wave 36 wording that categorically prohibits all downloads pending full Gate B rights clearance. Existing stricter source-specific legal restrictions remain in force.
