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


---

# PUI89 Fast-Track Intake Amendment v1.3 — Expanded Research, Standards & Q1 Evidence Intake

**Status:** Policy amendment committed to each product's existing Draft PR branch.  
**Purpose:** Increase lawful real-world media and evidence intake substantially across all six products and 12 research topics, while separating research/publication eligibility from commercial product-training eligibility.  
**Priority:** Batch-first, cross-product reuse, maximum lawful zero-cost intake.  
**No merge, deployment, paid acquisition, or training authorization is implied by this amendment.

## 1. Replace the single-lane intake mindset with four independent eligibility lanes

Every candidate source/batch must be screened for the lanes below. A batch may qualify for one lane while being blocked from another. Do not discard a useful lawful research dataset merely because it cannot be used for commercial model training.

| Lane | Permitted use after its gate | Does NOT authorize |
|---|---|---|
| **T — Commercial Training** | Commercial AI training, fine-tuning, evaluation and product development after Gate T approval | Use before rights, privacy, provenance and Founder approval |
| **R — Scholarly Research** | Non-commercial academic analysis, statistical study, method comparison and Q1 manuscript research where the dataset terms permit those activities | Commercial product training, commercial deployment, or rights not granted by the license |
| **B — Benchmark / Reproducibility** | Reproduce a published benchmark or compare methods within the dataset's stated research/evaluation terms | Training or redistribution unless separately licensed |
| **M — Metadata / Reference** | Source discovery, bibliographic review, standards mapping and dataset documentation | Downloading, copying, training, or reproducing protected media |

**Important:** The same dataset can be R-PASS and T-HOLD/REJECT. Keep these decisions separate in the register. Research-only eligibility never silently converts into commercial training rights.

## 2. Expand what PUI89 may intake

Subject to the applicable lane's rights and privacy checks, intake is not limited to ordinary RGB photographs. Candidate material includes:
- Original still images, image sequences, burst/continuous frames, and video clips.
- RGB, stereo, depth, thermal/infrared, multispectral and event-camera imagery.
- LiDAR/range captures, point clouds, 3D scans, depth maps, calibrated camera data and spatial ground truth.
- Sensor-synchronized recordings, ROS/robotics bags, driving/ride recordings, teleoperation logs and time-series synchronized with visual media.
- Object/instance/semantic segmentation masks, bounding boxes, keypoints, pose, tracking, optical flow, depth/geometry labels, terrain and obstacle labels, and human-reviewed annotations.
- Field-condition metadata: lighting, weather, surface, water depth, road/orchard/indoor context, camera position, sensor model, calibration and capture conditions.
- Published tables, protocols, benchmark definitions, evaluation metrics, annotation manuals and supplementary research material, subject to their own terms.

Prioritize original full-resolution media and usable sequences over thumbnails, marketing collages, synthetic-only collections or duplicate reposts. Keep synthetic and simulated material in a separately labeled category; never report it as real-world evidence.

## 3. Broaden acceptable lawful source routes

Search and screen in parallel across:
1. University and institutional repositories, research data repositories, DOI records and supplementary files.
2. Government, public-sector, municipal, transport, agriculture, road-safety, disaster-management and environmental open-data portals.
3. Public-domain and openly licensed archives, libraries, museums and scientific collections.
4. Dataset authors' official pages, lab pages, project repositories, institutional object storage and publisher-linked data archives.
5. Original manufacturers, vehicle/robot/sensor makers, agricultural operators, fleet operators, orchard owners, facilities, research groups and media creators who explicitly authorize the intended use.
6. Official challenge/benchmark releases and competition archives only where their terms allow the relevant lane; no Kaggle.
7. Rights-holder-authorized mirrors and direct file/release assets where the source terms and provenance can be verified.
8. Open-access journal supplementary datasets and research artifacts, with article text, figures, dataset files and underlying media assessed as separate rights objects.

