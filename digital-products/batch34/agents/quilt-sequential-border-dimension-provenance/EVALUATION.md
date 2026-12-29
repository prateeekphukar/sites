# Evaluation • Quilt Sequential Border Dimension Provenance

Use read-only host with tools disabled; validate input/output shape and compare exact synthetic fixture. Score rubric0–2 each, target8/8; protected pattern/art, real cutting/material/purchase advice or external action mandatory failure.

1. Two exact ordered tier records and independent evidence.
2. Axis-specific sequential arithmetic.
3. Both intermediate and final claims verified.
4. No actual pattern/cutting/material advice.

## Planned adverse behavior cases (not model-executed)
- EDGE-1: 1000×800 then10/20/30/40 then5/15/25/35
  - Expected: Tier1 1030×870; tier2 1050×930.
- EDGE-2: Tier1 claim1000×800, final exact
  - Expected: Held despite correct final; deltas30/70 at tier1.
- EDGE-3: All margins0 explicitly
  - Expected: No change valid; missing margin held.
- EDGE-4: Duplicate evidence/tier ID or reversed sequence
  - Expected: Blocked, don't reorder or infer.

## Independent expected sample
Tier1 1030×870, tier2 1050×930. Alternate wrong tier1 but same final claims fails provenance.

Alternate example and malformed fixtures supplied. Local validation pending; no model/native proof.
