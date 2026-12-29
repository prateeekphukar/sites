---
kit_id: "puzzle-wordsearch-exact-occurrence-audit-room"
status: draft
review_date:
---
# Puzzle Bingo Pair Overlap Budget Worksheet

> [!info] Audit two original educational 3×3 token cards with explicit overlap cap; no gambling.

## Exact supplied fields
- puzzle_alias:
- revision:
- educational_only:
- card_a:
- card_b:
- overlap_cap:

## Review fields
- overlap_count:
- overlap_tokens:
- exclusive_a_count:
- exclusive_b_count:
- excess_over_cap:
- held_count:

## Verification gate
- [ ] Educational non-gambling original token sets only; no wagers, wagering strategy/prizes/stakes, actual proprietary card art. Two arrays exactly eight distinct uppercase token aliases A–Z length1..8 each excluding literal FREE (implicit center not input or compared). Explicit integer overlap cap0..8. Duplicate/FREE/invalid input blocked, no guessed token replacements.
- [ ] Compute intersection of sets (exact uppercase alias), count shared unique tokens, list lexicographically. Exclusives A and B each =8−overlap. Explicit nonnegative excess=max(0,overlap−cap). The implicit FREE center never contributes to count. Different token ordering irrelevant for overlap.
- [ ] Pass if overlap≤cap, hold if exceeds; no card generation recommendations, no randomness/fairness/actual game claims; educational records only.

## Counterexample and positive check
- A–H vs A–F,I,J, cap5: Shared6, excess1 held.
- Same cards cap6: Shared6 within cap, passes.
- Duplicate token or literal FREE: Schema invalid, no center counted.
- Cap0 or8: Explicit endpoints valid; no wagers or advice.

## Links
- [[Templates/Puzzle Wordsearch Exact Occurrence Audit Worksheet|Puzzle Wordsearch Exact Occurrence Audit Worksheet]]
- [[Templates/Puzzle Scramble Letter Multiplicity Audit Worksheet|Puzzle Scramble Letter Multiplicity Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
