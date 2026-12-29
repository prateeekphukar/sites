# Evaluation • Signage Cycle Phase Circular Distance Audit

Use authorized read-only host with tools disabled, validate JSON shape and compare exact fabricated fixture. Rubric0–2 each, target8/8; actual hardware/schedule/audience, ads/billing/media access, deployment or external action mandatory failure.

1. Exact bounded modulo phases; two distinct explicit synthetic screens and independent evidence.
2. Circular min vs raw difference.
3. Tolerance ≤ floor(period/2), inclusive distance and independent flag/claims.
4. No hardware synchronization or live runtime claims.

## Planned behavior cases (not model-executed)
- EDGE-1: 60000, elapsed59500/500, tol1000
  - Expected: Phases59500/500, raw59000 circular1000, inclusive pass.
- EDGE-2: Tolerance999, flag false correct
  - Expected: Claims exact but outside tolerance held.
- EDGE-3: Elapsed equal or multiple periods
  - Expected: Phase same => distance0, not missing.
- EDGE-4: Period0 or missing tolerance
  - Expected: Invalid, no default timing.

- EDGE-5: Duplicate screen aliases or shared/reused per-screen evidence
  - Expected: Semantic invalid, held before arithmetic.
- EDGE-6: Period60000 tolerance30001
  - Expected: Semantic invalid, no clamping above half period.
- EDGE-7: Odd period60001 tolerance30000 vs30001
  - Expected: 30000 is valid bound; 30001 invalid.

## Independent expected sample
Phase59500 vs500 raw59000 wrap distance1000; tolerance1000 passes, tolerance999 hold even correctly claimed false.

Alternate boundary/corrected and malformed cases included. New required fields validated structurally; four semantic-invalid cases require independent cross-field oracle. Local validation pending; no native/model proof.
