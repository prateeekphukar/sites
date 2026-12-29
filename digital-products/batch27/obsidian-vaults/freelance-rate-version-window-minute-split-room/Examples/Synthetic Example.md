# Synthetic Example

All work records and policies fabricated; no actual billed time or payment claims.

## Freelance Rate Version Window Minute Split

Scope: session=SES-A; client_alias=CLIENT-X; project=PROJ-A; start=0; end=60; complete_windows=true

### version_windows
| window_id | session | client_alias | project | version | start | end | points_per_minute | evidence | record_type |
|---|---|---|---|---|---|---|---|---|---|
| W1 | SES-A | CLIENT-X | PROJ-A | V1 | 0 | 30 | 2 | ER1 | version_window |
| W2 | SES-A | CLIENT-X | PROJ-A | V2 | 30 | 60 | 3 | ER2 | version_window |

### recorded_breakdown
| record_id | session | client_alias | project | version | minutes | points | evidence | record_type |
|---|---|---|---|---|---|---|---|---|
| R1 | SES-A | CLIENT-X | PROJ-A | V1 | 0 | 0 | RE1 | breakdown |
| R2 | SES-A | CLIENT-X | PROJ-A | V2 | 60 | 180 | RE2 | breakdown |

### recorded_total
| record_id | session | total_points | evidence | record_type |
|---|---|---|---|---|
| T1 | SES-A | 180 | TE1 | total |

### Expected review
| key | state | v1_minutes | v2_minutes | covered_minutes | gap_minutes | overlap_minutes | v1_points | v2_points | calculated_total_points | recorded_total_points | total_difference | evidence_refs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SES-A | held_recorded_mismatch | 30 | 30 | 60 | 0 | 0 | 60 | 90 | 150 | 180 | -30 | ER1, ER2, RE1, RE2, TE1 |

30+30 covered, gap/overlap0; contributions60+90=150 points. Recorded latest180 mismatch −30, wrong version breakdown.
Metrics: known_session_count=1; coherent_calculation_count=1; matched_count=0; held_count=1; unidentified_partial_rows=0.

### Counterexamples
- Session[0,60), V1[0,30)×2 V2[30,60)×3: 30×2+30×3=150, not latest180.
- V1[0,40), V2[30,60): 10 overlap, union60; point totals null.
- V1[0,25), V2[35,60): 10 gap; points null.
- Explicit point rate zero, wrong recorded breakdown or duplicate evidence: Zero valid; compare records exact; held mismatch/invalid.

## Freelance Rounding Level Minute Comparison

Scope: group=GROUP-A; client_alias=CLIENT-X; day_alias=DAY-A; policy_alias=POLICY-A; increment=15; complete_inventory=true

### sessions
| record_id | group | minutes | evidence | record_type |
|---|---|---|---|---|
| S1 | GROUP-A | 7 | ER1 | session |
| S2 | GROUP-A | 7 | ER2 | session |
| S3 | GROUP-A | 0 | ER3 | session |
| — | — | — | — | — |

### rounding_observations
| record_id | group | policy_alias | rule | recorded_minutes | evidence | record_type |
|---|---|---|---|---|---|---|
| R1 | GROUP-A | POLICY-A | pooled | 30 | RE1 | rounding_observation |

### Expected review
| key | state | exact_total | per_session_ceiling | pooled_ceiling | level_difference | recorded_minutes | recorded_rule | comparison_difference | evidence_refs |
|---|---|---|---|---|---|---|---|---|---|
| GROUP-A | held_recorded_mismatch | 14 | 30 | 15 | 15 | 30 | pooled | -15 | ER1, ER2, ER3, RE1 |

7+7+0=14 exact; per-session30, pooled15, delta15; recorded pooled30 held difference −15.
Metrics: known_group_count=1; coherent_calculation_count=1; matched_count=0; held_count=1; unidentified_partial_rows=0.

### Counterexamples
- 7+7 at increment15: Exact14; separate30; pooled15; difference15.
- Explicit zero-minute session: Adds zero to both.
- Recorded pooled30: Held mismatch −15, not rule selection.
- Blank duration/incomplete/duplicate or invalid increment: Hold, no inferred rounding.

## Related templates
- [[Templates/Freelance Rate Version Window Minute Split Worksheet|Freelance Rate Version Window Minute Split Worksheet]]
- [[Templates/Freelance Rounding Level Minute Comparison Worksheet|Freelance Rounding Level Minute Comparison Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
