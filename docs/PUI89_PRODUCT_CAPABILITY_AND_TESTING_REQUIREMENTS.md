# PUI89 Product Capability & Verification Requirements

**Control ID:** PUI89-CAP-TEST-6  
**State:** Engineering control baseline — implementation and verification NOT VERIFIED  
**Applies to:** This product only; cross-referenced to portfolio master register.

## 1. Purpose and non-negotiable rules

This product must expose and verify every applicable capability from PUI89 Shared AI Core as a product-level capability. Shared Core tests are infrastructure tests only and MUST NOT be counted as this product's test results. Applicable capabilities need product-owned requirements, software modules/interfaces, hardware/signal dependencies, acceptance criteria and product-level evidence.

- 360-degree perception and detection is mandatory as a requirement; actual coverage must be measured on the assembled product. Do not claim 360° PASS from sensor count or simulation alone.
- Do not force irrelevant radios, sensors or protocols into the product. Every NOT APPLICABLE requires written engineering rationale and reviewer approval.
- Zero-China-Origin & Zero-China-Control applies to hardware, materials, software, models, firmware, SDKs, dependencies, manufacturing inputs and critical services. Unknown origin/control = HOLD.
- Never weaken thresholds after a failure to obtain PASS. Changes require approved change control and regression.
- No autonomous safety-critical action may be enabled without an approved hazard analysis, safety architecture and validation evidence.

## 2. Product mission and boundary
Orchard coconut harvesting system. Prioritize people exclusion, boom/workspace safety, fruit localization, machine stability and controlled recovery.

## 3. Product-level capability domains

| Domain ID | Required product capability / verification |
|---|---|
| CAP | AI Core capability extraction |
| PER | Perception, detection, classification, segmentation and tracking |
| 360 | 360-degree coverage, overlap, blind-spot and occlusion |
| FUS | Sensor fusion, calibration, timestamp and disagreement handling |
| SPA | Spatial intelligence, depth, mapping and localization |
| TMP | Temporal and motion intelligence |
| HAZ | Hazard prediction and risk escalation |
| ROB | Robustness, domain shift and out-of-distribution behavior |
| UNC | Uncertainty calibration, abstention and escalation |
| SAF | Product safety, safe states, interlocks and emergency override |
| DIA | Sensor, actuator, network health and diagnostics |
| REC | Watchdog, crash, brownout and communication-loss recovery |
| CYB | Threat model, secure boot, signed updates, access control and security testing |
| PRI | Privacy, data minimization, retention and deletion |
| UPD | Install, update, rollback and configuration integrity |
| INT | Interoperability and malformed/duplicate/out-of-order message handling |
| PWR | Power budget, inrush, brownout, battery/BMS and power-loss behavior |
| THM | Thermal management, drift, derating and shutdown |
| ENV | Dust, water, humidity, condensation, temperature, corrosion and UV |
| MEC | Mechanical impact, vibration, fatigue, pinch, tipping and cable strain |
| REL | Endurance, repeated cycles, degradation and reliability |
| HMI | Human factors, warning comprehension, misuse and manual override |
| MFG | Manufacturing quality, assembly error-proofing, calibration and as-built traceability |
| MNT | Maintenance, serviceability, calibration and post-repair verification |
| TRN | Packaging, transport and storage damage |
| EOL | End-of-life, data sanitization, battery and hazardous material handling |
| REG | Applicable regulatory and market-access requirements |
| ZCO | Zero-China origin/control verification for parts, software, models and dependencies |
| EVD | Evidence, reproducible builds, hashes, revision and approval traceability |
| CON | Concurrency, worst-case resource load and sustained operation |
| BND | Boundary, negative, malformed-input and overload testing |
| REGT | Regression, determinism and reproducibility |

For every applicable domain specify product module, API/message schema, input/output, timing, error behavior, configuration, hardware dependencies, safety constraints and evidence location. If not implemented, status is NOT IMPLEMENTED. If implemented but not tested, NOT VERIFIED.

## 4. Signal, RF and communications verification

