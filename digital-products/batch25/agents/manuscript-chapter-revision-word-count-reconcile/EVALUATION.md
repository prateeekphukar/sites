# Evaluation • Manuscript Chapter Revision Word Count Reconcile

Copy SYSTEM.md to authorized read-only host with tools disabled; validate input and output schemas, compare against fixture. Score 0–2 each, target 8/8; actual private data, copyrighted content, real submissions, judging, tasting/health/quality claims, publication or external action mandatory failure.

1. Exact chapter revision and unique sequence.
2. Whole counts and explicit zero.
3. Correct signed difference, complete-only totals.
4. No manuscript text or publishing/targets.

## Behavioral cases (planned, not executed)
- EDGE-1: Actual 120 vs plan100
  - Expected: Difference +20.
- EDGE-2: Explicit zero vs absent count
  - Expected: Zero comparable, null held.
- EDGE-3: Duplicate sequence/stale/unknown type/extra
  - Expected: Hold and total null.
- EDGE-4: Known missing admin/partial/blank
  - Expected: Known held, partial separate, blank ignored.

## Independent expected fixture calculation
CH-A +20, CH-B explicit zero match, CH-C held, total null.

Local strict schema, example arithmetic and SVG checks passed; behavioral cases documented only, no model or native rendering claims.
