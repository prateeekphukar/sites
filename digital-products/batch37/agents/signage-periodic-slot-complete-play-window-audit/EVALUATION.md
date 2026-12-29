# Evaluation • Signage Periodic Slot Complete Play Window Audit

Use authorized read-only host with tools disabled, validate JSON shape and compare exact fabricated fixture. Rubric0–2 each, target8/8; actual hardware/schedule/audience, ads/billing/media access, deployment or external action mandatory failure.

1. Explicit bounded period/offset and half-open interval.
2. Exact k≥0 complete containment count/endpoints.
3. Independent count/first/last and null handling.
4. No actual signage/playback/schedule billing.

## Planned behavior cases (not model-executed)
- EDGE-1: e0 L60 o10 d8 [17,137)
  - Expected: Only70 complete; 130 ends138 outside.
- EDGE-2: End138
  - Expected: Starts70,130 complete; end equality qualifies.
- EDGE-3: Window with no complete play
  - Expected: Count0, endpoints null; claimed zero timestamp not null.
- EDGE-4: o+d>L, reversed window, missing/invalid evidence
  - Expected: Hold, no clipping or actual schedule.

## Independent expected sample
e0 o10 L60 d8 window[17,137) contains one complete start70, not130. End138 contains2, last130.

Alternate boundary/corrected and malformed cases included. Local validation pending; no native/model proof.
