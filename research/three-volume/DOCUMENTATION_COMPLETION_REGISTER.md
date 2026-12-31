# Three-Volume Research — Documentation Completion Register

**Date:** 2026-12-31  
**Repository:** [Pui89/Coconut-Harvest-AI](https://github.com/Pui89/Coconut-Harvest-AI)  
**Working branch:** `research/three-volume-parallel-plan-20261228`  
**Current source/documentation baseline:** `cac943b6e199012009cb142f83e3099a35c2ece8`  
**Document state:** GPT documentation pass complete for the current evidence snapshot.  
**Submission state:** NO-GO — all three manuscripts remain working drafts.

## 1. The three papers

| Paper | Final working title | English manuscript | Thai manuscript | Evidence boundary / outstanding scientific gate |
|---|---|---|---|---|
| 1 | *Family-Disjoint Synthetic Benchmarking of Coconut Appearance-State Recognition with Open-Set Abstention* | [EN](manuscripts/VOLUME_1_MANUSCRIPT_EN.md) | [TH](manuscripts/VOLUME_1_MANUSCRIPT_TH.md) | Fresh seed-20261231 run: 300 families / 1,500 scenes; best RGB-moments macro-F1 0.575 (0.494–0.658), unknown false acceptance 0.372. Oracle ROI, simplified renderer and illumination sensitivity remain; no botanical maturity or field-performance claim. |
| 2 | *Family-Disjoint Stress Evaluation of Depth-Only Coconut-Bunch Localization and Pinhole Uncertainty in Synthetic Orchard Scenes* | [EN](manuscripts/VOLUME_2_MANUSCRIPT_EN.md) | [TH](manuscripts/VOLUME_2_MANUSCRIPT_TH.md) | Fresh seed-20261231 run: nominal F1 0.408 / precision 0.266; stress F1 0.259 / precision 0.152; false proposals 135/280. Raw depth-axis coverage 0.020/0.000; product reachability remains UNKNOWN. |
| 3 | *Scenario-Based Fail-Closed Dynamic-Hazard Verification and Recovery Planning for Robotic Coconut Harvesting in Synthetic Orchard Environments* | [EN](manuscripts/VOLUME_3_MANUSCRIPT_EN.md) | [TH](manuscripts/VOLUME_3_MANUSCRIPT_TH.md) | Fresh seed-20261231 run: static planner 74/200 collisions vs time-expanded 0/200 (oracle occupancy); retreat 252/500 verified; compound-fault STOP_HOLD 500/500. Generic geometry and sampled reference remain; no physical safety proof. |

The Thai manuscripts are harmonized working companions, not certified translations. All numerical results are synthetic and must be read with the limitations stated in each paper.

## 2. Documentation inventory — completed for current evidence snapshot

| Document family | Location | Status |
|---|---|---|
| Three English full-text manuscripts | `manuscripts/VOLUME_1..3_MANUSCRIPT_EN.md` | Complete working drafts; evidence-bounded; not submission-ready |
| Three Thai companion manuscripts | `manuscripts/VOLUME_1..3_MANUSCRIPT_TH.md` | Corrected and harmonized working drafts; not submission-ready |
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
1. V1 non-oracle fruit detection, stronger OOD rejection, robust illumination/material/occlusion experiments, and a higher-fidelity validated appearance model.
2. V2 improved candidate association and precision, credible sensor-noise/correlation calibration, and a frozen product-specific robot model including boom, tool, stabilizers, mass, centre of gravity and payload. Until then reachability remains UNKNOWN.
3. V3 non-oracle hazard perception/prediction, product-specific 3D robot geometry/dynamics, and continuous or conservatively bounded collision verification.
4. Independent clean-checkout reproduction and complete data/dependency provenance, rights, licence and origin audit.
5. Systematic literature searches and screening, complete publisher/Crossref reference verification, and final journal-specific scope, ranking, fee, format and ethics checks.
6. Author-confirmed affiliations, contributions, funding, conflicts, ethics, AI-use and data/code declarations. These must not be invented by GPT.

## 5. Publication decision

**NO-GO for submission for all three papers.** The documents are prepared as international-journal working manuscripts, but they do not yet meet the scientific, independent-reproduction, literature, author-declaration or journal-compliance gates. No Q1/Q2/Q3 claim, zero-fee guarantee, acceptance prediction, field performance, physical safety, conformity or certification claim is made.

A new manuscript revision is warranted only when new verified evidence, an independently completed audit, or an actual target-journal requirement changes the content. Until then, the current documentation pass is closed.


## Reference audit update — 2026-12-29

A first-pass audit checked 26 unique DOI/title pairings against publisher/index search records. Bibliography numbering was corrected and Thai lists harmonized for the current draft set. See [REFERENCE_AUDIT_LOG.md](REFERENCE_AUDIT_LOG.md). Complete author lists, final issue/article metadata, in-text citation mapping, ISO edition checks, and reuse-rights review remain open; this does not constitute final bibliographic sign-off.


## GPT-side additions — 2026-12-29

- Reanalysed the retained raw CI artifact with 10,000 family-cluster bootstrap replicates and updated all six bilingual manuscripts with supplementary results.
- Corrected Volume 1 synthetic tomato-harvesting reference volume and Volume 3 in-press fault-recovery reference metadata.
- Added a structured systematic-review protocol/evidence map, journal target matrix and author-confirmation checklist.
- The post-hoc statistical analysis does not close new confirmatory experiments, independent reproduction, PRISMA screening or author declarations.


The reproducible post-hoc script is stored at [tools/posthoc_artifact_analysis.py](tools/posthoc_artifact_analysis.py) and was executed locally against the extracted retained CI artifact with 10,000 resamples. This analysis is post-hoc and not an independent reproduction.


## Author-track separation update — 2027-01-01

- **International-journal English manuscripts:** provisional author line recorded as Nuanmanee Phromnil; Olarik Wichai Opanukul (Volumes 1–3).
- **Promotion-track Thai companion manuscripts:** remain separate; Olarik Wichai Opanukul is not added to this track under the user's current instruction.
- Affiliations, CRediT roles, author-order final approval, ORCIDs, funding, conflicts, ethics and AI-use declarations remain pending direct author confirmation. The provisional roster is not a substitute for authorship-criteria verification.
- This administrative update does not change the scientific evidence, readiness status or NO-GO submission decision.
