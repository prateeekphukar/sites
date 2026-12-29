---
kit_id: "signage-counter-generation-reset-delta-audit-room"
status: draft
review_date:
---
# Signage Counter Generation Reset Delta Audit Worksheet

> [!info] Audit fictional ordered logical-counter readings and independently evidenced linked reset delta arithmetic.

## Explicit synthetic inputs
- scope_alias:
- revision:
- unit:
- admin_id:
- evidence:
- counter_alias:
- prior:
- current:
- reset:
- claimed_pre:
- claimed_post:
- claimed_total:

## Review fields
- same_generation:
- pre_delta:
- post_delta:
- total_delta:
- pre_claim_delta:
- post_claim_delta:
- total_claim_delta:
- claims_match:

## Verification gate
- [ ] Fictional logical counter alias, strict scope/revision/unit count and admin/evidence; two distinct reading IDs/evidence with explicit generation aliases, positive unique sequences and nonnegative integer readings≤1e9, prior sequence<current. Independent claims pre/post/total. No hardware, live audience monitoring, actual advertising/playback/billing, resets or access. Missing not zero. Unknown generation or duplicate evidence/reading held.
- [ ] If same generation: reset explicitly null; current≥prior, pre_delta=current−prior, post_delta=0, total=pre. A reset record in same generation held. If generations differ: exactly one independent distinct reset metadata record, exact counter alias, linked prior/current IDs and from/to generation aliases, strictly prior.sequence<reset.sequence<current.sequence. Old terminal≥prior reading, new opening≤current; explicit nonnegative readings incl zero. Missing/invalid reset, multiple, stale links/order, duplicate evidence held.
- [ ] For valid different generation: pre=old_terminal−prior, post=current−new_opening, total=pre+post. Compare independent all three claims exact, signed deltas calculated−claim; same raw reading subtraction insufficient. No actual counter reset/control or audience metrics claim.

## Counterexamples
- Same gen100→120, reset null: Pre20 post0 total20.
- Different gen100→20 with reset terminal130 opening0: Pre30 post20 total50, raw subtraction−80 wrong.
- Missing/inconsistent linked reset or bad sequence: Held, never assume reset zero.
- Same gen with reset or decreasing value: Held, no inferred generation.

## Links
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
