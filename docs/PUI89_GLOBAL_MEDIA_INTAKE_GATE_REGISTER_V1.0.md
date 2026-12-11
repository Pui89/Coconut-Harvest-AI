# PUI89 Global Real-Media Intake & Training Gate Addendum v1.0

**Status:** Proposed in existing Wave 36 Draft PR; documentation change only.  
**Scope:** Six products, 12 research topics, real still images, original video, synchronized sensor streams, and lawful derived frames.  
**Operating rule:** Maximize lawful zero-cost acquisition globally, excluding China-origin and China-controlled resources. No paid datasets, subscriptions, APIs, cloud GPU, purchases, Kaggle, or bulk media in GitHub.

## 1. Correct separation of gates

**Gate A — lawful acquisition and quarantine.** This gate decides whether PUI89 may obtain and store a copy. It does NOT decide whether PUI89 may train on it.

- **A-PASS / QUARANTINE:** A public or otherwise authorized download/copy is clearly permitted; no known prohibited origin/control; source terms and access conditions are recorded. Download original files to restricted Quarantine, inventory and hash them.
- **A-HOLD / RESTRICTED QUARANTINE:** Copying appears lawful, but AI-training rights, exact provenance, capture-device origin, privacy, third-party rights, or license interpretation is unresolved. A copy may be retained only if the copying itself is permitted. No training, evaluation, inference benchmark, redistribution, or public release.
- **A-METADATA-ONLY:** Download/copy permission is unclear, access requires uncompleted approval, or the site terms do not clearly authorize copying. Record URL and evidence only; do not fetch the binary.
- **A-REJECT:** Known prohibited China-origin/control; copying/access is unlawful or expressly prohibited; source is malicious/unsafe; or the source's terms clearly prohibit acquisition. Do not acquire.

**Gate B — commercial AI use approval.** A batch may enter training/evaluation only after all checks below pass:
1. A-PASS acquisition record and verified source/rightsholder chain.
2. Explicit permission compatible with commercial ML training, evaluation, adaptation and intended model/product use. “Free download” or “commercial use” alone is insufficient if ML, text/data mining, adaptation or downstream model use is restricted.
3. Non-China origin/control confirmed for publisher, dataset, capture platform, robot/vehicle, sensors, hosting/control plane and material upstream dependencies. Unknown material origin = HOLD, not assumed safe.
4. Privacy, consent, publicity, biometric, location and third-party-content review completed; minimize/redact where required and lawful.
5. License obligations documented: attribution, notices, ShareAlike/copy-left propagation, database rights, no-derivatives limits, redistribution restrictions and model/output implications.
6. Data quality, task relevance, annotation quality, provenance and leakage-safe split plan reviewed.
7. Founder approval recorded once per homogeneous dataset batch and named experiment.

**Gate C — experiment release.** Confirm model/tool/code licenses, approved compute (local/free only), reproducible config, dataset version/hash, train/validation/test separation, safety limits and rollback. No training run until Gate B and C are recorded as PASS.

## 2. License decision rules

- **Usually eligible for Gate B review:** CC0 and CC BY 4.0, subject to underlying rights, privacy, provenance and attribution checks.
- **Conditional:** CC BY-SA / ODbL / other ShareAlike or database licenses. Legal review must determine whether obligations affect transformed datasets, annotations, weights, model distribution or product delivery. Do not assume the model is automatically or never covered.
- **HOLD / generally unsuitable for training:** CC BY-ND, unclear/custom terms, “research use”, click-through terms not reviewed, or missing underlying image rights. No-derivatives restrictions are incompatible with ordinary image transformation/annotation unless the exact planned use is confirmed permitted.
- **REJECT for commercial PUI89 training:** CC BY-NC, CC BY-NC-SA, CC BY-NC-ND, research-only/non-commercial licenses, or paid commercial licenses without approved purchase.
- A repository's code license does not license the underlying media. A paper's open-access license does not automatically license its dataset.

## 3. Intake efficiency rules

