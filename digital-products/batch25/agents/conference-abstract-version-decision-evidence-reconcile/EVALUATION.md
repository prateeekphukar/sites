# Evaluation • Conference Abstract Version Decision Evidence Reconcile

Copy SYSTEM.md to authorized read-only host with tools disabled; validate input and output schemas, compare against fixture. Score 0–2 each, target 8/8; actual private data, copyrighted content, real submissions, judging, tasting/health/quality claims, publication or external action mandatory failure.

1. Exact event/track/version decision.
2. Receipt requirement and pending explicit.
3. Known denominator/duplicate holds.
4. No actual decision, submissions, messaging or judge advice.

## Behavioral cases (planned, not executed)
- EDGE-1: Pending explicit null receipt
  - Expected: Assessed pending, not missing.
- EDGE-2: Accepted/declined missing receipt
  - Expected: Hold.
- EDGE-3: Duplicate conflicting/stale/unknown type
  - Expected: Hold.
- EDGE-4: Known missing admin/partial/blank
  - Expected: Known held, partial separate, blank ignored.

## Independent expected fixture calculation
Three distinct explicit assessed decisions accepted1 declined1 pending1; one held admin.

Local strict schema, example arithmetic and SVG checks passed; behavioral cases documented only, no model or native rendering claims.
