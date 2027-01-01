# PUI89-PSP-C02 — Supplementary Materials (working specification)

**Status:** PARTIAL.

## S1. Virtual camera and coordinate contract
- Image size: 96×72 pixels.
- Intrinsics: fx=fy=85 px; cx=47.5 px; cy=35.5 px.
- Camera frame: x-right, y-down, z-forward.
- Pinhole back-projection and first-order covariance propagation are implemented in repository source.
- These values define a virtual camera, not calibrated physical sensor characteristics.

## S2. Scene and split design
- 180 synthetic scene families.
- One to three synthetic fruit ellipsoids per scene, plus trunk/frond proxies.
- Family split reported 70/15/15 using SHA-256 family identity; 29 held-out families per condition.
- Sensor perturbations include Gaussian depth noise and invalid-depth dropout; exact nominal/stress configurations and seed derivation must be copied from retained run configuration into the final supplement.

## S3. Localization and uncertainty
- Depth-only connected components generate proposals; inference does not consume simulator instance IDs.
- Simulator truth is used after inference for scoring.
- One-to-one matching rules and all thresholds must be explicitly tabulated from the run config.
- First-order covariance assumes independent input errors and local linearity; it ignores correlated calibration error, distortion, occlusion, segmentation error and non-Gaussian tails.
- Validation-only correction is marginal per axis; it does not establish joint 3D coverage.

## S4. Required visual plates (not yet delivered)
1. RGB / depth / instance-ID / object GT coordinate panel.
2. Depth-only connected-component proposals, including false positives.
3. Ground-truth versus estimated 3D coordinates and residual vectors.
4. Nominal versus stress localization error distributions.
5. Raw and corrected marginal uncertainty intervals by axis.
6. Explicit examples of ambiguous/abstained proposals.

All figures must be rendered from repository code and saved raw output, with deterministic seed and source commit recorded.

## S5. Negative results and limitations
- Precision 0.266 nominal and 0.152 stress.
- False proposals 135 nominal and 280 stress.
- Raw marginal depth-axis coverage 0.020 nominal and 0.000 stress.
- Corrected marginal coverage is not joint calibration.
- Product-specific reachability is UNKNOWN; no complete robot, tool, payload, stabilizer, mass/COG or soil-bearing model is frozen.

## S6. Data/code
Raw scene records, proposal output, match tables, calibration records and configuration hashes remain to be assembled into the submission supplement. Do not state they are publicly archived until immutable release is verified.