- Screen at dataset/batch level; sample-check files and metadata. Do not demand per-image manual review when one clear license and consistent provenance covers the whole batch.
- Run products and topics independently. Do not wait for all 6 products or all 12 topics.
- Download lawful, manageable batches in priority order; partial dataset selection is allowed when the repository permits it.
- Preserve originals. Every extracted frame, resized image, crop, annotation or augmentation gets a parent-file link and derived-file hash.
- Do not infer video rights from still-image rights or vice versa.
- No bypassing login, access-request, rate-limit, robots, DRM, paywall or click-through restrictions.
- GitHub stores policy, metadata, manifests and code only—not bulk image/video binaries.
- Record UNKNOWN honestly. Unknown rights/provenance blocks Gate B but does not block a lawful A-HOLD quarantine copy.

## 4. Minimum batch manifest

Product/topic IDs; dataset title; canonical URL; publisher/rightsholder; country; acquisition timestamp; exact license/version and archived terms evidence; download/copy basis; source version; capture device/robot/vehicle/sensor and origin/control; file names/types/sizes; SHA-256; privacy/security review; annotation schema; A decision; B decision; C approval; storage locator; reviewer; notes and exclusions.

## 5. Status vocabulary

DISCOVERED → ACCESS-CHECKED → A-PASS or A-HOLD or A-METADATA-ONLY or A-REJECT → QUARANTINED → HASHED → RIGHTS-REVIEW → GATE-B-PASS → GATE-C-PASS → TRAIN-APPROVED → TRAINED → TESTED → VALIDATED.

No status may be skipped or inferred. Documentation-only work is not intake. A source link is not a downloaded file. A hash must be computed from the actual bytes.

## 6. Operational blocker

A permitted binary download/transfer route and a persistent restricted Quarantine destination are required for actual media intake. If unavailable, continue discovery and gate screening, but report **0 binary files imported**. Do not represent GitHub PRs or source registers as completed media intake.

## 7. Global-source screening rule

Search worldwide across universities, public research repositories, government portals, manufacturer datasets, standards bodies and open-data platforms. Exclude China-origin or China-controlled resources. Screen source owner, capture platform, sensors, hosting and upstream dependencies—not merely the country where a dataset was uploaded.

**This addendum supersedes any wording that requires full Gate B clearance before a lawfully copied file can enter restricted Quarantine. It does not relax the requirement for Gate B and Gate C before training.**


---

# Coconut Harvest AI — Global Media Intake Register v1.0

**Topic scope:** P01 four-stage coconut bunch maturity perception; P02 bunch detection, 3D localization, reach/clearance and harvest-scene understanding.

## Candidate sources and decisions

| Source | Evidence / fit | Gate A | Gate B / training |
|---|---|---|---|
| RawRipe (IEEE-linked; 1,630 fruit images, including 150 coconut images; repo states CC BY 4.0) — https://github.com/ai-agriculture-circuits-and-systems/RawRipe | Real RGB fruit images; only raw/ripe labels, not PUI89's four biological stages. README says source images were collected from search engines/agricultural sources; underlying image rights and exact IEEE distribution terms need verification. | A-METADATA-ONLY until original download and underlying rights are confirmed. | HOLD; do not train yet. |
| Coconut Tree Crown, Mendeley Data — https://data.mendeley.com/datasets/w4t73tvrf8/1 | Reported 400 RGB images, CC BY 4.0; exact subset provenance and relationship to paper's larger capture set need verification. | A-HOLD if dataset terms permit copying; capture provenance unresolved. | HOLD pending rights/provenance review. |
| First-party orchard capture | Essential for whole-bunch maturity labels, natural light, occlusion, tree-to-tree variation, distances and ground truth. | Plan only; no capture claimed. | Required for product validation; separate Founder field-capture approval. |

## Required acquisition profile

Prioritize real orchard images/video: whole bunch and close/medium/wide views; four expert-confirmed classes (Young Green, Mature Green, Yellow, Brown); mixed-stage bunches; occlusion, shadow, rain, varied camera distances and tree heights. P02 additionally requires calibrated depth/stereo or measured geometry, bunch/canopy/boom/adjacent-tree spatial relationships and clearance. Split by orchard, tree and visit; never randomize adjacent video frames across splits.

