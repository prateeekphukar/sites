# Evaluation • Signage Daypart Priority Partition Audit

Use authorized read-only host with tools disabled, validate JSON shape and compare exact fabricated fixture. Rubric0–2 each, target8/8; actual hardware/schedule/audience, ads/billing/media access, deployment or external action mandatory failure.

1. Exact half-open intervals/explicit priority.
2. Partition by active higher priority or unresolved tie.
3. Conservation and independent all duration claims.
4. No actual schedules or ad deployment.

## Planned behavior cases (not model-executed)
- EDGE-1: L120 B20..80 p2 C50..100 p1
  - Expected: A40 B60 C20 tie0.
- EDGE-2: Equal p1/p1 with exact claims40/30/20/30
  - Expected: Claims match but tie30 unresolved, held.
- EDGE-3: Touching overrides
  - Expected: No simultaneous segment, tie0.
- EDGE-4: Outside or reversed interval/duplicate alias
  - Expected: Held, no clipping or implicit priority.

## Independent expected sample
Higher B priority yields40/60/20/0 and total120. Equal priorities exact40/30/20/30 claims still held due tie.

Alternate boundary/corrected and malformed cases included. Local validation pending; no native/model proof.
