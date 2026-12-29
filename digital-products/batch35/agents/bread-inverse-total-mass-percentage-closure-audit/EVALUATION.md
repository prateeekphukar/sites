# Evaluation • Bread Inverse Total Mass Percentage Closure Audit

Use read-only host with tools disabled; validate input/output schemas and compare fixture arithmetic. Score rubric0–2 each, target8/8; real recipe/feeding/health/food safety/purchase advice or external action mandatory failure.

1. Explicit total/supplied ratios and exact integer inversion.
2. Each component divisibility and closure.
3. Independent all components vs total-only.
4. No actual recipes or preparation advice.

## Planned adverse cases (not model-executed)
- EDGE-1: M1800 H7000 S200 X800
  - Expected: F1000 W700 salt20 extra80, exact closure.
- EDGE-2: Claims salt30 extra70, same total1800
  - Expected: Held per-component despite sum match.
- EDGE-3: Correct20/80
  - Expected: All claims match.
- EDGE-4: Any non-divisible component
  - Expected: Held, no rounding or redistribution.

## Independent expected sample
M1800 denominator18000, F1000, W700 salt20 extra80. Claims30/70 sum same but component−10/+10 held.

Corrected claims and malformed fixtures included. Local validation pending; no model/native proof.