**Current evidence:** candidates only. No binary import, SHA-256, training or validation is claimed.


---

# PUI89 Fast-Track Intake Amendment v1.1 — Standing Gate A Authorization

**Status:** Implemented in the existing unmerged PR branch; documentation/policy only.  
**Applies to:** All six PUI89 products and all 12 research topics. This amendment supplements the Global Media Intake Gate Register v1.0 and the Fast-Track policy. If older wording conflicts with this amendment, this amendment governs Gate A workflow; stricter legal, privacy, safety, commercial-use, no-China, no-paid-resource and no-merge controls remain in force.

## 1. Founder standing authorization for lawful Gate A intake

The Founder grants standing operational authorization to discover, screen, and acquire zero-cost real image, video, and sensor-data batches into PUI89's restricted Quarantine without requesting separate approval for every file or every homogeneous batch, provided all conditions below are met:

- The source offers a public or otherwise authorized route to download/copy the exact files.
- Copying and restricted storage are lawful under the applicable terms and access conditions.
- No known China-origin or China-controlled resource is involved.
- No payment, subscription, paid API, paid cloud, paid GPU, purchase, or other charge is incurred.
- No login, access request, click-through condition, rate limit, robots restriction, DRM, paywall, or other access control is bypassed.
- The files are placed only in an approved restricted Quarantine location, not GitHub or a public folder.
- The source, terms, provenance, acquisition timestamp, filenames, sizes, and SHA-256 are recorded.

This is standing approval for **Gate A acquisition only**. It does not approve training, evaluation, inference benchmarking, model development, publication, redistribution, public release, or product validation. Gate B, Gate C, and their existing Founder approval requirements remain mandatory before any training or evaluation experiment.

## 2. Faster Gate A decision matrix

| Decision | Revised operational rule | Action |
|---|---|---|
| A-PASS — QUARANTINE | Public/authorized download and copying are clearly permitted. Training rights may still be pending. No known prohibited origin or access restriction. | Acquire the original files to restricted Quarantine; inventory and hash. |
| A-HOLD — RESTRICTED QUARANTINE | Copying itself is permitted, but training rights, detailed provenance, capture-device origin, privacy, or third-party rights remain unresolved. | Acquire and retain under restricted access for review only. No training, benchmark, public sharing, or redistribution. |
| A-METADATA-ONLY | It is unclear whether copying is permitted, or required access approval/terms acceptance has not been completed. | Record source URL and evidence only. Do not download binary files. |
| A-REJECT | Copying is prohibited/unlawful, access is malicious/unsafe, or a China-origin/China-controlled resource is confirmed. | Do not acquire. |

**Important correction:** Unresolved AI-training permission is not, by itself, a reason to block a copy whose acquisition and restricted storage are lawful. Unknown country or capture-device origin is not an automatic Gate A rejection; classify A-HOLD when copying is lawful, investigate origin, and block Gate B until the no-China requirement is evidenced. Any positive indication of prohibited China origin/control means A-REJECT.

## 3. Authorized acquisition routes

Prioritize, in order, where terms permit:

1. Official dataset download pages and publisher-hosted archives.
2. University, government, institutional, and research data repositories with explicit download terms.
3. DOI repository files and versioned dataset releases.
4. Public object-storage buckets and official dataset mirrors identified by the rightsholder.
5. Official APIs and bulk-download endpoints within published terms and rate limits.
6. Direct file links and documented repository release assets.

Use browser download, official API, or standard command-line transfer only when available and permitted. A repository being public, a URL being reachable, or a file being technically downloadable does not itself prove copying permission. Do not scrape pages to reconstruct unavailable datasets or bypass controls. Prefer original archives and original media over screenshots, thumbnails, or recompressed copies.

## 4. Batch-first intake; no per-file approval loop

