# Coconut Harvest AI — Multi-Model Perception & Real-Media Integration (Wave 35)

## P01 — Four-stage bunch maturity perception
Candidate stack: DINOv2 / MobileNetV3 / ConvNeXt-T feature encoders; RT-DETR / Grounding DINO / D-FINE bunch detection; SAM 2.1 / SegFormer segmentation; uncertainty and expert-adjudication layer.

## P02 — Bunch localization and ground-position 3D reach
Candidate stack: RT-DETR / Grounding DINO / D-FINE detection; SAM 2.1 masks; Depth Anything V2 Small as relative-depth cue only; stereo candidates FoundationStereo / RAFT-Stereo; Open3D calibrated geometry; CoTracker / LightGlue for temporal correspondence.

## Real media required
Capture real orchard stills and continuous videos from ground positions, multiple distances/viewpoints and lighting conditions. Record tree/orchard/visit IDs, camera intrinsics/extrinsics, measured bunch range/height, boom/base pose, expert-adjudicated biological maturity, and occlusion/lighting metadata. Include Young Green, Mature Green, Yellow and Brown; colour alone is never biological ground truth. Group splits by orchard/tree/visit.

## Use boundary
Ground-based boom/arm harvesting only; no tree climbing. No 0–30m performance claim until measured; 0–20m is the practical target envelope for evaluation. All named models remain HOLD pending code/weights/data/origin/SBOM review. No images/videos acquired or trained on in this wave.

## Intake
Use the shared asset manifest and SHA-256 evidence fields; link each asset to P01/P02 separately without duplicating raw binaries.