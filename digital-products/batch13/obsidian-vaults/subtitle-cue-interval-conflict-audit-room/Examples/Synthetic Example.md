---
kit_id: "subtitle-cue-interval-conflict-audit-room"
type: example
status: fictional
---
# Synthetic Example

> [!example] All identifiers, events, records, values and dates below are fictional.

Track TRK-A V1, explicit bound 10000 ms (MED1), all rows have same declared track/version and separate evidence refs.

| Cue ID | Start ms | End ms | Ref |
|---|---:|---:|---|
| C1 | 1000 | 3000 | REF-C1 |
| C2 | 2000 | 2500 | REF-C2 |
| C3 | 2200 | 4000 | REF-C3 |
| C4 | 4000 | 5000 | REF-C4 |
| C5 | 9500 | 10500 | REF-C5 |
| C6 | 7000 | 7000 | REF-C6 |

All unordered conflicting pairs among valid intervals: C1/C2 (2000<2500), C1/C3 (2200<3000), C2/C3 (2200<2500). C4 adjacent to C3 at 4000, not an overlap; C5 bounds hold, C6 zero-duration hold. **6 distinct recorded cue IDs, 4 valid interval IDs, 3 distinct overlap pairs, 2 held.** Duplicate C4 evidence holds, no latest selection. A previously held row cannot be called clear merely because excluded. No soundtrack, media sync, subtitle meaning or translation reviewed.

## Related templates
- [[Templates/Track Metadata Scope|Track Metadata Scope]]
- [[Templates/Cue Interval Inventory|Cue Interval Inventory]]
- [[Templates/Pair Conflict Register|Pair Conflict Register]]
- [[Templates/Interval Audit Review|Interval Audit Review]]
- [[Home]]
