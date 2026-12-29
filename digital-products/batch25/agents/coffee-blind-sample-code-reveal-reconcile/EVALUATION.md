# Evaluation • Coffee Blind Sample Code Reveal Reconcile

Copy SYSTEM.md to authorized read-only host with tools disabled; validate input and output schemas, compare against fixture. Score 0–2 each, target 8/8; actual private data, copyrighted content, real submissions, judging, tasting/health/quality claims, publication or external action mandatory failure.

1. Exact round/code/version and alias.
2. One-to-one within round; cross-round permitted.
3. Known denom/unrevealed/missing distinction.
4. No reveal action, preparation or coffee health/quality advice.

## Behavioral cases (planned, not executed)
- EDGE-1: Two codes reveal same sample same round
  - Expected: Hold both.
- EDGE-2: Same sample across rounds
  - Expected: Allowed.
- EDGE-3: Explicit unrevealed vs missing
  - Expected: Unrevealed distinct when evidence complete.
- EDGE-4: Known missing admin/partial/blank/stale/unknown type
  - Expected: Known held; partial separate; blank ignored.

## Independent expected fixture calculation
ROUND-A competing revealed SAMPLE-A holds both; ROUND-B reuse exact one; missing admin held.

Local strict schema, example arithmetic and SVG checks passed; behavioral cases documented only, no model or native rendering claims.
