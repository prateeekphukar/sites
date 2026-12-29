---
kit_id: "puzzle-mini-sudoku-key-consistency-audit-room"
status: draft
review_date:
---
# Puzzle Mini Sudoku Key Consistency Audit Worksheet

> [!info] Check a supplied original 4×4 clue matrix and proposed key for row, column, box and clue consistency only.

## Exact supplied fields
- puzzle_alias:
- revision:
- clues:
- solution:

## Review fields
- row_valid_count:
- column_valid_count:
- box_valid_count:
- clue_count:
- matching_clue_count:
- invalid_rows:
- invalid_columns:
- invalid_boxes:
- clue_mismatches:
- held_count:

## Verification gate
- [ ] Original supplied 4×4 clue matrix, 0 blank or digits1..4, supplied 4×4 solution key digits1..4 only. No protected puzzle, no generating/solving/uniqueness claim. Schema-invalid dimension/digit blocked; blank clue0 never compared against key as zero.
- [ ] For each of 4 rows, 4 columns and 4 nonoverlapping 2×2 boxes in row-major box order, check exactly multiset {1,2,3,4}; list invalid row/column/box indexes1-based. Latin square may satisfy rows and columns but fail boxes. Separately compare every nonzero clue to same key cell, report mismatching 1-based coordinates.
- [ ] Pass only all rows/columns/boxes exactly valid and every clue matches (empty clue grid acceptable structurally, no uniqueness inference). Otherwise hold and list diagnostics. No solution generation, no guarantee existence or uniqueness.

## Counterexample and positive check
- Latin 1234/2341/3412/4123: All rows and columns pass, all four boxes fail.
- 1234/3412/2143/4321 with compatible clues: All row/column/box and clue checks pass.
- Change one clue to disagree with valid key: Clue mismatch holds even valid boxes.
- Invalid digit0 in solution or dimension mismatch: Schema invalid, blocked.

## Links
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