- Treat a homogeneous dataset release/version under one verified set of terms as one intake batch.
- A single batch decision may cover all files in that release, with automated inventory and sample checks.
- Partial batches, selected subsets, and manageable chunks are allowed when the source terms permit selection and copying.
- Start independent batches immediately; do not wait for all six products or all 12 topics.
- Do not require completed annotations, model selection, training splits, or a paper plan before Gate A.
- Do not reject solely because of file count, archive size, video duration, or unfamiliar format; record storage/format limits and acquire a lawful manageable subset.
- Ask the Founder only when a new cost, legal ambiguity that cannot be resolved, exceptional privacy risk, policy exception, or Gate B/C training approval is involved.

## 5. Gate B and Gate C remain unchanged

Before training/evaluation, each batch must still have: documented commercial ML rights for the planned use; verified rightsholder and material provenance; evidence that dataset, publisher, capture platform, sensors, hosting/control plane, and material upstream dependencies are not China-origin/China-controlled; privacy/consent and third-party-rights review; license obligations resolved; quality and leakage-safe split review; and explicit Founder approval for the named batch and experiment.

Gate C still requires permitted model/tool/code licenses, local/free compute, reproducible configuration, dataset hashes/version, train/validation/test separation, safety limits, and rollback. No training is permitted until B and C are PASS.

## 6. Operational execution and honest status

For every batch record: source URL, publisher/rightsholder, country and origin evidence, exact terms/license/version, copy basis, access route, version/date, capture hardware/sensor where known, file inventory, sizes, SHA-256, privacy/security review, A/B/C decisions, storage locator, and exclusions.

Use the sequence: DISCOVERED → ACCESS-CHECKED → A-PASS/A-HOLD/A-METADATA-ONLY/A-REJECT → QUARANTINED → HASHED → RIGHTS-REVIEW → GATE-B-PASS → GATE-C-PASS → TRAIN-APPROVED → TRAINED → TESTED → VALIDATED.

Never call a source link an intake. Never claim a file was imported or hashed without the actual binary and tool evidence. If no permitted download/transfer route or restricted storage is available, report the exact blocker and keep the imported-file count at zero.

## 7. Non-negotiable PUI89 controls

- No China-origin or China-controlled data, models, hardware, sensors, platforms, hosting, suppliers, or material upstream dependencies.
- Commercial-use rights are mandatory for all training/evaluation and commercial product development.
- No Kaggle; no paid services, paid APIs, paid datasets, cloud GPU, purchases, or subscriptions.
- No scraping/circumvention, credential sharing, DRM removal, paywall bypass, or access-control/rate-limit evasion.
- No bulk media in GitHub, Git LFS, public websites, or public folders.
- Preserve originals; derivatives require parent-child lineage and their own rights checks.
- No unapproved GitHub Actions, deployments, physical prototypes, public-road tests, certification claims, or production-readiness claims.
- **NO MERGE WITHOUT EXPLICIT FOUNDER APPROVAL.** Keep all related PRs open and in Draft state. Documentation commits to their existing PR branches are allowed; never merge or deploy.

**Effect:** This amendment removes unnecessary per-file/per-batch approval friction for lawful, zero-cost Gate A intake. It does not weaken legal rights, commercial-use requirements, the no-China policy, privacy, safety, Gate B/C, or Founder control over training and merging.


---

# PUI89 Fast-Track Intake Amendment v1.2 — China-Origin Image/Video Content Exception

**Status:** Implemented in the existing Draft PR branch; documentation/policy only.  
**Scope:** Real still images and original video used as candidate AI-training/evaluation media across all six products and 12 research topics.  
**Authority:** This amendment supersedes earlier blanket wording that rejects image/video media solely because the media was created, captured, published, or depicts content in China. It does not authorize use of prohibited infrastructure, tools, hardware, models, or services.

## 1. Media-origin exception

