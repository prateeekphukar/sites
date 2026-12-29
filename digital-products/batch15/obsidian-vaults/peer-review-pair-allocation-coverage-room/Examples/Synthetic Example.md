---
kit_id: "peer-review-pair-allocation-coverage-room"
type: example
status: fictional
---
# Synthetic Example

> [!example] All identifiers, events, records, values and dates below are fictional.

Project PRJ-A, round ROUND1 V1. Same-group exclusion declared. All three aliases eligible, distinct groups and quotas 1 incoming + 1 outgoing.

| Alias | Group | Roster ref |
|---|---|---|
| P-A | G1 | REF-P-A |
| P-B | G2 | REF-P-B |
| P-C | G3 | REF-P-C |

| Allocation ID | Reviewer → author | Ref |
|---|---|---|
| A1 | P-A → P-B | PAIR1 |
| A2 | P-B → P-A | PAIR2 |
| missing | P-C → P-A | PAIR3 |
| A4 | P-C → P-C | PAIR4 |
| A5 | P-B → P-C | PAIR5 |
| A6 | P-B → P-C | PAIR6 |

Expected A1/A2 valid reciprocal directed pairs; known PAIR3 missing admin held; A4 self held; PAIR5/6 same direction held duplicate. **5 distinct known directed pairs, 2 valid.** P-A and P-B incoming/outgoing 1/1 each; P-C 0/1 each (deficit 1 each). Incoming 2/3 =66.67% and outgoing 2/3=66.67% of explicit quotas, not review completion. Missing roster quota => aggregate scope incomplete/null. No actual assignment, student grades or identity records.

## Related templates
- [[Templates/Eligible Reviewer Author Roster|Eligible Reviewer Author Roster]]
- [[Templates/Submitted Directed Pair Register|Submitted Directed Pair Register]]
- [[Templates/Pair Allocation Exceptions|Pair Allocation Exceptions]]
- [[Templates/Incoming Outgoing Coverage Review|Incoming Outgoing Coverage Review]]
- [[Home]]
