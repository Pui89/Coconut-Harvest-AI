# Illustrative Reference-Robot Reachability Benchmark — 2 January 2027

**Status:** Completed synthetic kinematic benchmark; not a product design or physical validation.  
**Model ID:** `PUI89-REF-ARM-3DOF-001`  
**Purpose:** Provide a transparent reference model for the Work 02 methodology while the actual harvesting robot geometry is unavailable.

## 1. Model assumptions

| Component | Assumption |
|---|---|
| Architecture | Fixed-base 3-DOF arm: base yaw + shoulder pitch + elbow pitch; fixed tool extension |
| Coordinate system | Right-handed ENU, metres; base at world origin |
| Base yaw-axis height | 1.20 m |
| Link lengths | 1.40 m shoulder-to-elbow; 1.00 m elbow-to-wrist; 0.25 m fixed tool |
| Joint limits | Yaw ±90°; shoulder −20° to 110°; elbow 5° to 145° |
| Link collision radii | 0.08 / 0.06 / 0.04 m |
| Base | Stationary pedestal, footprint radius 0.45 m, assumed mass 90 kg, assumed CoG [0,0,0.55] m |
| Stabilizers | Four locked outriggers, assumed support-polygon radius 0.65 m |
| Tool and payload | Assumed tool mass 3 kg and payload 2 kg |
| Environment | Level rigid plane; zero slope; soil, friction, wind, overturning and load-transfer models omitted |
| Obstacles | Three declared spherical proxies for trunk and canopy/branches |
| IK | Analytic planar 2R solution plus base yaw |
| Collision check | Links approximated as capsules; obstacles as spheres; 0.02 m margin |
| Path check | 21 joint-space interpolants; sampled, not continuous |

All dimensions, masses, joint limits, obstacle proxies, and load assumptions are illustrative benchmark inputs, not measurements or specifications of a PUI89 product or any commercial robot. Mass, payload, CoG, and stabilizer assumptions are documented but are not included in a torque, tipping, or soil-bearing calculation.

## 2. Experiment

A deterministic target grid contained 100 points across five radial distances (0.8–2.4 m), five azimuths (−60° to +60°), and four heights (2.0–3.8 m). The workspace sampler evaluated 392 joint configurations and voxelized collision-free end-effector positions at 0.1 m resolution.

A target is labelled **reachable** only if the analytic IK solution satisfies joint limits, the target configuration is collision-free, and all 21 sampled path configurations pass the declared capsule/sphere collision check. If IK fails or a collision is detected, the outcome is **UNKNOWN**, not UNREACHABLE; the search does not prove global infeasibility.

## 3. Results

| Measure | Result |
|---|---:|
| Workspace joint configurations sampled | 392 |
| Collision-free configurations | 390 (0.9949) |
| Occupied collision-free workspace voxels | 367 |
| Synthetic target points | 100 |
| Reachable within reference model | 59 |
| Unreachable proven | 0 |
| Unknown | 41 |
| Unknown due to IK/joint-limit solver envelope | 40 |
| Unknown due to sampled path collision | 1 |

## 4. Interpretation

The benchmark demonstrates that the repository can express a robot geometry, joint limits, inverse kinematics, sampled workspace, collision proxies, and an explicit unknown state. It is a method-development fixture only. The 59/100 reachable result means “feasible within this assumed model and obstacle set”; it does not mean 59% of coconut bunches are reachable by a real product. The 41 unknown targets are not labelled unreachable because no exhaustive proof was attempted.

## 5. Limitations and required product-specific inputs

This model does not include actuator torque, joint dynamics, braking, compliance, payload-induced deflection, base overturning, stabilizer load distribution, soil bearing, slope, friction, wind, or continuous swept-volume collision. It has no measured robot geometry, no real tool, no payload test, and no physical validation. The model must not be substituted for a production robot design.

Before product reachability can be asserted, obtain and validate actual link dimensions, joint axes/limits, tool geometry, payload, link/base masses, CoG, stabilizer contact geometry and load limits, soil/terrain assumptions, actuator torque/speed, braking, and collision meshes. Then rerun IK, workspace, robust collision and swept-volume checks with measurement uncertainty.

**Conclusion:** a fully declared illustrative reference model and synthetic benchmark are now available. Product-specific reachability remains **UNKNOWN**.