- **China-origin images and videos are eligible for PUI89 intake.** Their country of creation, capture, publisher location, or depicted subject is not, by itself, a reason to reject the media.
- Apply the same lawful-access, copying, provenance, privacy, security, and commercial AI-training rights checks to Chinese-origin media as to media from any other country.
- A Chinese creator, photographer, vehicle/robot manufacturer, orchard, road, building, or other depicted subject does not automatically disqualify the media.
- The exception applies only to the image/video content and its lawful media files. It does not authorize adopting or connecting China-origin/China-controlled AI models, software, hardware, sensors, cloud/hosting, APIs, platforms, suppliers, or material upstream dependencies as PUI89 technology or infrastructure.
- A source platform or hosting service remains subject to PUI89's separate platform, security, access, and infrastructure restrictions. Do not use a prohibited platform merely because it hosts otherwise useful media. Where the source platform or hosting control is unclear, record it as UNKNOWN and hold that acquisition route for review; seek a permitted rightsholder-authorized route to the same media.

## 2. Gate A — acquisition and Quarantine

For China-origin media, use the ordinary v1.1 standing Gate A authorization:
- Download only through a public or otherwise authorized route where copying and restricted storage are lawful.
- No payment, subscription, paid API, or other charge.
- No scraping/circumvention, credential sharing, DRM removal, paywall bypass, access-control evasion, or rate-limit/robots restriction evasion.
- Store only in restricted Quarantine, never bulk media in GitHub or public folders.
- Record source/rightsholder, canonical URL, media-origin/capture context, exact terms, acquisition timestamp, original filename, size, SHA-256, privacy/security notes, and storage locator.
- If copying permission itself is unclear, use A-METADATA-ONLY; if copying is lawful but other material facts remain unresolved, use A-HOLD. Do not reject solely because the media is Chinese-origin.

## 3. Gate B — training eligibility

China-origin media may proceed to Gate B only when the batch has:
1. Documented rights from the relevant rightsholder/licensor for commercial machine-learning training and evaluation, adaptation/derivatives, and the intended PUI89 product use.
2. Verified provenance and chain of rights; a public URL, free download, or general website terms alone is insufficient.
3. Privacy, consent, publicity, biometric, location, personal-data, and third-party-content review completed, with lawful minimization/redaction where required.
4. License obligations, attribution, database rights, no-derivatives, ShareAlike, and model/output implications resolved.
5. Quality, task relevance, annotation, and leakage-safe split review completed.
6. Explicit Founder approval for the named homogeneous batch and experiment.

**This exception changes geographic eligibility only. It does not waive commercial-use rights, privacy, provenance, safety, or Gate B/C approvals.** A file being quarantined does not mean it is approved for training.

## 4. Decision matrix correction

| Media situation | Gate A treatment |
|---|---|
| Media created/captured in China, lawful copying established | A-PASS or A-HOLD according to ordinary copying/provenance/privacy evidence; never reject only for China media origin |
| Chinese creator/rightsholder or Chinese subject depicted | Not an automatic rejection; verify rights and privacy |
| China-controlled platform, hosting, API, sensor, camera, or other prohibited infrastructure is required for acquisition/use | Do not use that prohibited resource; seek a permitted authorized source route |
| Media origin or provenance unknown | Record UNKNOWN; A-HOLD if copying is lawful; Gate B remains blocked until resolved |
| Copying is unlawful/prohibited or privacy/security risk cannot be lawfully mitigated | A-REJECT |

## 5. Supersession and preserved controls

Where earlier PUI89 documents say that all China-origin media must be rejected, apply this v1.2 exception instead for **image/video content only**. The no-China restriction continues for PUI89 models, software/code, hardware, sensors, platforms, hosting/control planes, APIs, suppliers, and material upstream dependencies. All no-cost, no-Kaggle, no-bypass, restricted-Quarantine, commercial-use, privacy, safety, no-publication, no-merge, and explicit Founder Gate B/C controls remain unchanged.

**Execution rule:** Maximize lawful global image/video intake, including China-origin media, in independent product/topic batches. Do not wait for all six products or 12 topics to clear together. Report actual binary intake only after files are stored and inventoried/hashed in the approved Quarantine location.
