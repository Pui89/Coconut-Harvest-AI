# Post-Patch Compromise Assessment & Persistence Recovery

**Status:** DOCUMENTED — proposed control baseline; implementation and operational verification are NOT YET VERIFIED.  
**Applies:** This repository/product and its development, deployment, maintenance, and connected service environments.  
**Incident reference:** Fortinet FortiWeb CVE-2026-142383 (reported December 2026).  
**Policy principle:** Patching is not recovery. A security update closes a vulnerability; it does not prove that an attacker, persistence mechanism, stolen secret, or unauthorized configuration change has been removed.

## 1. Why this control exists

CVE-2026-142383 is a critical FortiWeb management-GUI path-traversal/authentication-bypass vulnerability (CVSS 3.1: 9.8). Public reporting describes exploitation to create unauthorized administrator accounts. A planted account may remain after the vulnerable software is upgraded. Reports also describe configuration-backup exposure and subsequent credential/key risk in a controlled honeypot. These reports are an external incident reference, **not evidence that this project uses FortiWeb or has been compromised**.

Affected FortiWeb releases reported in the CVE record:
- 8.0.2–8.0.5 → fixed in 8.0.6 or later in that branch
- 7.6.5–7.6.9 → fixed in 7.6.10 or later in that branch
- 7.4.10–7.4.13 → fixed in 7.4.14 or later in that branch
- 7.2.12 → fixed in 7.2.13 or later in that branch

Always verify the current Fortinet PSIRT advisory FG-IR-26-280 and vendor release notes before making a production change. Do not infer applicability from the CVE alone.

## 2. Mandatory response sequence

1. **Scope and preserve:** identify affected assets, versions, owners, trust boundaries, management exposure, and time window. Preserve relevant logs, snapshots, configurations, and evidence before destructive cleanup where feasible.
2. **Contain:** restrict management interfaces to approved management networks/hosts; disable unnecessary remote administration; isolate a suspected compromised asset without disrupting safety-critical functions.
3. **Patch:** upgrade to a vendor-fixed release using the vendor's supported procedure. Record asset, prior/final version, change approval, timestamp, operator, and verification.
4. **Hunt for persistence:** enumerate all privileged users, local and federated identities, API/service accounts, SSH keys, tokens, certificates, scheduled jobs, startup services, remote access rules, firewall/WAF rules, routing/proxy changes, integrations, and newly trusted devices. Compare with an independently maintained approved baseline and change records.
5. **Review activity:** inspect authentication, privilege changes, configuration writes, backup/export/download events, API calls, remote sessions, network flows, update events, and administrative actions from the earliest plausible exposure date through recovery.
6. **Assess secret exposure:** assume secrets stored on a confirmed compromised appliance or accessible configuration may have been exposed. Identify affected credentials, tokens, signing keys, TLS private keys, backup credentials, service identities, and downstream application secrets.
7. **Rotate and revoke:** rotate affected secrets from a clean administrative environment; revoke old tokens/certificates/keys; reissue certificates where private-key exposure is plausible; invalidate sessions and recovery codes; update dependent services safely.
8. **Validate downstream scope:** inspect connected systems for use of exposed credentials, unexpected logins, new identities, modified access policies, data exports, or persistence. Expand the incident boundary until evidence supports closure.
9. **Restore and verify:** restore known-good configuration/software from trusted sources; verify integrity, access policy, logging, time synchronization, network segmentation, and safe operating state before reconnecting.
10. **Close with evidence:** record findings, unresolved uncertainty, approvals, hashes, log references, recovery tests, and residual risks. A patch alone is never a closure criterion.

## 3. Detection and review checklist

- [ ] Inventory every physical, virtual, hosted, cloud-managed, developer, test, and supplier-operated instance in scope.
- [ ] Confirm exact product, version/build, exposure, management-plane reachability, and patch state.
- [ ] Reconcile privileged identities against an approved owner-and-purpose register.
- [ ] Identify unknown, recently created, renamed, dormant, duplicated, or unexpectedly re-enabled accounts.
- [ ] Review MFA, recovery methods, SSH authorized keys, API tokens, service principals, OAuth grants, and trust relationships.
- [ ] Review configuration diffs and audit trails for unexplained changes.
- [ ] Review backup/export events and access to secrets or key material.
- [ ] Review logins and privilege changes from trusted and untrusted networks.
- [ ] Check downstream services for authentication using potentially exposed credentials.
- [ ] Verify log completeness, retention, integrity, timestamps, and access controls.
- [ ] Document negative findings as evidence-based, time-bounded results—not as proof that compromise was impossible.

