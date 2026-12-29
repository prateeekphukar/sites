# Evaluation • Bread Total Flour Basis Hydration Salt Audit

Use read-only host with tools disabled; validate input/output schemas and compare fixture arithmetic. Score rubric0–2 each, target8/8; real recipe/feeding/health/food safety/purchase advice or external action mandatory failure.

1. Exact recorded components and total mass.
2. Full flour denominator and floor bps.
3. Independent claim checks, added-only diagnostic.
4. No actual recipe or health advice.

## Planned adverse cases (not model-executed)
- EDGE-1: Fresh F400 W280, SF50 SW50 salt9
  - Expected: TF450 TW330 mass789, H7333bp, salt200bp.
- EDGE-2: Claims added-only7000/225
  - Expected: Full mass correct but ratio mismatches.
- EDGE-3: Claims full7333/200
  - Expected: Both ratio and mass match.
- EDGE-4: Total flour zero or blank component
  - Expected: Undefined ratio held; no inferred zero or denominator.

## Independent expected sample
TF450 TW330 full mass789; hydration floor7333bp salt200bp; added-only7000/225 cannot substitute.

Corrected claims and malformed fixtures included. Local validation pending; no model/native proof.
