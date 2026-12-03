# PUI89 AI Factory Integration — Coconut Harvest AI

**Integration state:** Proposed integration contract; no dataset/model is approved by this file.

## Product workcell
Crane/arm-based coconut harvesting. No tree climbing. The four maturity classes are **Young Green, Mature Green, Yellow, Brown**; colour alone is not ground truth.

## Required data contract
- Views: whole tree, crown, bunch and individual fruit.
- Record measured camera-to-crown distance in metres; keep tree height, camera altitude and GSD as separate fields.
- Target distance bins: 0–5, 5–10, 10–20 and 20–30m. Do not claim coverage until measured.
- Capture orchard spacing (target context 5–7m), natural grass/weed, lighting, view angle, camera/lens, date and site.
- Every maturity label records expert/label source, confidence and adjudication status.

## AI Factory intake
Use the central PUI89 resource manifest contract in PUI89-MOS: factory/schemas/resource_manifest.schema.json. The authoritative register is PUI89-MOS: research/resource-acquisition/pui89-huggingface-resource-acquisition-register-2026-12-03.md.

Pipeline: rights/origin gate → pinned local acquisition → SHA-256 manifest → image integrity/duplicate audit → expert label QA → tree/site/session grouped split → baseline → distance-stratified evaluation.

## Candidate model roles
Detection/grounding and segmentation candidates may assist annotation. A dedicated four-class maturity model must be trained/evaluated only on approved expert-labelled data. Candidate model names do not imply licence approval or performance.

## Acceptance evidence
Per-class precision/recall/F1; AP/IoU as applicable; confusion matrix; calibration; maturity accuracy by distance bin, lighting and cultivar/site; abstention on uncertain fruit; inference latency and memory on named hardware.

## PUI89 gates
Non-Chinese origin/control; commercial ML and derivative rights; free local acquisition; immutable revision; actual file sizes and SHA-256; no source-group leakage. HOLD/REJECT resources cannot enter training. No paid services, Actions, deployment or unsupported product claims.
