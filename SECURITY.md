# Coconut Harvest AI — Security Policy

**Status:** DOCUMENTED baseline; implementation and verification must be evidenced separately.  
**Applies to:** software, AI models, data, APIs, sensors, firmware, hardware interfaces, development tools and operational processes in this repository.

## Security objectives
- Confidentiality, integrity, availability, privacy and physical safety.
- Least privilege, authenticated identity, minimized attack surface and secure updates.
- Fail-safe behavior under uncertain, missing, stale, corrupted or unauthenticated inputs.
- Traceable security decisions and honest evidence status.

## Product/repository-specific requirements
Protect orchard imagery and dataset provenance; validate image/depth/geometry inputs and calibration; isolate perception, planning and machine control; authenticate service access and signed updates; independent emergency stop, operator-presence and motion/reach limits; AI outputs cannot bypass physical interlocks.

## Mandatory controls
1. Maintain an asset, interface, data-flow and trust-boundary inventory.
2. Threat-model remote/local access, credential compromise, malicious inputs, supply-chain compromise, denial of service, privacy leakage and physical consequences.
3. Require authentication for privileged and remote operations; use least privilege and remove default/shared credentials.
4. Verify integrity of code, firmware, model weights, configurations, calibration files and data manifests.
5. Use signed updates and secure recovery where supported; prevent unauthorized downgrade/replay.
6. Segment safety-critical control from user, guest, diagnostic and cloud-facing networks.
7. Keep secrets out of source, logs, public issues and build artifacts; define key rotation/revocation.
8. Maintain an SBOM and review dependency vulnerabilities, provenance and licenses.
9. Validate and bound all external inputs; test malformed, oversized, stale, replayed, spoofed and contradictory data.
10. Log security-relevant events without secrets or unnecessary personal data.
11. Define privacy purpose, minimization, retention, access and deletion.
12. Define incident response, patching, recovery and vulnerability disclosure.
13. AI outputs must not replace independent safety interlocks or authorize unsafe physical actions.
14. Loss of network, sensor trust, model integrity or authorization must lead to a defined safe/degraded state.

## Verification and release gate
Record the exact commit/build, component versions, procedure, environment, expected/actual results, logs and limitations. Use the evidence states DOCUMENTED → IMPLEMENTED → TESTED → VALIDATED. Missing evidence is NOT YET VERIFIED / UNKNOWN, never PASS. A release must not claim security readiness while critical findings remain unresolved.

## Cost and operational constraints
Prefer local/offline and zero-cost checks. Do not introduce paid cloud, paid scanners, GitHub Actions usage, deployment or external data transfer without explicit approval. Never commit credentials, private sensor media or personal data.

## Incident handling
Check the vendor's official advisory and exact affected-version matrix. Prioritize actively exploited exposed assets; isolate exposure where safe; preserve evidence; patch using supported guidance; rotate secrets if compromise is suspected; verify remediation. A patch does not prove that prior compromise did not occur.

## References
- NISTIR 8259A — IoT Device Cybersecurity Capability Core Baseline.
- NIST SP 800-193 — Platform Firmware Resiliency Guidelines.
- NIST SP 800-218 — Secure Software Development Framework.
- CISA Secure by Design guidance.
- OWASP ASVS / IoT Security Guidance, as applicable.

This policy is a requirements document, not evidence of implementation, testing, certification or production deployment.
