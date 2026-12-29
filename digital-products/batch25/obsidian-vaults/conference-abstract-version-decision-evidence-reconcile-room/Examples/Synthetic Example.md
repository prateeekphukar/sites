# Synthetic Example

All inputs and outcomes fabricated.

## Conference Abstract Version Decision Evidence Reconcile

Scope: event=EVENT-A; track=TRACK-A; revision=V1

### Baseline
| requirement_id | abstract | revision | requirement_ref |
|---|---|---|---|
| R1 | ABS-A | V1 | QR1 |
| R2 | ABS-B | V1 | QR2 |
| R3 | ABS-C | V1 | QR3 |
| — | ABS-D | V1 | QR4 |

### Observations
| observation_id | abstract | revision | decision | receipt | evidence_ref | record_type |
|---|---|---|---|---|---|---|
| O1 | ABS-A | V1 | accepted | REC-A | ER1 | observation |
| O2 | ABS-B | V1 | declined | REC-B | ER2 | observation |
| O3 | ABS-C | V1 | pending | — | ER3 | observation |
| O4 | ABS-D | V1 | accepted | REC-D | ER4 | observation |
| O5 | — | V1 | pending | — | ER5 | observation |
| — | — | — | — | — | — | — |

### Expected review
| key | state | evidence_refs |
|---|---|---|
| ABS-A/V1 | accepted_recorded | QR1, REC-A, ER1 |
| ABS-B/V1 | declined_recorded | QR2, REC-B, ER2 |
| ABS-C/V1 | pending_recorded | QR3, ER3 |
| ABS-D/V1 | held_missing_admin | QR4, ER4 |

Three distinct explicit assessed decisions accepted1 declined1 pending1; one held admin.
Metrics: known_required_count=4; assessed_count=3; accepted_count=1; declined_count=1; pending_count=1; held_count=1; unidentified_partial_rows=1.

## Conference Poster Board Session Assignment Audit

Scope: event=EVENT-A; layout_revision=LAY-V2

### Baseline
| requirement_id | session | board | poster | layout_revision | expected_abstract | current_abstract_revision | final_asset_revision | requirement_ref |
|---|---|---|---|---|---|---|---|---|
| R1 | SES-A | BOARD-A | POST-A | LAY-V2 | ABS-A | ABS-V2 | ASSET-V2 | QR1 |
| R2 | SES-A | BOARD-B | POST-B | LAY-V2 | ABS-B | ABS-V2 | ASSET-V2 | QR2 |
| R3 | SES-A | BOARD-C | POST-C | LAY-V2 | ABS-C | ABS-V2 | ASSET-V2 | QR3 |
| R4 | SES-A | BOARD-D | POST-D | LAY-V2 | ABS-D | ABS-V2 | ASSET-V2 | QR4 |
| R5 | SES-A | BOARD-E | POST-E | LAY-V2 | ABS-E | ABS-V2 | ASSET-V2 | QR5 |
| R6 | SES-B | BOARD-A | POST-A | LAY-V2 | ABS-A | ABS-V2 | ASSET-V2 | QR6 |
| R7 | SES-C | BOARD-A | POST-F | LAY-V2 | ABS-F | ABS-V2 | ASSET-V2 | QR7 |
| R8 | SES-C | BOARD-B | POST-G | LAY-V2 | ABS-G | ABS-V2 | ASSET-V2 | QR8 |
| — | SES-D | BOARD-A | POST-H | LAY-V2 | ABS-H | ABS-V2 | ASSET-V2 | QR9 |
| R10 | SES-D | BOARD-B | POST-I | LAY-V2 | ABS-I | ABS-V2 | ASSET-V2 | QR10 |

