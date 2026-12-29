---
kit_id: "pet-sitter-routine-task-evidence-room"
type: example
status: fictional
---
# Synthetic Example

> [!example] All identifiers, events, records, values and dates below are fictional.

Review cutoff Apr 3 2027 17:00Z. Pet alias PET-A only; all occurrence windows inclusive.

| Visit | Task occurrence | Window UTC | Agreement ref |
|---|---|---|---|
| V1 | replace-used-bag | Apr 3 10:00–11:00 | AG-BAG |
| V1 | put-away-towel | Apr 3 10:00–11:00 | AG-TOWEL |
| V1 | rinse-washable-bowl | Apr 3 10:00–11:00 | AG-BOWL |
| V1 | return-toy | Apr 3 10:00–11:00 | AG-TOY |
| V2 | put-away-towel | Apr 4 10:00–11:00 | AG-V2 |

| Evidence ID | Visit / key | Outcome | Event UTC | Ref |
|---|---|---|---|---|
| E1 | V1 / replace-used-bag | done | Apr 3 10:15 | REF-E1 |
| E2 | V1 / put-away-towel | skipped | Apr 3 10:20 | REF-E2 |
| E3 | V1 / rinse-washable-bowl | done | Apr 3 11:01 | REF-E3 |

Expected: one done recorded, one skipped, one held outside window, one missing (V1 return-toy), one not-yet-due (V2 towel). **5 required distinct occurrences; 1 done, 1 skipped, 2 held/missing, 1 not-yet-due.** A duplicate E1 holds that occurrence, even if same outcome. No claim of actual care, wellbeing, access or visit completion.

## Related templates
- [[Templates/Agreed Task Occurrence Register|Agreed Task Occurrence Register]]
- [[Templates/Routine Evidence Log|Routine Evidence Log]]
- [[Templates/Task Evidence Exceptions|Task Evidence Exceptions]]
- [[Templates/Visit Task Review|Visit Task Review]]
- [[Home]]
