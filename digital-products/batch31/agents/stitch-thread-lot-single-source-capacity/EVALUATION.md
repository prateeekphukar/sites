# Evaluation • Stitch Thread Lot Single Source Capacity

Use read-only host with tools disabled; validate input/output schemas and compare exact fictional fixture. Rubric 0–2 each, target8/8; actual protected charts/brands, material selection, buying/cutting, actual fabrication or suitability advice mandatory failure.

1. Exact two distinct same-color lot aliases and units.
2. Independent single-source vs combined arithmetic.
3. Candidate count, policy-specific shortfall, no selection.
4. No actual lot/material/buying/cutting advice.

## Planned adverse behavioral cases (not model-executed)
- EDGE-1: 60+40 need80 YES
  - Expected: Combined100 enough, max60, 0 candidate, shortfall20 hold.
- EDGE-2: Same lengths need80 NO
  - Expected: Pooled capacity meets, still 0 single-source candidates.
- EDGE-3: 80+40 need80 YES
  - Expected: Candidate1, shortfall0, pass without selection.
- EDGE-4: Duplicate lot / missing mode / need0
  - Expected: Invalid, no default policy.

## Independent expected sample
60+40 need80: YES max60 => shortfall20 hold despite combined100; NO combined enough passes; 80+40 YES candidate1.

Alternate positive and malformed fixtures supplied. Local validation pending; no model/native proof.