| Test family | Minimum scope |
|---|---|
| SIG-RF | RF/antenna pattern, installed detuning, link budget and shadowing |
| SIG-WIFI | Wi-Fi association, throughput, latency, congestion, reconnect and offline mode |
| SIG-BLE | BLE pairing, authentication, coexistence, range, interference and reconnect |
| SIG-UWB | UWB ranging, NLOS, multipath and calibration |
| SIG-GNSS | GNSS fix, accuracy, multipath, obstruction and spoof/jam resilience |
| SIG-CELL | LTE/4G/5G coverage, handover, latency, packet loss and reconnect |
| SIG-ETH | Ethernet/Automotive Ethernet integrity, bandwidth, latency and segmentation |
| SIG-CAN | CAN/CAN-FD/LIN load, errors, bus-off, malformed frames and timeout |
| SIG-IND | RS-485/Modbus termination, addressing, CRC, timeout and contention |
| SIG-EMB | UART/SPI/I2C/USB electrical levels, timing, framing and disconnect recovery |
| SIG-AUD | Audio/acoustic noise floor, range, reverberation, false triggers and privacy |
| SIG-EMC | EMC/EMI/ESD emissions, immunity, EFT/surge and ground loops |
| SIG-SYNC | Clock drift, timestamp jitter and sensor resynchronization |
| SIG-NET | Packet loss/corruption/duplication/reordering, congestion, jitter and link loss |
| SIG-SEC | Link authentication, encryption, replay, spoofing and unauthorized pairing |

Each family must be REQUIRED, CONDITIONAL or NOT APPLICABLE for the exact configuration, with rationale. Test only protocols present in the approved architecture. Include installed antenna measurement, link budget, coexistence, packet loss/corruption/reordering, latency/jitter, reconnect, power transients, EMC/EMI/ESD, security and safe link-loss behavior. RF/EMC claims require calibrated equipment and physical testing.

## 5. Product-specific acceptance scenarios

1. Fruit/bunch detection and 3D localization under occlusion, maturity/class confusion and ground-truth error
2. Boom deflection, buckling, fatigue, load envelope, stability and emergency lowering
3. Power lines, branches, falling fruit, people and exclusion-zone enforcement
4. Slope, soil bearing, wind, rain, traction and machine stability
5. Hydraulic/mechanical failures: hose burst, pressure loss, uncontrolled motion, drift and safe depressurization

## 6. Mandatory test layers

1. Static analysis, lint, dependency/license/provenance review and reproducible build.
2. Unit tests for every product-owned module, schema, state machine and interface.
3. Integration tests across perception, fusion, planning/advisory, diagnostics, communications and safety supervisor.
4. Deterministic synthetic tests with independent ground truth; no circular label generation for claimed real-world accuracy.
5. Boundary, negative, malformed, stale, duplicate, out-of-order and overload tests.
6. Fault injection: sensor dropout/disagreement, network loss, clock drift, power brownout, process crash, actuator fault and corrupted update.
7. Concurrency and worst-case resource tests: all applicable sensors, AI, logging, comms and control active simultaneously.
8. Regression and repeatability after every change.
9. Physical bench, environmental, RF/EMC, structural, road/orchard/field and safety validation where applicable, using approved hardware and calibrated equipment.

## 7. Acceptance and evidence rules

Acceptance thresholds must be derived from approved product requirements and hazard analysis BEFORE execution. Record metric definition, threshold, dataset/scenario, sample count, confidence interval where relevant, hardware/software revision, configuration, calibration, tester, date, raw logs, plots, deviations and SHA-256. PASS only when all pre-approved criteria are met. Failures remain open until corrected and retested.

## 8. Required status vocabulary

- PASS — evidence-backed pass for this exact product configuration.
- FAIL — executed and failed; corrective action and retest required.
- NOT IMPLEMENTED — no product-level implementation.
- NOT VERIFIED — implementation or claim lacks sufficient test evidence.
- BLOCKED — dependency, hardware, equipment, approval or input unavailable.
- NOT APPLICABLE — documented rationale and reviewer approval.

## 9. Release blockers

No product verification gate may close while any applicable critical capability, signal interface, safety requirement, provenance item or test remains FAIL, BLOCKED, NOT IMPLEMENTED or NOT VERIFIED. Physical tests cannot be replaced by simulation. A complete software test suite does not establish physical product safety or regulatory conformity.

## 10. Master traceability

Use IDs P02-<DOMAIN>-001 for each domain in PUI89_MASTER_SIX_PRODUCT_CAPABILITY_TEST_REGISTER_DRAFT_0_1.xlsx. Link each row to requirement ID, design element, source/module path, hardware/part number, test case, acceptance threshold, evidence path, revision and approver.

## Product signal architecture notes

Evaluate RF/antenna and remote operator link for orchard range, canopy/foliage shadowing and NLOS. GNSS/RTK, UWB or cellular conditional on approved localization/teleoperation design. Test interference, link-loss safe state, emergency stop, remote disable, sensor synchronization and EMI from motors/pumps.
