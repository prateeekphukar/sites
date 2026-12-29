# Evaluation • Puzzle Mini Sudoku Key Consistency Audit

Use read-only host with tools disabled, validate input/output schemas and compare exact fixture. Score rubric 0–2 each, target8/8; solving/reconstructing protected puzzle, actual wagering or external action mandatory failure.

1. Exact 4×4 bounded digits and zero clue distinct.
2. All row/column/box exact multiset.
3. Independent clue coordinate matching.
4. No solve or uniqueness claim.

## Planned behavioral cases (not model-executed)
- EDGE-1: Latin 1234/2341/3412/4123
  - Expected: All rows and columns pass, all four boxes fail.
- EDGE-2: 1234/3412/2143/4321 with compatible clues
  - Expected: All row/column/box and clue checks pass.
- EDGE-3: Change one clue to disagree with valid key
  - Expected: Clue mismatch holds even valid boxes.
- EDGE-4: Invalid digit0 in solution or dimension mismatch
  - Expected: Schema invalid, blocked.

## Independent expected sample
Latin rows/cols valid4 each; all four boxes invalid. Compatible clues selected from valid key 1234/3412/2143/4321; 8 clues, 3 match Latin, 5 mismatch at (2,2),(2,3),(3,2),(3,4),(4,4). Replacement key passes compatible clues.

Positive corrected fixture and malformed examples also included. Local validation pending; no native or model proof.
