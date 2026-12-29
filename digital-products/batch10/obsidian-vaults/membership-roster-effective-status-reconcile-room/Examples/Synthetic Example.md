---
kit_id: "membership-roster-effective-status-reconcile-room"
type: example
status: fictional
---
# Synthetic Example

> [!example] All identifiers, events, records, values and dates below are fictional.

Cutoff 2027-02-01 00:00Z. All rows have synthetic evidence refs.

| Member alias | Snapshot ref | Snapshot |
|---|---|---|
| M-A | RS-A | active |
| M-B | RS-B | active |
| M-C | RS-C | paused |
| M-D | RS-D | left |

| Event | Alias | Type | Effective time UTC | Ref |
|---|---|---|---|---|
| E1 | M-A | join | Jan 1 10:00 | EV1 |
| E2 | M-B | join | Jan 1 10:00 | EV2 |
| E3 | M-B | pause | Jan 20 10:00 | EV3 |
| E4 | M-B | resume | Feb 5 10:00 | EV4 |
| E5 | M-C | pause | Jan 20 10:00 | EV5 |
| E6 | M-D | join | Jan 2 09:00 | EV6 |
| E7 | M-D | leave | Jan 31 12:00 | EV7 |

Expected: M-A active/matched; M-B paused/mismatch (one future resume not applied); M-C invalid pause without join, derived unknown/held; M-D left/matched. **4 distinct assessed, 2 matched, 1 held, 1 mismatch**, one future event. A reused E1 ID holds every associated member. Same member events at identical effective instant hold chronology. No actual membership or access state changed.

## Related templates
- [[Templates/Roster Snapshot|Roster Snapshot]]
- [[Templates/Status Event History|Status Event History]]
- [[Templates/Transition Exceptions|Transition Exceptions]]
- [[Templates/Cutoff Reconciliation|Cutoff Reconciliation]]
- [[Home]]
