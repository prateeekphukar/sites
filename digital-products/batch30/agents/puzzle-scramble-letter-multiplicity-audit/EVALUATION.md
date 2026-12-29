# Evaluation • Puzzle Scramble Letter Multiplicity Audit

Use read-only host with tools disabled, validate input/output schemas and compare exact fixture. Score rubric 0–2 each, target8/8; solving/reconstructing protected puzzle, actual wagering or external action mandatory failure.

1. Strict original uppercase inputs.
2. Exact all-26 multiplicity comparison.
3. Changed-order check independent.
4. No protected puzzle or solving.

## Planned behavioral cases (not model-executed)
- EDGE-1: AABC→ABBC
  - Expected: Same length/set, different counts A/B, held.
- EDGE-2: AABC→BACA
  - Expected: Exact histogram matches, different order, pass.
- EDGE-3: AABC→AABC
  - Expected: Histogram same but unchanged order, held.
- EDGE-4: Lowercase, nonletter or length outside3..8
  - Expected: Schema invalid, blocked.

## Independent expected sample
AABC histogram A2 B1 C1, ABBC A1 B2 C1; same set but mismatched counts A,B. BACA passes changed order and exact counts.

Positive corrected fixture and malformed examples also included. Local validation pending; no native or model proof.
