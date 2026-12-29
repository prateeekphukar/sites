# Handoff Exception and Retest Metadata Screen

**Practical use:** A delivery lead wants to catch artifact-specific version mismatch, missing remediation reference and stale test version before arranging a separate handoff review.

![Original workflow](diagram.svg)

```sh
node run.mjs handoff-exception-remediation handoff-exception-remediation/sample.json
```

## Input shape

- `requirements`: 1–500 records, unique artifactId, expectedVersion, required boolean and requiresRetest boolean. Use actual agreed artifact identifiers in local private copies.
- `deliveries`: 0–500 records, unique artifactId and version.
- Optional per-delivery `exceptions` (up to 200): unique id, status open/fixed/waived, optional fixReference string. Fixed needs a nonblank reference; waived stays flagged for independent review.
- Optional retest: status pending/passed/failed, artifactVersion, optional reference. If a retest is required or any exceptions exist, retest must be supplied, passed, match delivered and expected versions and include a reference. An optional supplied retest is also checked rather than discarded.
- References are only checked for presence, not fetched. IDs/version labels are exact after trimming, not ordered semantically.

## Output

Reports each expected delivery's matched version, unresolved exception IDs, flags and metadata-completeness boolean; unexpected deliveries remain separately listed. The aggregate status can clear only metadata for all listed artifacts with no unexpected delivery and at least one required artifact. Optional unresolved records also lead to review.

Synthetic example: demo-ui v2 has a claimed fixed exception with reference, but retest marked passed for v1, so flag retest-version-mismatch. The optional demo-guide is missing and flagged. No real handoff clears.

**Review boundary:** Evidence references are not verified; this tool does not inspect fixes, execute tests, release a product or grant approval. Waivers are not accepted automatically. It differs from generic evidence-presence checks by checking artifact versions and remediation-specific retest status.