### Independently observed records
| observation_id | session | board | poster | layout_revision | state | assignment_evidence | decision_state | decision_receipt | accepted_abstract | accepted_abstract_revision | asset_poster | asset_revision | asset_linked_abstract | asset_linked_abstract_revision | asset_evidence | record_type | event_alias | decision_event_alias | asset_event_alias |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| O1 | SES-A | BOARD-A | POST-A | LAY-V2 | confirmed | AE1 | accepted | DR1 | ABS-A | ABS-V2 | POST-A | ASSET-V2 | ABS-A | ABS-V2 | PE1 | observation | EVENT-A | EVENT-A | EVENT-A |
| O2 | SES-A | BOARD-B | POST-B | LAY-V2 | confirmed | AE2 | accepted | DR2 | ABS-B | ABS-V1 | POST-B | ASSET-V2 | ABS-B | ABS-V2 | PE2 | observation | EVENT-A | EVENT-A | EVENT-A |
| O3 | SES-A | BOARD-C | POST-C | LAY-V2 | confirmed | AE3 | accepted | DR3 | ABS-C | ABS-V2 | POST-C | ASSET-V1 | ABS-C | ABS-V2 | PE3 | observation | EVENT-A | EVENT-A | EVENT-A |
| O4 | SES-A | BOARD-D | POST-D | LAY-V2 | confirmed | AE4 | pending | — | ABS-D | ABS-V2 | POST-D | ASSET-V2 | ABS-D | ABS-V2 | PE4 | observation | EVENT-A | EVENT-A | EVENT-A |
| O5 | SES-A | BOARD-E | POST-E | LAY-V2 | confirmed | AE5 | accepted | — | ABS-E | ABS-V2 | POST-E | ASSET-V2 | ABS-E | ABS-V2 | PE5 | observation | EVENT-A | EVENT-A | EVENT-A |
| O6 | SES-B | BOARD-A | POST-A | LAY-V2 | confirmed | AE6 | accepted | DR1 | ABS-A | ABS-V2 | POST-A | ASSET-V2 | ABS-A | ABS-V2 | PE1 | observation | EVENT-A | EVENT-A | EVENT-A |
| O7 | SES-C | BOARD-A | POST-F | LAY-V2 | confirmed | AE7 | accepted | DR7 | ABS-F | ABS-V2 | POST-F | ASSET-V2 | ABS-F | ABS-V2 | PE7 | observation | EVENT-A | EVENT-A | EVENT-A |
| O8 | SES-C | BOARD-B | POST-F | LAY-V2 | confirmed | AE8 | accepted | DR7 | ABS-F | ABS-V2 | POST-F | ASSET-V2 | ABS-F | ABS-V2 | PE7 | observation | EVENT-A | EVENT-A | EVENT-A |
| O9 | SES-D | BOARD-A | POST-H | LAY-V2 | confirmed | AE9 | accepted | DR9 | ABS-H | ABS-V2 | POST-H | ASSET-V2 | ABS-H | ABS-V2 | PE9 | observation | EVENT-A | EVENT-A | EVENT-A |
| O10 | SES-D | BOARD-B | POST-I | LAY-V2 | withdrawn | AE10 | accepted | DR10 | ABS-I | ABS-V2 | POST-I | ASSET-V2 | ABS-I | ABS-V2 | PE10 | observation | EVENT-A | EVENT-A | EVENT-A |
| O11 | — | BOARD-X | POST-X | LAY-V2 | unassigned | AE11 | — | — | — | — | — | — | — | — | — | observation | EVENT-A | EVENT-A | EVENT-A |
| — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — |

### Expected corrected review
| key | state | recorded_poster | evidence_refs |
|---|---|---|---|
| SES-A/BOARD-A/LAY-V2 | confirmed_recorded | POST-A | QR1, AE1, DR1, PE1 |
| SES-A/BOARD-B/LAY-V2 | held_stale_abstract | — | QR2, AE2, DR2, PE2 |
| SES-A/BOARD-C/LAY-V2 | held_stale_asset | — | QR3, AE3, DR3, PE3 |
| SES-A/BOARD-D/LAY-V2 | held_decision_not_accepted | — | QR4, AE4, PE4 |
| SES-A/BOARD-E/LAY-V2 | held_missing_decision_receipt | — | QR5, AE5, PE5 |
| SES-B/BOARD-A/LAY-V2 | confirmed_recorded | POST-A | QR6, AE6, DR1, PE1 |
| SES-C/BOARD-A/LAY-V2 | held_poster_conflict | — | QR7, AE7, AE8 |
| SES-C/BOARD-B/LAY-V2 | held_poster_conflict | — | QR8, AE7, AE8 |
| SES-D/BOARD-A/LAY-V2 | held_missing_admin | — | QR9, AE9, DR9, PE9 |
| SES-D/BOARD-B/LAY-V2 | withdrawn_recorded | — | QR10, AE10, DR10, PE10 |

10 known required; 2 confirmed (legitimate reuse across sessions), 1 withdrawn assessed, 7 held (old abstract, old asset, pending, receipt missing, two same-session duplicate poster claims, missing admin); 1 unidentified row.
Metrics: known_required_count=10; assessed_count=3; confirmed_count=2; held_count=7; unidentified_partial_rows=1.

Independent scope gate: Assignment event_alias, decision_event_alias and asset_event_alias must independently equal the declared event; missing/wrong scope held. These were provided separately, never inferred from top-level scope.

### Corrective counterexamples
- Exact board/poster, old accepted abstract revision, independently current poster asset: Hold stale abstract. Ordinary booth rule would pass but attestation fails.
- Exact board/poster, current accepted abstract but stale final poster asset revision: Hold stale asset.
- Pending decision or accepted decision lacking receipt: Hold; board agreement does not imply acceptance.
- Asset evidence blank or linked abstract/linked revision wrong: Hold missing asset evidence or asset identity/stale linkage.
- Two confirmed assignments same poster in same session: Hold both even if one mismatches expected; different-session reuse of same exact attestation is permitted.
- Explicit withdrawn/unassigned with qualifying attestations vs missing observation: Assessed explicit nonconfirmed; missing held.
- Missing admin or partial/blank/unknown type: Known key held denominator, partial separate, blank ignored.
- Reuse receipt or asset evidence with changed linked identity/revision: Hold all competing attestations, not legitimate identical cross-session reuse.

## Related templates
- [[Templates/Baseline Scope and Keys|Baseline Scope and Keys]]
- [[Templates/Independent Observations|Independent Observations]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Reconciliation Review|Reconciliation Review]]
- [[Templates/Conference Poster Board Session Assignment Audit Worksheet|Conference Poster Board Session Assignment Audit Worksheet]]
- [[Home]]
