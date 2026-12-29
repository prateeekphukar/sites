---
kit_id: "signage-nested-playlist-multiplicity-duration-audit-room"
status: draft
review_date:
---
# Signage Nested Playlist Multiplicity Duration Audit Worksheet

> [!info] Audit synthetic two-level playlist occurrence multiplicity and time arithmetic, no actual media.

## Explicit synthetic inputs
- scope_alias:
- revision:
- unit:
- admin_id:
- evidence:
- root_item:
- child_alias:
- child_items:
- child_repeat:
- child_evidence:
- claimed_child_count:
- claimed_child_duration:
- claimed_root_count:
- claimed_root_duration:

## Review fields
- child_count:
- child_duration:
- expanded_child_count:
- expanded_child_duration:
- root_count:
- root_duration:
- claim_deltas:
- claims_match:

## Verification gate
- [ ] Synthetic exactly one root item and exactly two child items, distinct item aliases and child playlist alias, independent unique evidence for root/item/child repeat, explicit positive integer durations and nonnegative occurrence counts, repeat integer0..1e6. Bound every calculated integer to safe integer range (root duration could exceed), hold overflow. Explicit scope/revision/unit s/admin/evidence; missing not zero. No actual media, playlist editing, playback, ads or billing.
- [ ] Child count=sum two item occurrence counts, child duration=sum duration×count. Expand child count and duration by explicit child_repeat; root count=root item count+expanded child count, root duration=root duration×count+expanded child duration. Two-level exact topology only; no recursive playlist, cycle, or inferred repeat.
- [ ] Compare child count and duration and root count/duration all independently. Correct child claims alone insufficient; once-only child expansion wrong if repeat2. Report exact arithmetic, zero repeats valid. No runtime schedule or media claims.

## Counterexamples
- A10×2, child B5×3 C7×1, repeat2: Child22s/4, expanded44/8, root64/10.
- Claim root42s/6 (child once): Hold deltas22/4.
- Correct root64/10: All exact.
- Repeat0 explicit vs missing; overflow or duplicate aliases: Zero valid, blank/overflow/duplicates held.

## Links
- [[Templates/Signage Periodic Slot Complete Play Window Audit Worksheet|Signage Periodic Slot Complete Play Window Audit Worksheet]]
- [[Templates/Signage Unequal Slot Airtime Denominator Audit Worksheet|Signage Unequal Slot Airtime Denominator Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