Do not rely solely on public IOC lists, account-name examples, one scanner, or a clean post-patch version check. Indicators can change and absence of a match is not proof of absence.

## 4. Product / repository-specific security boundary

Apply the controls below to the actual components present in this project. If a component is not present, record it as NOT APPLICABLE with the reason; do not silently omit it.

**Scope:** Coconut Harvest AI

- Protect perception computers, cameras, depth/LiDAR sensors, calibration, robot identity, operator accounts, maintenance interfaces, and machine-control gateways.
- Keep AI perception and network services isolated from boom, cutter, lift, and motion control; no unauthenticated network-to-actuator path.
- Require local safety interlocks, emergency stop, guarded maintenance mode, authenticated commands, freshness checks, and safe stop on loss of trusted control.
- Review unauthorized calibration/model/configuration changes and ensure recovery cannot unexpectedly move or energize machinery.

## 5. Minimum preventive controls

- Unique identities; least privilege; MFA for privileged access where supported; no shared administrator accounts.
- Management-plane isolation; deny-by-default network policy; no direct public management access unless explicitly approved and protected.
- Separate development, test, production, safety-control, user-data, and telemetry trust zones.
- Signed and verified software/model/configuration updates; protected build provenance; dependency/SBOM review.
- Secrets stored outside source code and logs; rotation and revocation procedures tested.
- Immutable or access-controlled audit logs with reliable time synchronization and retention.
- Secure boot/device identity where supported; anti-rollback and firmware integrity controls where supported.
- Rate limits, session expiry, replay protection, input validation, and explicit authorization on privileged operations.
- Backup encryption, least-privilege backup access, integrity verification, and clean restore procedures.
- Documented vulnerability intake, incident escalation, recovery owner, and user notification criteria.

## 6. Safe recovery and operational constraints

- Do not delete evidence before preserving it when incident investigation is required.
- Do not rotate secrets from a potentially compromised host or workstation.
- Do not reconnect a device merely because the software is patched.
- Do not perform destructive testing or production penetration tests without explicit authorization and a safety plan.
- For robotics, vehicles, home systems, and machinery, maintain a safe degraded/manual state; security containment must not create an unsafe physical condition.
- Require human approval for recovery actions that affect physical movement, propulsion, braking, cutting, lifting, access to a residence, or other safety-critical functions.

## 7. Evidence and acceptance criteria

Track each asset/control with: asset ID; owner; product/version; exposure; patch reference; approved identity baseline; audit-log period; findings; secret rotation/revocation record; downstream review; restoration source/hash; test result; approver; timestamp; residual risk.

**PASS** only when patch status, identity/configuration integrity, secret exposure assessment, downstream review, logging, and safe recovery are evidenced.  
**CONDITIONAL / HOLD** when logs are incomplete, ownership is unclear, secrets may be exposed, or downstream review is pending.  
**REJECT** when unauthorized privileged access remains, integrity cannot be established, or safe operation cannot be assured.

No claim of IMPLEMENTED, TESTED, or VALIDATED is made by adding this document. Operational evidence is required.

## 8. References

- Fortinet PSIRT advisory FG-IR-26-280: https://fortiguard.fortinet.com/psirt/#7607
- CVE record: https://www.cve.org/CVERecord?id=CVE-2026-142383
- CISA Known Exploited Vulnerabilities catalog: https://www.cisa.gov/known-exploited-vulnerabilities-catalog
- Lava Security technical observation: https://lava.security/blog/fortiweb-cve-2026-142383-exploited-in-the-wild
- BleepingComputer incident reporting (16 December 2026): https://www.bleepingcomputer.com/news/security/hackers-exploit-critical-fortiweb-flaw-to-create-rogue-admin-accounts/

**Review rule:** re-check the vendor advisory, affected versions, and threat intelligence at the time of response. This document is a defensive control baseline, not a Fortinet product advisory.
