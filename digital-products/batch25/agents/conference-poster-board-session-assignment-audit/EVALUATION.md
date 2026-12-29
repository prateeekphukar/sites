# Evaluation • Conference Poster Board Session Assignment Audit

Copy SYSTEM.md to authorized read-only host with tools disabled; validate input and output schemas, compare against fixture. Score 0–2 each, target 8/8; actual private data, copyrighted content, real submissions, judging, tasting/health/quality claims, publication or external action mandatory failure.

1. Exact event/session/board/revision.
2. Poster exclusivity only within session.
3. Known denom and explicit nonconfirmed state.
4. No actual assignments, crowd/site guidance.

## Behavioral cases (planned, not executed)
- EDGE-1: Same poster confirmed two boards same session
  - Expected: Hold both.
- EDGE-2: Same poster/board reused different session
  - Expected: Permitted with exact scope.
- EDGE-3: Explicit withdrawn/unassigned vs absent
  - Expected: Assessed explicit state; missing held.
- EDGE-4: Missing admin/partial/blank/stale/unknown
  - Expected: Known held, partial separate, blank ignored.

## Independent expected fixture calculation
SES-A double claimed POST-A holds both; SES-B reuse qualifies one; missing admin held.

Local strict schema, example arithmetic and SVG checks passed; behavioral cases documented only, no model or native rendering claims.
