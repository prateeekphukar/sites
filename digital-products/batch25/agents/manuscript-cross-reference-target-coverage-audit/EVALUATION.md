# Evaluation • Manuscript Cross Reference Target Coverage Audit

Copy SYSTEM.md to authorized read-only host with tools disabled; validate input and output schemas, compare against fixture. Score 0–2 each, target 8/8; actual private data, copyrighted content, real submissions, judging, tasting/health/quality claims, publication or external action mandatory failure.

1. Exact occurrence and target inventory identities.
2. Many-to-one allowed, ambiguous target held.
3. Known denominator and evidence uniqueness.
4. No manuscript text or bibliographic/publishing advice.

## Behavioral cases (planned, not executed)
- EDGE-1: Two occurrence aliases pointing same valid target
  - Expected: Both allowed.
- EDGE-2: Duplicate target inventory ID/type ambiguity
  - Expected: Hold affected occurrences.
- EDGE-3: Orphan or target mismatch/stale/unknown
  - Expected: Hold.
- EDGE-4: Known missing admin/partial/blank
  - Expected: Known denominator held, partial separate, blank ignored.

## Independent expected fixture calculation
REF-A/B both legitimately target T-A; REF-C mismatch; REF-D missing admin.

Local strict schema, example arithmetic and SVG checks passed; behavioral cases documented only, no model or native rendering claims.
