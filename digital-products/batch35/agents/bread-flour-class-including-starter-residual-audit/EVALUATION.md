# Evaluation • Bread Flour Class Including Starter Residual Audit

Use read-only host with tools disabled; validate input/output schemas and compare fixture arithmetic. Score rubric0–2 each, target8/8; real recipe/feeding/health/food safety/purchase advice or external action mandatory failure.

1. Exact class split and unit/evidence.
2. Subtract matching starter class only; negative hold.
3. Both independent class and total claim gates.
4. No actual recipe/flour purchase advice.

## Planned adverse cases (not model-executed)
- EDGE-1: T500 A3000bp starterA100 B50
  - Expected: Target150/350, fresh50/300 total350.
- EDGE-2: Claim fresh100/250 same total
  - Expected: Class deltas−50/+50 held.
- EDGE-3: StarterA160 B0 total ample
  - Expected: A residual−10 invalid even fresh total340.
- EDGE-4: Fractional target share or blank
  - Expected: Hold, do not round.

## Independent expected sample
Target150/350; starter100/50; fresh50/300=350. Wrong100/250 same total held; corrected passes.

Corrected claims and malformed fixtures included. Local validation pending; no model/native proof.
