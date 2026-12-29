# Evaluation • Bread Feed Ratio Integer Reserve Closure Audit

Use read-only host with tools disabled; validate input/output schemas and compare fixture arithmetic. Score rubric0–2 each, target8/8; real recipe/feeding/health/food safety/purchase advice or external action mandatory failure.

1. Exact supplied ratio and nonnegative masses.
2. Integer component closure and separate reserve/use.
3. Independent component and leftover claims.
4. No actual recipe/feeding or safety advice.

## Planned adverse cases (not model-executed)
- EDGE-1: T250 ratio1:2:2, use180 reserve50
  - Expected: Exact components50/100/100; leftover20.
- EDGE-2: Claim leftover0
  - Expected: Held +20 despite exact component claims.
- EDGE-3: Claim leftover20
  - Expected: All exact.
- EDGE-4: T not divisible or use+reserve>T
  - Expected: Held, no rounding/negative capacity.

## Independent expected sample
250 with1:2:2 gives50/100/100. use180 reserve50 =>left20; claim0 wrong, corrected20 passes.

Corrected claims and malformed fixtures included. Local validation pending; no model/native proof.
