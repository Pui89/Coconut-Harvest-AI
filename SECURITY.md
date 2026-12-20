# Coconut Harvest AI — Security Policy

**Status:** DOCUMENTED baseline; implementation and verification must be evidenced separately.

## Specific security focus
Protect orchard imagery and provenance; validate image/depth/geometry and calibration; isolate perception from machine control; authenticate service access and signed updates; independent emergency stop and motion limits.

## Mandatory controls
1. Inventory assets, interfaces, data flows and trust boundaries; maintain a threat model.
2. Require authenticated privileged access, least privilege and unique credentials.
3. Verify integrity of code, firmware, model weights, configurations, calibration and data manifests.
4. Use signed updates and secure recovery where supported; prevent unauthorized downgrade/replay.
5. Segment safety-critical control from user, guest, diagnostic and cloud-facing networks.
6. Keep secrets out of source, logs and build artifacts; define rotation/revocation.
7. Maintain an SBOM and review dependency vulnerabilities, provenance and licenses.
8. Validate and bound untrusted inputs; test malformed, oversized, stale, replayed, spoofed and contradictory data.
9. Log security events without secrets or unnecessary personal data; define privacy retention/deletion.
10. Define incident response, patching, recovery and vulnerability disclosure.
11. AI outputs do not replace independent safety interlocks or authorize unsafe physical actions.
12. Loss of network, sensor trust, model integrity or authorization must lead to a defined safe/degraded state.

## Evidence and release gate
Record commit/build, versions, test procedure, environment, expected/actual results, logs and limitations. Use DOCUMENTED → IMPLEMENTED → TESTED → VALIDATED. Missing evidence is NOT YET VERIFIED / UNKNOWN, never PASS.

## Zero-cost constraint
Prefer local/offline checks. Do not introduce paid services, GitHub Actions usage, deployment or external data transfer without explicit approval. Never commit credentials, private media or personal data.

## References
NISTIR 8259A; NIST SP 800-193; NIST SP 800-218; CISA Secure by Design; OWASP ASVS/IoT Security Guidance. This policy is not evidence of implementation, testing, certification or production deployment.

## Post-Patch Compromise Assessment

[Post-Patch Compromise Assessment & Persistence Recovery](POST_PATCH_COMPROMISE_ASSESSMENT.md) is the required recovery companion: patching must be followed by privileged-identity review, persistence hunting, secret exposure assessment, downstream review, integrity restoration and evidence-based closure. A patch alone is not proof of recovery.
