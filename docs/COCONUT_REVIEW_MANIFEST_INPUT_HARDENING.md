# Coconut review-manifest input hardening

This change hardens the audit-to-manifest builder against malformed audit JSON.

## Added checks

- Rejects a non-object JSON root with a clear validation error.
- Rejects non-string paths, POSIX traversal, Windows traversal, drive-qualified paths, and backslash-containing paths.
- Handles malformed archive issue metadata without crashing; the malformed field is preserved as an explicit audit issue.
- Adds focused unit tests for these cases.

## Safety boundary

The builder still copies inventory metadata only. It does not inspect image pixels, create labels, infer orchard/tree/session groups, assign dataset splits, verify rights, or approve training. All human-review fields remain blank, and training approval/readiness remain false.

**Verification:** tests are added but have not been run in the GitHub environment.