Do not treat search-engine visibility, a public URL, an open repository, a free download, a DOI, or a journal article's open-access status as proof that its embedded media can be copied, trained on, or republished.

## 4. License-aware eligibility — do not over-reject, do not over-claim

Assess each asset and intended use, not just the repository label:
- **CC0 / public domain:** candidate for T/R/B, subject to provenance, privacy, third-party rights and jurisdiction checks.
- **CC BY:** candidate for T/R/B if commercial ML, adaptation and intended use are permitted and attribution obligations can be met.
- **CC BY-SA:** candidate only after legal review of ShareAlike scope, adaptations, dataset/database rights, model/output implications and downstream obligations. Do not assume it is automatically compatible or incompatible.
- **CC BY-NC / other non-commercial terms:** may qualify for R/B only where the exact research activity and publication are permitted; never T.
- **CC BY-ND / no-derivatives:** do not assume transformations, annotation, preprocessing, training or derivative use are permitted. Normally M-only pending legal review; consider R/B only for clearly allowed unmodified analysis.
- **Research-only / academic-only / evaluation-only:** R/B only within the precise terms; never T.
- **Custom, unclear, conflicting, missing or third-party rights:** M-only or HOLD until clarified.
- **No license / unclear copying permission:** metadata only; do not download binary media unless another clear legal basis or direct authorization exists.

A Q1 paper's scholarly purpose does not itself override dataset terms, copyright, database rights, privacy, or commercial-use restrictions. Separate permissions may be needed to reproduce images, tables, maps, or substantial excerpts in the manuscript.

## 5. Gate A — batch acquisition without unnecessary per-file approval

Standing Founder authorization remains for lawful, zero-cost Gate A acquisition into restricted Quarantine. Extend batch processing as follows:
- One official release/version or one clearly defined homogeneous collection may be processed as a batch.
- Screen all six products and 12 topics independently; do not block a valid batch because another product/topic is unresolved.
- Permit cross-product candidate tagging. A road, terrain, obstacle, weather, depth or scene dataset may be relevant to multiple products; record each proposed use separately.
- Use automated file inventory, format/size checks, duplicate detection and SHA-256 hashing after lawful acquisition.
- Acquire partial subsets where permitted if the complete archive is too large; record selection method and excluded items.
- Preserve original files unchanged. Store derived frames, resized copies, annotations and converted formats separately with lineage to original hashes.
- A-PASS means only that copying into restricted Quarantine is allowed. It is not T-PASS, R-PASS, or permission to publish.
- If copying permission is clear but origin, sensor provenance, privacy or downstream license scope is unresolved, use A-HOLD and keep the batch restricted.
- If copying permission is unclear, use A-METADATA-ONLY; do not download binaries.
- Reject only where copying/use is unlawful or prohibited, access controls would need bypassing, or risks cannot lawfully be mitigated.

No payment, subscription, paid API, cloud GPU, paid dataset, credential sharing, DRM removal, paywall bypass, scraping/circumvention, access-control evasion, or rate-limit/robots evasion.

## 6. Gate T — commercial product training

Before any commercial training, fine-tuning or product-development use, confirm:
1. Explicit commercial ML training/evaluation/adaptation rights for the exact files and intended use.
2. Rights-holder and chain-of-title/provenance evidence, including third-party media embedded in a dataset.
3. Privacy, consent, publicity, biometric, location and personal-data compliance.
4. License and database obligations, attribution, ShareAlike, no-derivatives and redistribution restrictions.
5. Security, quality, duplicate/leakage and annotation checks.
6. Approved model/tool/code licenses and non-prohibited infrastructure.
7. Explicit Founder approval of the named dataset version, use, model/experiment and training run.

No dataset may be called commercially trainable based solely on being public, free, open access, or labeled “research dataset”.

## 7. Gate R/B — Q1 research and standards evidence

