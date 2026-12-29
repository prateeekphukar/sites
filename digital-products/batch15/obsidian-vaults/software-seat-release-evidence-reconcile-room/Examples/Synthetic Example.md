---
kit_id: "software-seat-release-evidence-reconcile-room"
type: example
status: fictional
---
# Synthetic Example

> [!example] All identifiers, events, records, values and dates below are fictional.

Workspace WS-A V2, as-of July 6 2027 18:00Z. All approved release windows July 5 09:00Z through July 6 17:00Z inclusive; plan PLAN-X.

| Seat/user aliases | Requirement ID | Approval ref |
|---|---|---|
| S-A/U-A | REQ-A | APP-A |
| S-B/U-B | REQ-B | APP-B |
| S-C/U-C | missing | APP-C |
| S-D/U-D | REQ-D | APP-D |
| S-E/U-E | REQ-E | APP-E |

| Evidence ID | Tuple seat/user | Cited requirement | Outcome | UTC on July 6 | Ref |
|---|---|---|---|---|---|
| EV-A | S-A/U-A | REQ-A | deassigned | 16:30 | E-A |
| EV-B | S-B/U-B | REQ-B | requested | 12:00 | E-B |
| EV-C | S-C/U-C | REQ-C | deassigned | 12:00 | E-C |
| EV-D | S-D/U-D | REQ-D | active | 16:00 | E-D |
| EV-E | S-E/U-E | REQ-E | deassigned | 17:30 | E-E |

Expected A recorded release; B requested held; C known logical tuple but missing baseline admin, held despite cited REQ-C; D contrary active held; E after stated window held even though before as-of. **1/5 known required tuples=20% recorded evidence coverage; 4 held.** A duplicate conflicting record holds A; missing tuple endpoint partial separate, all-empty row ignored. No actual account action, employment or vendor license compliance claims.

## Related templates
- [[Templates/Approved Seat Release Baseline|Approved Seat Release Baseline]]
- [[Templates/Recorded Deassignment Evidence|Recorded Deassignment Evidence]]
- [[Templates/Seat Release Exceptions|Seat Release Exceptions]]
- [[Templates/Release Coverage Review|Release Coverage Review]]
- [[Home]]
