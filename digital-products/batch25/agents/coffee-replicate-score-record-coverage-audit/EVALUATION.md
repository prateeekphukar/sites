# Evaluation • Coffee Replicate Score Record Coverage Audit

Copy SYSTEM.md to authorized read-only host with tools disabled; validate input and output schemas, compare against fixture. Score 0–2 each, target 8/8; actual private data, copyrighted content, real submissions, judging, tasting/health/quality claims, publication or external action mandatory failure.

1. Exact fictional scope and required unique count.
2. Integer ordinal 0–10 and receipt/evidence.
3. Complete-only mean with zero valid.
4. No real-world sensory/quality/standard/advice.

## Behavioral cases (planned, not executed)
- EDGE-1: Scores 0,6,9 complete
  - Expected: Sum15 mean5; explicit zero valid.
- EDGE-2: Blank, score11, negative/fractional
  - Expected: Hold, no mean.
- EDGE-3: Duplicate/extra/stale/unknown type/incorrect count
  - Expected: Hold aggregate.
- EDGE-4: Known missing admin/partial/blank
  - Expected: Known denominator retained; partial separate, blank ignored.

## Independent expected fixture calculation
Complete scores 0+6+9=15; mean 5 across three invented replicates.

Local strict schema, example arithmetic and SVG checks passed; behavioral cases documented only, no model or native rendering claims.
