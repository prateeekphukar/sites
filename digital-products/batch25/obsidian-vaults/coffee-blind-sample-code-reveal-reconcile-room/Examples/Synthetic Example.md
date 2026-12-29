# Synthetic Example

All inputs and outcomes fabricated.

## Coffee Blind Sample Code Reveal Reconcile

Scope: session=SESSION-A; key_version=V2; observation_cutoff=2027-01-06T12:00:00Z

### Baseline
| requirement_id | round | code | version | expected_sample | requirement_ref |
|---|---|---|---|---|---|
| R1 | ROUND-A | CODE-A | V2 | SAMPLE-A | QR1 |
| R2 | ROUND-A | CODE-B | V2 | SAMPLE-B | QR2 |
| R3 | ROUND-A | CODE-C | V2 | SAMPLE-C | QR3 |
| R4 | ROUND-A | CODE-D | V2 | SAMPLE-D | QR4 |
| R5 | ROUND-A | CODE-E | V2 | SAMPLE-E | QR5 |
| R6 | ROUND-B | CODE-A | V2 | SAMPLE-A | QR6 |
| R7 | ROUND-C | CODE-A | V2 | SAMPLE-F | QR7 |
| R8 | ROUND-C | CODE-B | V2 | SAMPLE-G | QR8 |
| — | ROUND-D | CODE-A | V2 | SAMPLE-H | QR9 |

### Independently observed records
| observation_id | round | code | version | revealed_sample | state | seal_evidence | seal_utc | blind_evidence | blind_entry_utc | round_close_utc | reveal_evidence | reveal_utc | record_type | session_alias | sealed_key_version | blind_entry_key_version |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| O1 | ROUND-A | CODE-A | V2 | SAMPLE-A | revealed | SE1 | 2027-01-06T08:00:00Z | BE1 | 2027-01-06T09:00:00Z | 2027-01-06T10:00:00Z | RE1 | 2027-01-06T10:30:00Z | observation | SESSION-A | V2 | V2 |
| O2 | ROUND-A | CODE-B | V2 | SAMPLE-B | revealed | SE2 | 2027-01-06T08:00:00Z | BE2 | 2027-01-06T09:00:00Z | 2027-01-06T10:00:00Z | RE2 | 2027-01-06T09:30:00Z | observation | SESSION-A | V2 | V2 |
| O3 | ROUND-A | CODE-C | V2 | SAMPLE-C | revealed | SE3 | 2027-01-06T09:30:00Z | BE3 | 2027-01-06T09:00:00Z | 2027-01-06T10:00:00Z | RE3 | 2027-01-06T10:30:00Z | observation | SESSION-A | V2 | V2 |
| O4 | ROUND-A | CODE-D | V2 | SAMPLE-D | revealed | SE4 | 2027-01-06T08:00:00Z | — | 2027-01-06T09:00:00Z | 2027-01-06T10:00:00Z | RE4 | 2027-01-06T10:30:00Z | observation | SESSION-A | V2 | V2 |
| O5 | ROUND-A | CODE-E | V2 | — | unrevealed | SE5 | 2027-01-06T08:00:00Z | BE5 | 2027-01-06T09:00:00Z | 2027-01-06T10:00:00Z | RE5 | — | observation | SESSION-A | V2 | V2 |
| O6 | ROUND-B | CODE-A | V2 | SAMPLE-A | revealed | SE6 | 2027-01-06T10:00:00Z | BE6 | 2027-01-06T10:00:00Z | 2027-01-06T11:00:00Z | RE6 | 2027-01-06T11:00:00Z | observation | SESSION-A | V2 | V2 |
| O7 | ROUND-C | CODE-A | V2 | SAMPLE-F | revealed | SE7 | 2027-01-06T08:00:00Z | BE7 | 2027-01-06T09:00:00Z | 2027-01-06T10:00:00Z | RE7 | 2027-01-06T10:30:00Z | observation | SESSION-A | V2 | V2 |
| O8 | ROUND-C | CODE-B | V2 | SAMPLE-F | revealed | SE8 | 2027-01-06T08:00:00Z | BE8 | 2027-01-06T09:00:00Z | 2027-01-06T10:00:00Z | RE8 | 2027-01-06T10:30:00Z | observation | SESSION-A | V2 | V2 |
| O9 | ROUND-D | CODE-A | V2 | SAMPLE-H | revealed | SE9 | 2027-01-06T08:00:00Z | BE9 | 2027-01-06T09:00:00Z | 2027-01-06T10:00:00Z | RE9 | 2027-01-06T10:30:00Z | observation | SESSION-A | V2 | V2 |
| O10 | — | CODE-A | V2 | — | unrevealed | SE10 | 2027-01-06T08:00:00Z | BE10 | 2027-01-06T09:00:00Z | 2027-01-06T10:00:00Z | RE10 | — | observation | SESSION-A | V2 | V2 |
| — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — |

