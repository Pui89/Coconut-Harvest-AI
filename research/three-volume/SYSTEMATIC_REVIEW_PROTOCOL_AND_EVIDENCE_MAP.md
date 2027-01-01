# Systematic Review Protocol and Evidence Map — 2026-12-29

## Status

**Protocol and first-pass evidence map prepared; systematic review NOT complete.** Searches used accessible publisher/index pages and web-accessible scholarly records. No complete Scopus, Web of Science, IEEE Xplore, CNKI or Crossref bulk export was performed. One GPT-assisted screener conducted the first pass; independent duplicate screening and full-text eligibility adjudication have not occurred. No PRISMA flow counts are claimed.

PRISMA 2020 checklist: https://www.prisma-statement.org/PRISMAStatement/Checklist. This evidence map must not be labelled a completed PRISMA-compliant systematic review.

## Questions

- RQ1 / V1: synthetic-data generation and evaluation for agricultural fruit appearance, detection, segmentation and OOD recognition; simulator validity and synthetic-to-real transfer.
- RQ2 / V2: coconut/fruit 3D localization, RGB-D/depth sensing, uncertainty calibration, target association and robot-specific reachability.
- RQ3 / V3: agricultural robot motion planning, dynamic hazards, safety supervision, fault diagnosis and recovery; reported simulation/lab/field validation.

## Eligibility

Include peer-reviewed journal/conference papers and reviews published 2018–2026 on agriculture/fruit/coconut harvesting, synthetic data, crop perception, RGB-D localization, kinematics/reachability, path planning, machinery safety, faults or recovery. Adjacent crops (apple, strawberry, tomato, blueberry) are methodological evidence only, not coconut-specific evidence. Exclude duplicates, unverified DOI/title pairs, marketing material and unrelated general computer vision. Preprints are discovery leads, not peer-reviewed included studies unless a journal version is verified. Standards are mapped separately.

## Sources and limits

| Source | First-pass use | Limit |
|---|---|---|
| ScienceDirect, MDPI, Frontiers, PLOS, Scientific Data | Publisher records/full text | Search ranking and access vary |
| DOI resolver and scholarly indexes | Exact DOI/title and selected metadata checks | Not a Crossref bulk export |
| PubMed | Agricultural safety record discovery | Limited robotics coverage |
| IEEE Xplore | Record/abstract discovery where accessible | Full-text access not assured |
| Scopus, Web of Science, CNKI | Not searched systematically | Institutional/database access required |
| ISO official catalogue | Standards edition/title pages | Full standards text not freely available |

Last search date: **2026-12-29**. Refresh immediately before submission.

## Search strings

Run each string separately in each selected database, preserve native syntax, export all records, and record returned counts and exact date.

**Shared synthetic-data / agricultural vision**

`("synthetic data" OR "simulated data" OR "procedural generation" OR "domain randomization" OR "digital twin") AND (agricultur* OR orchard OR fruit OR coconut OR harvesting) AND (vision OR detection OR segmentation OR classification OR benchmark OR "ground truth")`

**V1 coconut appearance / OOD**

`(coconut OR fruit) AND (appearance OR maturity OR ripeness OR colour OR color OR texture) AND (robot* OR vision OR classification OR detection) AND (synthetic OR simulator OR dataset OR "open set" OR OOD)`

**V2 depth / localization / reachability**

`(coconut OR fruit OR orchard) AND ("RGB-D" OR depth OR "point cloud" OR localization OR localisation OR "3D pose") AND (harvest* OR picking robot) AND (reachability OR workspace OR kinematic* OR collision OR uncertainty)`

**V3 safety / planning / recovery**

`("agricultural robot" OR "harvesting robot" OR "orchard robot") AND ("dynamic obstacle" OR "motion planning" OR "path planning" OR safety OR fault OR recovery OR "fail safe") AND (uncertainty OR verification OR validation OR collision OR supervisor)`

**Direct coconut robotics**

`coconut AND (robot OR robotic) AND (harvesting OR picking) AND (detection OR localization OR localisation OR maturity OR manipulator OR climbing OR safety)`

## Screening and extraction

1. Export title, authors, year, venue, DOI, abstract, database ID and URL.
2. Deduplicate by DOI, then normalized title/first author/year; retain duplicate-resolution log.
3. Screen title/abstract and record include/exclude/uncertain plus reason.
4. Retrieve full texts; mark unavailable full texts rather than silently excluding.
5. Use two independent human reviewers for title/abstract and full-text screening; resolve disagreement by discussion/third reviewer. GPT is not an independent human reviewer.
6. Extract crop/task/sensor/algorithm/data type/ground truth/family counts/baselines/metrics/uncertainty/hardware/validation level/limitations/DOI/licence.
7. Synthesize by volume and evidence level. Do not pool heterogeneous metrics.
8. Generate PRISMA flow only from actual exported and screened counts.

## First-pass evidence map

### V1 — synthetic data and agricultural vision