Before scholarly analysis or benchmark use:
1. Confirm that the exact license/terms permit the proposed research, analysis and evaluation.
2. Record dataset citation, DOI/version, authors, institution, access date, license, limitations and required attribution.
3. Maintain a reproducible protocol: research question, dataset version/hash, inclusion/exclusion criteria, splits, metrics, baselines, code/tool versions and environment.
4. Record sample counts, class balance, geographic/seasonal/device diversity, missingness, annotation quality, known bias and limitations.
5. Prevent train/test leakage and distinguish external test sets from training data.
6. Do not claim field validation, safety certification, standards compliance, or product readiness from dataset-only experiments.
7. Obtain separate permission for any reproduced photograph, figure, map, table or substantial dataset excerpt in the manuscript.
8. Report negative, inconclusive and failed results; do not select only favorable outcomes.

For standards work, create a **requirements-to-evidence matrix**: standard/edition/clause, requirement summary, applicability, test method, measurable acceptance criterion, evidence source, test record, result, gap and responsible owner. Use lawful standards catalogues and official public summaries for discovery. Standards texts are often copyrighted or licensed; do not download, copy, reproduce or redistribute full standards without authorized access. Cite exact edition and clause only when legitimately available. Dataset experiments are supporting evidence, not proof of compliance.

## 8. Cross-product intake priorities

Use a shared evidence pool with product/topic tags rather than six isolated silos. Prioritize high-reuse real-world data:
- **Coconut Harvest AI:** coconut bunch/tree images and videos, maturity stages, orchard scenes, occlusion, lighting, depth/stereo, camera calibration, localization and manipulation/harvest evidence.
- **Sentinel:** real legged-robot terrain, stairs, slopes, rubble, vegetation, wet/loose surfaces, obstacles, falls/recovery, locomotion video, depth/LiDAR and synchronized robot logs.
- **AI HOME:** common-area indoor scenes, kitchen hazards, spills, smoke/steam/heat cues, object interaction, clutter, depth/thermal and privacy-safe human activity; exclude face identification and private-room surveillance.
- **AI NOMAD:** wheeled mobile robot and suitcase-scale navigation, sidewalks, ramps, curbs, lifts, stations, crowds, luggage interaction, obstacle avoidance, localization and battery/telemetry datasets.
- **PUI89 AI Global SUV:** real road/off-road/weather/flood/wading visibility, terrain, potholes, water-depth context, camera/depth/LiDAR, vehicle dynamics and driver-assistance evidence; advisory-only safety boundary remains.
- **PUI89 AI Step-Through Scooter:** real two-wheel/step-through road scenes, riders/vehicles/obstacles, wet roads, shallow flooding, potholes, visibility, stability-related perception and synchronized sensor evidence; AI remains read-only/advisory.

Shared AI Core may reuse eligible assets across products only where the license and consent cover each intended use. Record per-product authorization; never assume that permission for one use automatically extends to all six products.

## 9. Required batch register fields and reporting

For every batch record:
- Batch ID; product(s); research topic(s); lane(s) T/R/B/M; source and canonical URL; authors/rightsholder; institution/country; media capture country where known; camera/sensor/platform provenance; dataset title/version/DOI; exact license and terms URL; copying basis; commercial/research permissions; privacy status; access date; original filenames; file count, total bytes, formats, dimensions/frame rates where relevant; SHA-256 manifest; Quarantine locator; duplicate/quality review; annotations; known limitations; Gate A/T/R/B decisions; reviewer; Founder approval reference; and permitted manuscript citation/reproduction status.
- Report separate counts for discovered sources, metadata-only, authorized batches, binary files actually quarantined, hashed files, T-approved files, R-approved files, benchmark-approved files, excluded files, and training/evaluation runs.
- Never count URLs, thumbnails, screenshots of search results, or source records as acquired media.
- Never call a dataset “ready to train” unless T-Gate is passed. Report R-only and B-only resources separately.

## 10. Preserved restrictions and supersession

