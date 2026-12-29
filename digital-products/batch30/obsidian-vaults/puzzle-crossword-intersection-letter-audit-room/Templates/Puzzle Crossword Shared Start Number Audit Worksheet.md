---
kit_id: "puzzle-crossword-intersection-letter-audit-room"
status: draft
review_date:
---
# Puzzle Crossword Shared Start Number Audit Worksheet

> [!info] Audit a tiny original three-entry start-cell numbering inventory without crossword content or solving.

## Exact supplied fields
- puzzle_alias:
- revision:
- entries:

## Review fields
- distinct_starts:
- matched_count:
- held_count:
- results:

## Verification gate
- [ ] Original tiny synthetic puzzle alias/revision; exactly 3 supplied entries, no actual protected puzzle or clues. Each unique entry ID, integer row/column1..10, explicit A or D, recorded positive integer number1..3. Malformed data blocked; repeated same entry ID or same cell/direction invalid, hold whole inventory, no invented numbering. Across and Down may share same cell.
- [ ] Compute sorted DISTINCT start coordinates in row-major order (row then column), rank 1-based. If both directions share start, both use same rank. Compare each recorded number to expected. Hold mismatches independently; do not rank entry rows or directions.
- [ ] Report distinct starts and per-entry expected/recorded values. Complete inventory exactly three entries; no general crossword validation, word filling or clue reconstruction. Invalid duplicate same direction yields blocked/needs_information without expected rank claims.

## Counterexample and positive check
- (1,1,A),(1,1,D),(2,1,A), numbers1,1,2: All matched; distinct starts2.
- Same coordinates numbers1,2,3: Expected1,1,2, first match only; rank entries incorrectly gives old rule pass.
- Duplicate same start and direction: Invalid inventory; don't treat as legitimate share.
- Coordinates outside1..10, missing entry or unknown direction: Schema invalid, blocked.

## Links
- [[Templates/Puzzle Crossword Intersection Letter Audit Worksheet|Puzzle Crossword Intersection Letter Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
