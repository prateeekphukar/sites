---
kit_id: "tabletop-play-session-record-reconcile-room"
type: example
status: fictional
---
# Synthetic Example

> [!example] All identifiers, events, records, values and dates below are fictional.

### Declared context

non_gambling=True, session_alias=SES-A, game_alias=GAME-A, edition=ED1, session_date=2027-01-06, duration_min=0, completion=completed

### Expected Participants

| participant_id | participant | session | game | edition | requirement_ref |
|---|---|---|---|---|---|
| P1 | P-A | SES-A | GAME-A | ED1 | QR1 |
| P2 | P-B | SES-A | GAME-A | ED1 | QR2 |
| — | P-C | SES-A | GAME-A | ED1 | QR3 |

### Participation Observations

| observation_id | participant | session | game | edition | observed_date | duration_min | completion | participation | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|---|---|---|
| O1 | P-A | SES-A | GAME-A | ED1 | 2027-01-06 | 0 | completed | participated | ER1 | observation |
| O2 | P-B | SES-A | GAME-A | ED1 | 2027-01-06 | 0 | completed | not_participated | ER2 | observation |
| O3 | P-C | SES-A | GAME-A | ED1 | 2027-01-06 | 0 | completed | participated | ER3 | observation |
| O4 | — | SES-A | GAME-A | ED1 | 2027-01-06 | 0 | completed | participated | ER4 | observation |
| — | — | — | — | — | — | — | — | — | — | — |

### Hand-calculated expected review

Two of three known participants comparable, one participated and one explicitly not; zero duration declared but whole session completion evidence unresolved.

| key | state | evidence_refs |
|---|---|---|
| P-A/SES-A/GAME-A/ED1 | participated_recorded | ['QR1', 'ER1'] |
| P-B/SES-A/GAME-A/ED1 | not_participated_recorded | ['QR2', 'ER2'] |
| P-C/SES-A/GAME-A/ED1 | held_missing_admin | ['QR3', 'ER3'] |

needs_user_approval=False, held_count=1, unidentified_partial_rows=1, known_participant_count=3, assessed_count=2, participated_count=1, duration_min=0, completion_recorded=False. Null is not zero.

## Companion workflow: Tabletop Round Score Total Evidence

non_gambling=True

### Declared Totals
| total_id | session | game | revision | participant | declared_total | total_ref |
|---|---|---|---|---|---|---|
| T1 | SES-A | GAME-A | V1 | P-A | 3 | TR1 |
| T2 | SES-A | GAME-A | V1 | P-B | 3 | TR2 |

### Expected Rounds
| requirement_id | session | game | revision | participant | round | requirement_ref |
|---|---|---|---|---|---|---|
| Q1 | SES-A | GAME-A | V1 | P-A | ROUND-A | QR1 |
| Q2 | SES-A | GAME-A | V1 | P-A | ROUND-B | QR2 |
| Q3 | SES-A | GAME-A | V1 | P-A | ROUND-C | QR3 |
| — | SES-A | GAME-A | V1 | P-B | ROUND-A | QR4 |

### Score Observations
| score_id | session | game | revision | participant | round | points | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|---|
| S1 | SES-A | GAME-A | V1 | P-A | ROUND-A | 5 | ER1 | score |
| S2 | SES-A | GAME-A | V1 | P-A | ROUND-B | -2 | ER2 | score |
| S3 | SES-A | GAME-A | V1 | P-A | ROUND-C | 0 | ER3 | score |
| S4 | SES-A | GAME-A | V1 | P-B | ROUND-A | 3 | ER4 | score |
| S5 | SES-A | GAME-A | V1 | P-B | — | 0 | ER5 | score |
| — | — | — | — | — | — | — | — | — |

P-A three verified rounds total 3, difference zero; known P-B round lacks admin and remains held.

| key | state | required_round_count | verified_round_count | declared_total | recorded_sum | difference | evidence_refs |
|---|---|---|---|---|---|---|---|
| SES-A/GAME-A/V1/P-A | matched_recorded | 3 | 3 | 3 | 3 | 0 | ['TR1', 'ER1', 'ER2', 'ER3'] |
| SES-A/GAME-A/V1/P-B | held_missing_admin | 1 | 0 | 3 | — | — | ['TR2', 'QR4', 'ER4'] |

## Related templates
- [[Templates/Expected Participants|Expected Participants]]
- [[Templates/Participation Observations|Participation Observations]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Reconciliation Review|Reconciliation Review]]
- [[Templates/Tabletop Round Score Total Evidence Worksheet|Tabletop Round Score Total Evidence Worksheet]]
- [[Home]]