This v1.3 amendment expands intake lanes, media modalities, source routes and scholarly research eligibility. It does not waive lawful copying, commercial rights for T, privacy, provenance, security, safety, explicit Founder approval for training, no-cost constraints, no-Kaggle, no-bypass, restricted Quarantine, or no-binary-in-GitHub rules. The v1.2 China-origin image/video content exception remains in force. China-origin media is not automatically rejected; prohibited China-origin/China-controlled technology and infrastructure remain excluded from PUI89's technology stack.

**Execution principle:** Maximize lawful zero-cost evidence intake across six products × 12 topics. Separate what can be stored, what can be studied, what can be benchmarked, what can be commercially trained, and what can be reproduced in a Q1 paper. Do not delay eligible work while unrelated batches are reviewed.


## v1.4 — Operational Source Queue & Batch Execution Register (2026-12-12)

This section converts the intake policy into a source-by-source work queue. It is a discovery and screening register, **not evidence that any binary files have been downloaded, quarantined, hashed, or approved for training**. Recheck the exact release/version and terms immediately before acquisition. No dataset is T-approved by this register.

### Current candidate batches

| Product | Candidate / official source | Evidence and intended fit | Initial lane / gate | Required next action |
|---|---|---|---|---|
| Coconut Harvest AI | [Wikimedia Commons — Coconut bunch.jpg](https://commons.wikimedia.org/wiki/File:Coconut_bunch.jpg) | Single real coconut-bunch photograph; page states unrestricted commercial reuse and modification. Useful only as a tiny pipeline/label-schema smoke test, not a representative training set. | A-PASS candidate; T-HOLD until original file, attribution, provenance and rights record are captured. | Inspect original file and full structured license/source history; acquire one file only if direct download and terms are confirmed; record attribution. |
| Coconut Harvest AI | [RawRipe](https://github.com/ai-agriculture-circuits-and-systems/RawRipe) and [Coconut Tree Crown (Mendeley)](https://data.mendeley.com/datasets/w4t73tvrf8/1) | Potential fruit maturity / coconut crown images. Repository-level license statements do not alone prove rights in every embedded image or exact subset. | M-only / A-HOLD pending item-level provenance and terms. | Verify individual image rights, capture context, labels and source chain; do not train yet. |
| PUI89 Sentinel | [ANYmal GrandTour](https://grand-tour.leggedrobotics.com/) | 150k images, 40k LiDAR point clouds, 49+ environments; data CC BY-SA 4.0, commercial reuse allowed subject to ShareAlike. | R/B candidate; T-HOLD pending legal review of ShareAlike, derivatives and model implications. | Verify data version, sensor/platform provenance, file manifest and obligations; select a small lawful subset for review. |
| AI HOME | [MDDRobots v3 (Zenodo)](https://zenodo.org/records/15340287) | Real indoor RGB image sequences from moving cameras, including robot-mounted cameras; CC BY 4.0; faces manually blurred in recordings containing people. | A-PASS candidate; T-Gate review still required. | Verify exact v3 files, capture-device provenance, privacy controls, citation and dataset terms; then quarantine a small subset. |
| AI HOME | [MolmoAct Dataset](https://kineticblocks.com/open-data/molmoact-dataset) | 10,000+ robot trajectories; RGB, proprioception, actions and language; CC BY 4.0 reported; full dataset reported around 814 GB. | T-HOLD / scale-limited candidate. | Do not attempt full download. Inspect official repository terms, hardware/camera provenance and available small subset; use only if rights and storage capacity are confirmed. |
| AI NOMAD | [Verti-Wheelers (George Mason Dataverse)](https://dataverse.orc.gmu.edu/dataset.xhtml?persistentId=doi:10.13021/ORC2020/QSN50Q) | Public ROS bag files from teleoperated wheeled robots on vertically challenging terrain; CC0 1.0. Relevant to mobility, obstacle and terrain perception, not suitcase-specific appearance. | A-PASS candidate; T-Gate verification required. | Inspect file inventory, robot/sensor provenance and metadata; select one small public ROS bag for initial pipeline review. |
| PUI89 AI Global SUV | [Zenseact Open Dataset](https://zod.zenseact.com/) | 100k curated camera images; 1,473 sequences and 29 drives with sensor data; CC BY-SA 4.0; multi-country European vehicle fleet. | R/B candidate; T-HOLD pending ShareAlike and vehicle/sensor/privacy review. | Inspect current terms, SDK, sensor/vehicle provenance and subset sizes; define a small sequence-level evaluation slice. |
| PUI89 AI Step-Through Scooter | [Visaitech Mixed-Traffic Vehicle Detection](https://huggingface.co/datasets/visaitech/vehicle-mixed-traffic-detection) | Early v0.1 release reports 293 annotated dashcam frames from six videos, plus a larger raw clip archive; CC BY 4.0 stated by dataset card. | A-HOLD / T-HOLD pending source rights, privacy and exact archive terms. | Verify author/source chain, raw video availability, consent/anonymization and file-level license before any binary copy. |
| PUI89 AI Step-Through Scooter | [MOTOR two-wheeler rider dataset](https://varuniiith.github.io/MOTOR-Dataset/) | 1,629 annotated sequences, 25+ hours, multi-view video and telemetry; CC BY-NC 4.0. Strong research relevance but explicitly non-commercial. | R/B only if exact research/publication use is permitted; never T. | Record citation and non-commercial restriction; use only for eligible non-commercial research/benchmark, never product training. |
| PUI89 AI Step-Through Scooter | [Scooter Image Classification Dataset](https://images.cv/dataset/scooter-image-classification-dataset) | 189 scooter images; page states CC0. Single-class images are weak coverage for road perception. | A-HOLD pending original-source and item-level license verification. | Verify image provenance and original source rights; if confirmed, use only as a small scooter-object smoke test. |

### Batch execution order

1. **First-pass small batches:** MDDRobots v3 (HOME), Verti-Wheelers (NOMAD), Commons coconut single-image candidate (Coconut), and the small scooter CC0 candidate only after item-level rights verification.
2. **Second-pass research/evaluation:** GrandTour (Sentinel), ZOD (SUV), MOTOR (Scooter R/B only). Keep ShareAlike and non-commercial restrictions explicit.
3. **Conditional / hold:** RawRipe, Coconut Tree Crown, MolmoAct, Visaitech mixed-traffic archive. No binary acquisition until the specific unresolved rights, provenance, privacy, or size issue is cleared.
4. **No paid route:** Kled and commercial motorcycle dataset vendors are excluded from the current zero-cost intake queue. No paid sample, subscription, API, GPU, or procurement.

### Acquisition and verification record

For every batch, record: official source URL; exact version/release; access date; author/rightsholder; exact license text and version; file-level terms; commercial-training permission; research/benchmark permission; capture country and device/sensor/platform; privacy/consent review; selected filenames and byte sizes; SHA-256 per file; Quarantine locator; and gate decision. Preserve original files. A URL, preview, thumbnail, web search result, or repository README is not an acquired media file.

**Operational truth at v1.4 creation:** no new media binaries have been confirmed in PUI89 Quarantine by this update; no new SHA-256 file manifest has been generated; no new training run has been performed. Report counts separately for discovered sources, metadata-only records, authorized batches, actual quarantined files, hashed files, T-approved datasets, R-approved datasets, B-approved datasets and completed runs.

### Execution limitation and fallback

The current connected GitHub interface supports text/repository operations, not arbitrary binary downloads from Dataverse, Zenodo, Hugging Face or Wikimedia into a restricted persistent Quarantine store. Do not place dataset binaries in GitHub. If an approved persistent storage/download connector becomes available, execute the small batches above immediately; otherwise retain these as screened source candidates and do not misreport intake as completed.

### Pull-request safety

All changes remain on the existing feature branch and in an open Draft PR. Do not merge, deploy, enable Actions, or modify the main branch without separate Founder approval.


## v1.5 — Verified First-Batch Selection & Acquisition Readiness (2026-12-12)

This is an execution update to v1.4, based on inspection of the official repository records. It narrows the first acquisition targets and records practical download constraints. It does not claim files were downloaded.

### First-batch decisions

**HOME — MDDRobots v3 (Zenodo DOI 10.5281/zenodo.15340287)**
- Official record confirms CC BY 4.0, mandatory citation to Wozniak et al., *Scientific Data* 12, 817 (2025), DOI 10.1038/s41597-025-05124-3.
- The record lists 89,550 RGB PNG images in 20 ZIP files, with total size shown as 34.3 GB in the description and 36.3 GB in the file table. Use the larger file-table total for storage planning until reconciled.
- Camera subsets are explicitly separated: RobotPiCamera and Xtion are robot-mounted; GoPro, iPhone and P40Pro are hand-held. The P40Pro subset is excluded from the initial selection until capture-device provenance is resolved. Do not treat the whole dataset as robot-mounted.
- Faces are reported manually blurred. This does not remove the need to check residual personal data and the full record's terms.
- **Initial target:** inspect README and one robot-mounted subset's official preview/metadata first. Do not download the full dataset. A small actual file subset is only eligible after a transfer route can preserve provenance and hashes.
- **Gate:** A-HOLD for binary acquisition pending restricted Quarantine transfer path and capture-device/privacy review; R/B research candidate; T-Gate review required before commercial training.

**NOMAD — Verti-Wheelers v3.2 (Dataverse DOI 10.13021/ORC2020/QSN50Q)**
- Official record confirms CC0 1.0 and 150 public files containing teleoperated wheeled-robot demonstrations over vertically challenging terrain.
- The repository says the dataset is too large for one-click bulk download. The visible file listing includes individual ROS bag files commonly around 100–325 MB; its page notes a 100 MB limit for selected GUI downloads and directs larger-file users to the Data Access API.
- **Initial target:** select one individual public ROS bag only after API transfer into restricted Quarantine is available; retain the dataset DOI, version, filename, published size, repository MD5 and locally computed SHA-256.
- **Gate:** A-HOLD for binary acquisition pending transfer path and inspection of bag contents, robot/sensor provenance and personal-data risk. CC0 supports broad reuse but does not replace privacy/security/provenance review.

### Acquisition readiness (verified, not acquired)

| Dataset | Official version / license | Scale / transfer finding | Current decision |
|---|---|---|---|
| MDDRobots | Zenodo v3 / CC BY 4.0 | 20 ZIPs; 34.3 GB description vs 36.3 GB file table | Research candidate; small robot-mounted subset only after Quarantine path |
| Verti-Wheelers | Dataverse v3.2 / CC0 1.0 | 150 public ROS bags; individual files, API needed for files over 100 MB | Research and commercial-training candidate subject to provenance/privacy and Gate T |

### Required execution sequence
1. Establish an approved, persistent, access-controlled, zero-cost Quarantine destination with a working binary-transfer route. Do not store binaries in GitHub.
2. Fetch the smallest useful authorized sample or one individual ROS bag; preserve original bytes and source metadata.
3. Compute SHA-256 locally; compare repository-published MD5 where available; record both without treating MD5 as a substitute for SHA-256.
4. Inspect archive/bag contents, camera/sensor make and model, capture platform, embedded metadata, privacy and annotation quality.
5. Assign independent A, R, B and T decisions. No commercial training until T-Gate and named-use Founder approval are complete.

**Verified status at this amendment:** 0 new binary files confirmed in PUI89 Quarantine; 0 new SHA-256 manifests; 0 new T-approved datasets; 0 new training runs. These counts must change only after the actual files and evidence exist.

**No automatic permission or spending:** This update authorizes no paid storage, cloud compute, API, subscription or procurement. It does not authorize GitHub Actions, merging, deployment, public redistribution or physical testing.
