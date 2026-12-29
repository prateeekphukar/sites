---
kit_id: "household-part-reference-evidence-match-room"
type: example
status: fictional
---
# Synthetic Example

> [!example] All identifiers, events, records, values and dates below are fictional.

### Allowed References

| ref_id | item | model | revision | part | reference |
|---|---|---|---|---|---|
| R1 | TRAY | M-A | V2 | INSERT-A | MAN-01 |
| R2 | RACK | M-B | V1 | LABEL-B | MAN-02 |

### Proposals

| proposal_id | item | model | revision | part | proposal_ref | record_type |
|---|---|---|---|---|---|---|
| P1 | TRAY | M-A | V2 | INSERT-A | PREF1 | proposed |
| P2 | RACK | M-B | V0 | LABEL-B | PREF2 | proposed |
| — | RACK | M-B | V1 | LABEL-B | PREF3 | proposed |
| P4 | TRAY | M-A | V2 | INSERT-X | PREF4 | unknown |
| P5 | TRAY | — | V2 | INSERT-A | PREF5 | proposed |
| — | — | — | — | — | — | — |

### Hand-calculated expected review

One of four known proposals has exact documented match.

| key | state | evidence_refs |
|---|---|---|
| TRAY/M-A/V2/INSERT-A | matched_recorded | ['MAN-01', 'PREF1'] |
| RACK/M-B/V0/LABEL-B | held_wrong_reference | ['PREF2'] |
| RACK/M-B/V1/LABEL-B | held_missing_admin | ['PREF3'] |
| TRAY/M-A/V2/INSERT-X | held_unknown_type | ['PREF4'] |

Known aggregate counts: held_count=3, unidentified_partial_rows=1, known_proposal_count=4, matched_count=1. Explicit null denotes undefined; not zero. No action or real outcome verification.

## Related templates
- [[Templates/Allowed References|Allowed References]]
- [[Templates/Proposals|Proposals]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Reconciliation Review|Reconciliation Review]]
- [[Home]]