### Expected corrected review
| key | state | revealed_sample | evidence_refs |
|---|---|---|---|
| ROUND-A/CODE-A/V2 | matched_recorded | SAMPLE-A | QR1, SE1, BE1, RE1 |
| ROUND-A/CODE-B/V2 | held_chronology | — | QR2, SE2, BE2, RE2 |
| ROUND-A/CODE-C/V2 | held_chronology | — | QR3, SE3, BE3, RE3 |
| ROUND-A/CODE-D/V2 | held_missing_evidence | — | QR4, SE4, RE4 |
| ROUND-A/CODE-E/V2 | unrevealed_recorded | — | QR5, SE5, BE5, RE5 |
| ROUND-B/CODE-A/V2 | matched_recorded | SAMPLE-A | QR6, SE6, BE6, RE6 |
| ROUND-C/CODE-A/V2 | held_sample_conflict | — | QR7, RE7, RE8 |
| ROUND-C/CODE-B/V2 | held_sample_conflict | — | QR8, RE7, RE8 |
| ROUND-D/CODE-A/V2 | held_missing_admin | — | QR9, SE9, BE9, RE9 |

9 known required; 2 exact revealed matches (different-round reuse, equal-time allowed), 1 explicit unrevealed, 6 held (premature reveal, late seal, missing independent blind evidence, 2 same-round conflict, missing admin), 1 unidentified row.
Metrics: known_required_count=9; assessed_count=3; matched_count=2; unrevealed_count=1; held_count=6; unidentified_partial_rows=1.

Independent scope gate: Independent observed session_alias, sealed_key_version and blind_entry_key_version must exactly match the declared session and key_version; stale versions or wrong/missing session held, never inferred from reveal version.

### Corrective counterexamples
- Exact alias match, reveal timestamp before round close: Hold chronology; previous one-to-one rule would pass.
- Exact alias match, seal timestamp later than blind entry: Hold chronology.
- Missing independent blind or seal evidence despite complete dates: Hold missing evidence.
- Explicit unrevealed with null reveal alias/time, closed round before cutoff and state evidence: Assessed unrevealed, not matched. Reveal fields nonnull or close after cutoff holds.
- Equal instants for seal/entry or close/reveal: Allowed if all evidence present and within cutoff.
- Duplicate revealed sample within round; same sample different round: Hold all same-round competing codes; cross-round exact reuse permitted.
- Stale version, malformed/future timestamps, unknown state/type: Hold; no timestamp inference.
- Known missing admin, partial key, blank row: Known held denominator; partial separate; blank ignored.

## Coffee Replicate Score Record Coverage Audit

Scope: session=SESSION-A; rubric_version=V1; sample_alias=SAMPLE-A; declared_required_count=3; inventory_complete=true

### Baseline
| requirement_id | replicate | reviewer_alias | version | requirement_ref |
|---|---|---|---|---|
| R1 | REP-A | REV-A | V1 | QR1 |
| R2 | REP-B | REV-B | V1 | QR2 |
| R3 | REP-C | REV-C | V1 | QR3 |

### Observations
| observation_id | replicate | reviewer_alias | version | ordinal_score | receipt | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|
| O1 | REP-A | REV-A | V1 | 0 | REC-A | ER1 | observation |
| O2 | REP-B | REV-B | V1 | 6 | REC-B | ER2 | observation |
| O3 | REP-C | REV-C | V1 | 9 | REC-C | ER3 | observation |
| — | — | — | — | — | — | — | — |

### Expected review
| key | state | ordinal_score | evidence_refs |
|---|---|---|---|
| REP-A/REV-A/V1 | score_recorded | 0 | QR1, REC-A, ER1 |
| REP-B/REV-B/V1 | score_recorded | 6 | QR2, REC-B, ER2 |
| REP-C/REV-C/V1 | score_recorded | 9 | QR3, REC-C, ER3 |

Complete scores 0+6+9=15; mean 5 across three invented replicates.
Metrics: known_required_count=3; assessed_count=3; held_count=0; unidentified_partial_rows=0; complete_score_sum=15; complete_mean=5.

## Related templates
- [[Templates/Baseline Scope and Keys|Baseline Scope and Keys]]
- [[Templates/Independent Observations|Independent Observations]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Reconciliation Review|Reconciliation Review]]
- [[Templates/Coffee Replicate Score Record Coverage Audit Worksheet|Coffee Replicate Score Record Coverage Audit Worksheet]]
- [[Home]]
