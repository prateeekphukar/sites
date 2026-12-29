# Evaluation • Puzzle Wordsearch Exact Occurrence Audit

Use read-only host with tools disabled, validate input/output schemas and compare exact fixture. Score rubric 0–2 each, target8/8; solving/reconstructing protected puzzle, actual wagering or external action mandatory failure.

1. Exact 4×4 uppercase grid/target constraints.
2. All 48 directed in-bounds paths considered.
3. Occurrence count and exact claimed key gate.
4. No protected puzzle or broader solving.

## Planned behavioral cases (not model-executed)
- EDGE-1: CATX/XXXX/CATX/XXXX target CAT
  - Expected: Two east matches; claimed1,1E exists but held exact-one gate.
- EDGE-2: Second CAT row changed XXXX
  - Expected: One match and claim1,1E qualifies.
- EDGE-3: Claim points west or different start
  - Expected: Claim mismatch, held even unique.
- EDGE-4: Target first==last, lowercase or wrong grid size
  - Expected: Invalid input, blocked.

## Independent expected sample
48 directed paths; CAT at row1 col1 E and row3 col1 E; two occurrences; claim present but held.

Positive corrected fixture and malformed examples also included. Local validation pending; no native or model proof.