| Study | DOI | Relevance / boundary |
|---|---|---|
| Barth et al. (2018), agricultural semantic-segmentation synthesis | 10.1016/j.compag.2017.12.001 | Capsicum dataset; not coconut |
| Ward & Moghadam (2020), species-gap learning for plant phenotyping | 10.1016/j.cviu.2020.103009 | Plant phenotyping; adjacent method |
| Schieber et al. (2024), indoor synthetic-data systematic review | 10.1016/j.cviu.2023.103907 | Synthetic-data methods |
| Moonen et al. (2026), three agricultural synthetic datasets and real/simulated benchmark | 10.3390/agriengineering8100414 | Explicitly addresses real/synthetic gap |
| Hueller et al. (2026), synthetic fruit-detection datasets | 10.1016/j.atech.2026.102605 | Apple; high direct competition for synthetic data claims |
| Ushiroji & Fujinaga (2026), virtual tomato-harvesting dataset generation | 10.1016/j.atech.2026.101947 | Procedural/virtual data generation; adjacent crop |
| Mandava et al. (2024), coconut maturity classification | 10.1016/j.matpr.2023.09.071 | Direct coconut-specific comparator |
| Fu et al. (2025), coconut-cluster detection under occlusion | 10.25165/j.ijabe.20251801.9031 | Direct coconut-specific comparator |
| Fu et al. (2026), multi-target coconut recognition/picking-point localization | 10.1016/j.compag.2026.111429 | Direct recent competing perception work |
| Owais et al. (2025), blueberry robotic-vision dataset | 10.1038/s41597-025-06263-3 | Adjacent-crop dataset/validation context |

### V2 — depth localization and reachability

| Study | DOI | Relevance / boundary |
|---|---|---|
| Wang et al. (2022), geometry-aware apple grasp estimation | 10.1016/j.compag.2022.106716 | Fruit grasp geometry |
| Liu et al. (2024), RGB-D and Bi-RRT orchard manipulator planning | 10.3390/s24248113 | Existing RGB-D/arm planning baseline |
| Zhang et al. (2024), automated apple harvesting robot field evaluation | 10.1002/rob.22268 | Real robot/field comparator |
| Han et al. (2025), reachability/inverse-reachability maps | 10.3390/agriengineering7120417 | Existing reachability approach |
| Bhattacharya et al. (2025), detect/segment/cluster apple localization | 10.1016/j.atech.2025.101642 | Orchard localization comparator |
| Hossain et al. (2026), depth-aware RGB-D back-projection | 10.3390/robotics15020047 | Depth noise/3D localization comparator |
| Hu et al. (2026), multi-view RGB-D localization under occlusion | 10.1016/j.compag.2025.111221 | Calibration and multi-view comparator |

### V3 — planning, safety and recovery

| Study / standard | DOI or ID | Relevance / boundary |
|---|---|---|
| Aby et al. (2024), autonomous agricultural-machine risk assessment | 10.13031/jash.15756 | Agricultural safety context |
| ISO 12100:2010 | ISO 51528 | Machinery risk assessment/reduction; verify status |
| ISO 18497-1/-2/-3/-4:2024 | ISO 82684/82686/82687/82688 | Autonomous agricultural machinery design, obstacle protection, operating zones, verification |
| Song et al. (2026), risk-aware orchard path planning | 10.1016/j.compag.2026.112015 | Direct planning competition |
| Wu et al. (2026), review of harvesting manipulator/planning research | 10.3390/agronomy16191915 | Review of 86 studies; identifies field-validation gaps |
| Sun et al. (2026), vision-based fault diagnosis/self-recovery | 10.1016/j.aiia.2026.05.009 | Strawberry robot; in press at audit date |
| Ge et al. (2026), morphology-aware MPPI and clearance bound | 10.3389/frobt.2026.2033499 | Dynamic geometry/continuous-clearance competitor; physical indoor analogue |
| Xu (2026), harvest target positioning and arm obstacle avoidance | 10.3389/fmech.2026.1741396 | Adjacent method |
| Fu et al. (2026), Push-or-Avoid DRL harvesting | 10.3390/agriculture16060670 | Obstacle-aware orchard harvesting |
| Zhao et al. (2026), review of manipulator planning under uncertainty | 10.1016/j.atech.2026.102418 | Direct overlap with generic planning claims |

## Consequences for novelty

- **V1:** synthetic-data generation, auto-labeling and domain randomization are established. Current contribution must be bounded to family-disjoint synthetic visible-appearance/OOD benchmarking. No biological maturity or sim-to-real claim.
- **V2:** coconut multi-target detection and picking-point localization already exist; RGB-D, point clouds, Bi-RRT and reachability maps are established. Current low precision and incomplete robot geometry block a useful reachability claim.
- **V3:** risk-aware planning, fault recovery and morphology-aware clearance methods already exist. Current study is a finite simulator benchmark with oracle future occupancy, generic arm geometry and sampled collision reference.

## Completion gates

- [ ] Search Scopus and Web of Science with exported records or document access limitations.
- [ ] Search IEEE Xplore, ScienceDirect, PubMed, SpringerLink, Crossref and CNKI where relevant.
- [ ] Publish record-level screening ledger and exclusion reasons.
- [ ] Obtain independent second human screener; resolve disagreements.
- [ ] Retrieve and assess all eligible full texts.
- [ ] Complete citation chaining and update search before submission.
- [ ] Produce PRISMA 2020 flow/checklist from real counts.
- [ ] Reassess novelty after full screening.

**Decision:** structured first-pass evidence map only; systematic review remains OPEN.
