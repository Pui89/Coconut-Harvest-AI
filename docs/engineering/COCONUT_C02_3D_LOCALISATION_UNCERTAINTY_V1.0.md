# C02 calibrated 3D localisation and uncertainty v1.0

Status: source implementation added; unit tests not yet executed; no physical camera calibration or orchard measurement is available.

The implementation `tools/coconut_c02_localisation.py` converts a pixel/depth observation to camera XYZ using pinhole intrinsics, then to world XYZ using a 4x4 world-from-camera transform. It propagates pixel and depth standard deviations through a first-order Jacobian, then adds configurable translation and small-angle rotation uncertainty. The report includes world covariance, principal standard deviations and a conservative 3-sigma maximum-axis radius.

Unknown is returned for missing/invalid depth, invalid calibration, degenerate matrices, stale timestamps, excessive occlusion or pixels outside the image. The output is a position estimate with uncertainty, not a reachability determination, safe approach corridor, collision-free path, or actuator command.

## Run
```powershell
python tools/coconut_c02_localisation.py --u 640 --v 360 --depth 5 --intrinsics camera_K.json --extrinsics world_from_camera.json
```
Both JSON files must contain measured calibration values. Never use example/simulator intrinsics as if they were calibrated hardware values.

## Known limitations
First-order Gaussian propagation only; no full calibration covariance, depth bias model, rolling shutter, target extent/pose estimation, correlated errors, multi-view fusion, motion compensation or independent validation. Next validation must use a calibrated target at measured distances and orientations, repeated captures, environmental/lighting conditions and an independent surveyed reference.
