# Evaluation • Bread Two Stage Component Conservation Ledger

Use read-only host with tools disabled; validate input/output schemas and compare fixture arithmetic. Score rubric0–2 each, target8/8; real recipe/feeding/health/food safety/purchase advice or external action mandatory failure.

1. Two ordered independently evidenced stages.
2. Component-wise removal bound before addition.
3. Derived intermediate and final independent claims.
4. No recipe/feeding/health or food safety advice.

## Planned adverse cases (not model-executed)
- EDGE-1: F100/W70 remove30/20 add60/40
  - Expected: Stage1 F130 W90.
- EDGE-2: Then remove40/30 add20/50
  - Expected: Stage2 F110 W110, derived from stage1 calculation not claim.
- EDGE-3: Claim stage1 140/80 but final correct
  - Expected: Hold first-stage deltas−10/+10, final exact doesn't cure.
- EDGE-4: Removal exceeds previous component, reversed sequence, duplicate evidence
  - Expected: Held; no offset or inferred timing.

## Independent expected sample
Stage1 130/90; Stage2 110/110. Claim incorrect stage1 but final exact held; corrected first stage matches.

Corrected claims and malformed fixtures included. Local validation pending; no model/native proof.
