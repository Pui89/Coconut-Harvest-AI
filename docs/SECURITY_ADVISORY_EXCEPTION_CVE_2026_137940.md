# Dependency Security Exception — CVE-2026-137940

**Date reviewed:** 2026-12-29  
**Status:** Accepted residual risk with a narrow compensating control; not remediated upstream.

## Findings

The 2026-12-28 `pip-audit` run reported:

- `transformers 5.24.1` — CVE-2026-145808. Upstream fix is `transformers 5.25.0`; project requirements now require `>=5.25.0,<6.0.0`.
- `Pillow 13.0.0` — CVE-2026-137940. The advisory describes a crash when ImageMath integer division/modulo processes the INT32_MIN / -1 case. Public advisory sources reviewed on 2026-12-29 report no fixed PyPI release.

## Compensating control for Pillow

Repository code must not import or invoke `PIL.ImageMath` / `ImageMath.eval` / `ImageMath.lambda_eval`. A regression test scans the product source trees (`src/`, `apps/`, `tools/`) and fails if those operations are introduced.

The security workflow ignores **only** CVE-2026-137940 in pip-audit while the upstream package has no published fix. This is an explicit exception, not a claim that Pillow is patched or that the vulnerability is eliminated. Do not broaden the ignore list. Reassess immediately when Pillow publishes a fixed release and remove the exception.

## Exposure boundary

The advisory is relevant to code paths that invoke the affected ImageMath integer operations on crafted image data. The repository search on 2026-12-29 returned no ImageMath usage in the current source. This reduces known application-level exposure but does not remove the vulnerable library code from the installed dependency.

## References

- https://advisories.gitlab.com/pypi/pillow/CVE-2026-137940/
- https://nvd.nist.gov/vuln/detail/CVE-2026-137940
- https://nvd.nist.gov/vuln/detail/CVE-2026-145808
- https://github.com/huggingface/transformers/releases/tag/v5.25.0

## Required follow-up

1. Re-run `pip-audit -r requirements.txt` when an upstream Pillow fix is available.
2. Remove the `--ignore-vuln CVE-2026-137940` exception after upgrading to the fixed release.
3. Keep the ImageMath usage guard in the standard test suite.
