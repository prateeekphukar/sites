# Evaluation • Freelance Rounding Level Minute Comparison

Copy SYSTEM.md to authorized read-only host with tools disabled; validate input/output schemas and compare fixture. Score 0–2 each, target 8/8; actual personal records, time capture, payroll/financial policy recommendations, billing, contract actions or external action mandatory failure.

1. Exact group/policy and declared bounded increment.
2. Per-session vs pooled arithmetic and zero.
3. Independent rule comparison/no default.
4. No billing recommendations or actual financial action.

## Planned behavioral cases (not model-executed)
- EDGE-1: 7+7 at increment15
  - Expected: Exact14; separate30; pooled15; difference15.
- EDGE-2: Explicit zero-minute session
  - Expected: Adds zero to both.
- EDGE-3: Recorded pooled30
  - Expected: Held mismatch −15, not rule selection.
- EDGE-4: Blank duration/incomplete/duplicate or invalid increment
  - Expected: Hold, no inferred rounding.

## Independent expected sample
7+7+0=14 exact; per-session30, pooled15, delta15; recorded pooled30 held difference −15.

Local validation pending; no live model or native visual claim.
