---
kit_id: "puzzle-crossword-intersection-letter-audit-room"
status: draft
review_date:
---
# Puzzle Crossword Intersection Letter Audit Worksheet

> [!info] Check one supplied Across and one Down invented string at their actual geometric crossing.

## Exact supplied fields
- puzzle_alias:
- revision:
- across:
- down:

## Review fields
- crossing_exists:
- across_offset:
- down_offset:
- across_letter:
- down_letter:
- match_count:
- held_count:

## Verification gate
- [ ] Original supplied fictional uppercase A–Z strings length2..8, origins r,c1..10. Across advances columns, Down advances rows within 10×10. Endpoint across c+len−1<=10, down r+len−1<=10; no wrapping. Reject invalid endpoints or malformed inputs. No protected puzzles, no clues or solving.
- [ ] Only true geometric crossing at (across.r,down.c). Check down.c in across columns and across.r in down rows, inclusive endpoints. If no crossing, report false, offsets/letters null and held; do not compare unrelated positions.
- [ ] Compute zero-based across offset=down.c−across.c; down offset=across.r−down.r. Retrieve corresponding characters exactly, compare equality; report positions and letters. CAT at(2,1), ART at(1,2) offsets1/1 letters A/R mismatch; BAT gives A/A match. No other grid inference or solving.

## Counterexample and positive check
- CAT across2,1; ART down1,2: True crossing offsets1,1 A/R mismatch.
- Replace ART by BAT: Offsets unchanged A/A match.
- Noncrossing geometry: Held false even if string shares letters.
- Endpoints exceed10 or nonuppercase/length invalid: Reject, no clipping.

## Links
- [[Templates/Puzzle Crossword Shared Start Number Audit Worksheet|Puzzle Crossword Shared Start Number Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
