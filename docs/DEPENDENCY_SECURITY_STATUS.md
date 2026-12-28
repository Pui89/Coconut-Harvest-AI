# Dependency Security Status

**Review date:** 2026-12-28  
**Scope:** Python dependency declarations used by this repository. This is not a complete SBOM or proof that every runtime environment is vulnerability-free.

## Findings from CI

The repository security workflow ran `pip-audit -r requirements.txt` and reported:

| Package | Declared/scanned version | Advisory | Finding | Action |
|---|---:|---|---|---|
| Pillow | 13.0.0 | CVE-2026-137940 | ImageMath integer divide/modulo can trigger a hardware exception on a crafted mode-I image; advisory reports no fixed upstream version available | Removed from core `requirements.txt`; documented as blocked optional dependency until patched release and clean audit |
| transformers | 5.24.1 | CVE-2026-145808 | Versions before 5.25.0 contain a model-pin bypass in serving handlers | Raised minimum declared version to 5.25.0 |

## Current dependency policy

- `requirements.txt` contains the core project dependencies and requires `transformers>=5.25.0,<6.0.0` and `huggingface-hub>=2.4.0,<3.0` to satisfy the Transformers v5 dependency contract.
- Pillow is intentionally not installable through core or optional requirements until an upstream fix is available and verified by `pip-audit`.
- Some legacy image preview/inspection utilities import Pillow and therefore remain unavailable from the core-only install until that dependency can be safely restored.
- The current synthetic research pipeline uses standard-library PPM/PGM parsing and does not require Pillow.
- This change does not claim that all third-party model weights, remote repositories, or runtime downloads have been audited. Model/weight origin and licence checks remain separate release gates.

## Required follow-up

1. Re-run `pip-audit -r requirements.txt` after this change and archive the result.
2. Recheck Pillow advisories before restoring Pillow to any installable requirements file.
3. Keep the Transformers lower bound at or above the patched version unless a later advisory requires a higher minimum.
4. Complete an SBOM and per-dependency licence/origin audit before journal or product release.

## Remediation verification

On 2026-12-28, CI run [52334458036](https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52334458036) completed:
- `pip-audit -r requirements.txt`: **No known vulnerabilities found**.
- Bandit static security analysis: **No issues identified**.
- Secret-pattern scan: **passed**.
- CodeQL analysis for Python and GitHub Actions: **passed**.

This result applies to the declared core requirements at that commit. It does not make the blocked optional Pillow-dependent legacy tools safe, and it does not replace a full SBOM, model-weight provenance, or origin/licence audit.
