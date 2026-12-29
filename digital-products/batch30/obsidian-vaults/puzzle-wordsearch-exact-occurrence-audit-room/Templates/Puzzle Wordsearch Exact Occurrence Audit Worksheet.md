---
kit_id: "puzzle-wordsearch-exact-occurrence-audit-room"
status: draft
review_date:
---
# Puzzle Wordsearch Exact Occurrence Audit Worksheet

> [!info] Enumerate all directed in-bounds paths for one invented three-letter target in an original 4×4 grid.

## Exact supplied fields
- puzzle_alias:
- revision:
- grid:
- target:
- claim:

## Review fields
- directed_paths_examined:
- occurrence_count:
- claimed_key_matches:
- held_count:
- matches:

## Verification gate
- [ ] Original supplied 4×4 uppercase rows, target exactly three uppercase letters first != last, explicit claimed start1..4 and 8 compass direction. No protected puzzle reuse, generation or solving other words. Reject invalid target symmetry, grid dimensions or direction. Positions 1-based; path not wrapped.
- [ ] Enumerate all 4×4 starting cells and all eight direction vectors; keep only those whose endpoint (r+2dr,c+2dc) is within 1..4. There are exactly 48 directed in-bounds three-cell paths (horizontal 16, vertical16, diagonal16). Read exactly 3 supplied letters for each; match target exact case. Record unique (start,direction) matches, no dedup of distinct path.
- [ ] Expected gate exactly one occurrence and claimed key equals that sole match. If two occurrences, claim can be among matches but held; if zero or claimed mismatch held. Report count, all matches and whether supplied key is among matching paths. No uniqueness claims beyond bounded supplied target.

## Counterexample and positive check
- CATX/XXXX/CATX/XXXX target CAT: Two east matches; claimed1,1E exists but held exact-one gate.
- Second CAT row changed XXXX: One match and claim1,1E qualifies.
- Claim points west or different start: Claim mismatch, held even unique.
- Target first==last, lowercase or wrong grid size: Invalid input, blocked.

## Links
- [[Templates/Puzzle Scramble Letter Multiplicity Audit Worksheet|Puzzle Scramble Letter Multiplicity Audit Worksheet]]
- [[Templates/Puzzle Bingo Pair Overlap Budget Worksheet|Puzzle Bingo Pair Overlap Budget Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
