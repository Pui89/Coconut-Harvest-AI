# Shared Synthetic Data and Automated Label Contract

**Status:** executable data contract; no rendered dataset or scientific result is implied.

## Scope and truth hierarchy
1. Simulator scene graph and versioned procedural parameters are authoritative for synthetic geometry.
2. Renderer outputs (RGB, depth, masks) are derived observations; renderer metadata must retain the source scene/object IDs.
3. Automated labels are generated only from simulator-native parameters and versioned deterministic rules.
4. Model predictions and pseudo-labels are never ground truth.
5. Synthetic labels describe the synthetic scene only. Appearance classes are operational visual categories, not botanical maturity, internal quality, or harvest readiness.

## Shared record requirements
Every scene/object record must include schema version, simulator/generator version, global seed, scene ID, scene-family ID, object ID, split, source type, label-rule version, asset/provenance references, coordinate frame and units where spatial fields exist, and a canonical SHA-256 digest. Unknown values remain null/UNKNOWN/NOT_EVALUABLE; never encode unknown as zero.

## Split policy
Split by scene family, not by image or object. All variants, camera views, frames, and derived assets from one family must remain in one split. Freeze manifests before model selection. Any family crossing splits is a release blocker.

## Automated label policy
- The appearance label is derived from an explicit simulator appearance/material code, not from a classifier prediction.
- Label rules and thresholds are versioned and stored per record.
- Out-of-domain, contradictory, or incomplete states abstain as UNKNOWN.
- Do not manually annotate or correct images; do not use expert labels or pseudo-labels as synthetic truth.
- Geometry labels (3D coordinates, masks, boxes) must be derived from the same versioned scene graph and renderer calibration.

## Provenance and supply-chain gate
For every code package, asset, texture, font, model, weight, sensor model, and external dataset, record origin, maintainer/owner, licence, commercial/derivative permissions, source URL, version and SHA-256. Reject unclear rights. Apply PUI89 ZCOR-6: exclude China-origin or China-controlled dependencies and inputs; unresolved origin/control is a rejection, not an assumption of compliance.

## Required release evidence
- Versioned schema and generator source
- Fixed seeds and deterministic rerun log
- Raw scene records and derived asset manifest
- Frozen family-level split manifest
- Duplicate/leakage report
- Label-rule tests and invalid/UNKNOWN tests
- Per-asset provenance/licence/origin register
- Dataset statistics and SHA-256 manifest
- Independent clean-checkout reproduction

## Important limitation
The initial metadata generator creates deterministic scene records only. It does not render RGB/depth images, create masks, model a real cultivar distribution, or establish field validity. Those require separate renderer implementation and evidence.
