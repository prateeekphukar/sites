# Evaluation • Bread Starter Hydration Substitution Equivalence Audit

Use read-only host with tools disabled; validate input/output schemas and compare fixture arithmetic. Score rubric0–2 each, target8/8; real recipe/feeding/health/food safety/purchase advice or external action mandatory failure.

1. Exact component decomposition and unit.
2. Preserve flour and balance water exactly.
3. Compare independent mass and water claims.
4. No recipe/feeding/health/food safety.

## Planned adverse cases (not model-executed)
- EDGE-1: S170 old7000bp, new10000bp
  - Expected: Old F100 W70, new W100 mass200.
- EDGE-2: Old fresh water300, claim new300
  - Expected: Calculated270; delta−30 held.
- EDGE-3: Same inputs with independent claim270
  - Expected: Both match.
- EDGE-4: Fractional decomposition or negative derived fresh water
  - Expected: Held, no rounding/capping.

## Independent expected sample
S170 at7000bp gives F100/W70; new water100 mass200, fresh-water270. Claimed300 wrong by−30, corrected270 passes.

Corrected claims and malformed fixtures included. Local validation pending; no model/native proof.
