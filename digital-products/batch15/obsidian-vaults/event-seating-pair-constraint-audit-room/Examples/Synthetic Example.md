---
kit_id: "event-seating-pair-constraint-audit-room"
type: example
status: fictional
---
# Synthetic Example

> [!example] All identifiers, events, records, values and dates below are fictional.

Event EVT-A V2; four anonymous guests.

| Roster ID | Guest | Status | Table | Ref |
|---|---|---|---|---|
| R-A | G-A | confirmed | T1 | REF-G-A |
| R-B | G-B | confirmed | T1 | REF-G-B |
| R-C | G-C | confirmed | T2 | REF-G-C |
| R-D | G-D | declined | none | none |

| Rule ID | Pair | Relation | Ref |
|---|---|---|---|
| P1 | G-A/G-B | together | PREF1 |
| P2 | G-A/G-C | together | PREF2 |
| missing | G-B/G-C | apart | PREF3 |
| P4 | G-A/G-D | apart | PREF4 |
| P5 | G-C/G-D | apart | PREF5 |
| P6 | G-D/G-C | together | PREF6 |
| missing | unknown/G-A | apart | PARTIAL |
| | | | |

Expected: G-A/B satisfied recorded; G-A/C violated recorded; G-B/C held missing admin despite known tables; G-A/D nonattending; G-C/D repeated unordered conflicting held. **5 distinct known pairs, 2 assessed (1 satisfied, 1 violated), 2 held, 1 nonattending, 1 unidentified partial row.** Wholly empty last row ignored. No actual seating changes, event-person identities or health/safety judgement.

## Related templates
- [[Templates/Confirmed Guest Table Register|Confirmed Guest Table Register]]
- [[Templates/Declared Pair Rule Inventory|Declared Pair Rule Inventory]]
- [[Templates/Seating Pair Exceptions|Seating Pair Exceptions]]
- [[Templates/Seating Constraint Review|Seating Constraint Review]]
- [[Home]]
