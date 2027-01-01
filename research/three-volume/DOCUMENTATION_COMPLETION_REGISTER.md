# Three-Volume Research — Documentation Completion Register

**Date:** 2026-12-31  
**Repository:** [Pui89/Coconut-Harvest-AI](https://github.com/Pui89/Coconut-Harvest-AI)  
**Working branch:** `research/three-volume-parallel-plan-20261228`  
**Current source/documentation baseline:** `cac943b6e199012009cb142f83e3099a35c2ece8`  
**Document state:** GPT documentation pass complete for the current evidence snapshot.  
**Submission state:** NO-GO — only the retained PSP-C03/Volume 3 manuscript remains in the publication plan.

## 1. Retained publication manuscript

| Paper | Final working title | English manuscript | Thai manuscript | Evidence boundary / outstanding scientific gate |
|---|---|---|---|---|
| PSP-C03 / Volume 3 | *Scenario-Based Fail-Closed Dynamic-Hazard Verification and Recovery Planning for Robotic Coconut Harvesting in Synthetic Orchard Environments* | [EN](manuscripts/VOLUME_3_MANUSCRIPT_EN.md) | [TH](manuscripts/VOLUME_3_MANUSCRIPT_TH.md) | Fresh seed-20261231 run: static planner 74/200 collisions vs time-expanded 0/200 (oracle occupancy); retreat 252/500 verified; compound-fault STOP_HOLD 500/500. Generic geometry and sampled reference remain; no physical safety proof. |

PSP-C01/Volume 1 and PSP-C02/Volume 2 have been removed from the publication manuscript plan. Their protocols, source code, tests, datasets, figures and historical evidence are retained as technical research assets, not deleted.

The Thai manuscripts are harmonized working companions, not certified translations. All numerical results are synthetic and must be read with the limitations stated in each paper.

## 2. Documentation inventory — completed for current evidence snapshot

| Document family | Location | Status |
|---|---|---|
| Retained English manuscript | `manuscripts/VOLUME_3_MANUSCRIPT_EN.md` | Draft D; evidence-bounded; not submission-ready |
| Retained Thai companion manuscript | `manuscripts/VOLUME_3_MANUSCRIPT_TH.md` | Corrected and harmonized working draft; not submission-ready |
| Withdrawn publication drafts | PSP-C01/Volume 1 and PSP-C02/Volume 2 manuscript files removed; underlying technical research assets retained | Not publication targets |
| Volume protocols (EN/TH) | `VOLUME_1/2/3_PROTOCOL*.md` | Present; research design and scope contracts |
| Preregistration and evaluation matrix | `EXPERIMENT_PREREGISTRATION_AND_EVALUATION_MATRIX.md` | Present; prospective protocol |
| Shared synthetic-data contract | `common/SYNTHETIC_DATA_CONTRACT.md` | Present; deterministic simulator-truth boundary |
| Renderer/3D engine documentation | `PROCEDURAL_RENDERER.md`, `3D_ENGINE_IMPLEMENTATION_NOTE.md` | Present |
| Literature and novelty register | `LITERATURE_NOVELTY_GAP_REGISTER.md` | Focused review; systematic review still open |
| Journal screening / zero-cost policy | `JOURNAL_SCREENING_ZERO_COST_POLICY.md` | Present; no journal approved |
| Publication readiness plan | `PUBLICATION_READINESS_AND_PARALLEL_WORKPLAN.md` | Updated to current evidence and blockers |
| Master completeness audit | `MASTER_COMPLETENESS_AUDIT.md` | Current-head evidence and artifact recorded |
| Figures | `figures/*.svg` (six figures) | Present; exploratory synthetic results only |
| Research README and root README | `research/three-volume/README.md`, repository root `README.md` | Cross-linked to final working titles and register |

## 3. Latest verified software/simulator evidence — 2026-12-31

- [Coconut Research CI run 52820934589](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52820934589) — success on tested source commit `0c7dd505fb6a7ac3f5e90d6782855ea86c175853`.
- [Evidence artifact 18270791114](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52820934589/artifacts/18270791114) — SHA-256 `a6563617092098646e0dbe01a428caed2c168e630690640c17061267d3a22b22`.
- Research tests: 24/24 standard-library + 116/116 three-volume = **140/140 passed**; all 12 PR workflows succeeded.
- Full metrics and limitations: [INTEGRATED_RERUN_REPORT_2026-12-31.md](INTEGRATED_RERUN_REPORT_2026-12-31.md).
- Integrated synthetic metadata, rendering audit, V1/V2/V3 benchmark steps, dynamic-retreat and compound-fault campaigns completed; evidence artifact uploaded.
- All 12 PR workflows for commit `3ef88522eac78d930a4249b40dbca12c0812e819` completed successfully.

CI validates the tested software paths and the declared synthetic campaigns. It is not independent reproduction, real-orchard validation, physical machine testing, a safety case or journal acceptance.

## 4. What is closed and what is not

**Closed by GPT for this evidence snapshot:** manuscript structure and bilingual working drafts; synchronization of current titles, numerical results and limitations; cross-links and document inventory; recorded benchmark/CI evidence; focused novelty positioning; six exploratory figures; and explicit submission gates. No current-evidence-only prose/status synchronization remains open.

**Not closable by document editing alone:**
1. Retained PSP-C03/Volume 3: non-oracle hazard perception/prediction, product-specific 3D robot geometry/dynamics, and continuous or conservatively bounded collision verification.
2. PSP-C01/Volume 1 and PSP-C02/Volume 2 remain engineering/research assets only; they are not journal manuscript targets.
4. Independent clean-checkout reproduction and complete data/dependency provenance, rights, licence and origin audit.
5. Systematic literature searches and screening, complete publisher/Crossref reference verification, and final journal-specific scope, ranking, fee, format and ethics checks.
6. Author-confirmed affiliations, contributions, funding, conflicts, ethics, AI-use and data/code declarations. These must not be invented by GPT.

## 5. Publication decision

**NO-GO for submission for retained PSP-C03/Volume 3 only.** The documents are prepared as international-journal working manuscripts, but they do not yet meet the scientific, independent-reproduction, literature, author-declaration or journal-compliance gates. No Q1/Q2/Q3 claim, zero-fee guarantee, acceptance prediction, field performance, physical safety, conformity or certification claim is made.

A new manuscript revision is warranted only when new verified evidence, an independently completed audit, or an actual target-journal requirement changes the content. Until then, the current documentation pass is closed.


## Reference audit update — 2026-12-29

A first-pass audit checked 26 unique DOI/title pairings against publisher/index search records. Bibliography numbering was corrected and Thai lists harmonized for the current draft set. See [REFERENCE_AUDIT_LOG.md](REFERENCE_AUDIT_LOG.md). Complete author lists, final issue/article metadata, in-text citation mapping, ISO edition checks, and reuse-rights review remain open; this does not constitute final bibliographic sign-off.


## GPT-side additions — 2026-12-29

- Reanalysed the retained raw CI artifact with 10,000 family-cluster bootstrap replicates and updated the six bilingual manuscripts that existed before PSP-C01/PSP-C02 were withdrawn from the publication plan.
- Corrected Volume 1 synthetic tomato-harvesting reference volume and Volume 3 in-press fault-recovery reference metadata.
- Added a structured systematic-review protocol/evidence map, journal target matrix and author-confirmation checklist.
- The post-hoc statistical analysis does not close new confirmatory experiments, independent reproduction, PRISMA screening or author declarations.


The reproducible post-hoc script is stored at [tools/posthoc_artifact_analysis.py](tools/posthoc_artifact_analysis.py) and was executed locally against the extracted retained CI artifact with 10,000 resamples. This analysis is post-hoc and not an independent reproduction.
