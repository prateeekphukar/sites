# Synthetic Example

All inputs and outcomes fictitious.

## Craft Market Booth Session Assignment Audit

Scope: event=EVENT-A; revision=V1

### Baseline
| requirement_id | session | slot | revision | vendor | capacity | requirement_ref |
|---|---|---|---|---|---|---|
| R1 | SES-A | SLOT-A | V1 | VEN-A | 1 | QR1 |
| R2 | SES-A | SLOT-B | V1 | VEN-B | 1 | QR2 |
| R3 | SES-B | SLOT-A | V1 | VEN-A | 1 | QR3 |
| — | SES-B | SLOT-B | V1 | VEN-C | 1 | QR4 |

### Observation
| observation_id | session | slot | revision | vendor | state | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|
| O1 | SES-A | SLOT-A | V1 | VEN-A | assigned | ER1 | observation |
| O2 | SES-A | SLOT-B | V1 | VEN-A | assigned | ER2 | observation |
| O3 | SES-B | SLOT-A | V1 | VEN-A | assigned | ER3 | observation |
| O4 | SES-B | SLOT-B | V1 | VEN-C | withdrawn | ER4 | observation |
| O5 | — | SLOT-A | V1 | VEN-B | assigned | ER5 | observation |
| — | — | — | — | — | — | — | — |

### Expected review
| key | state | recorded_vendor | evidence_refs |
|---|---|---|---|
| SES-A/SLOT-A/V1 | held_vendor_conflict | — | QR1, ER1, ER2 |
| SES-A/SLOT-B/V1 | held_vendor_conflict | — | QR2, ER1, ER2 |
| SES-B/SLOT-A/V1 | assigned_recorded | VEN-A | QR3, ER3 |
| SES-B/SLOT-B/V1 | held_missing_admin | — | QR4, ER4 |

VEN-A conflict in SES-A holds two; SES-B reuse matches one; missing admin held.
Metrics: known_required_count=4; assessed_count=1; assigned_count=1; held_count=3; unidentified_partial_rows=1.

## Craft Market Stock Carryback Reconcile

Scope: event=EVENT-A; revision=V1

### Baseline
| line_id | sku | revision | opening_count | restock_count | closing_count | complete_log | no_dispositions_affirmed | line_ref |
|---|---|---|---|---|---|---|---|---|
| S1 | SKU-A | V1 | 10 | 2 | 4 | true | false | QR1 |
| S2 | SKU-B | V1 | 0 | 0 | 0 | true | true | QR2 |
| — | SKU-C | V1 | 3 | 1 | 3 | true | false | QR3 |

### Observation
| event_id | sku | revision | disposition | quantity | evidence_ref | record_type |
|---|---|---|---|---|---|---|
| E1 | SKU-A | V1 | sold | 5 | ER1 | disposition |
| E2 | SKU-A | V1 | donated | 2 | ER2 | disposition |
| E3 | SKU-A | V1 | damaged | 0 | ER3 | disposition |
| E4 | SKU-C | V1 | other | 1 | ER4 | disposition |
| E5 | — | V1 | sold | 1 | ER5 | disposition |
| — | — | — | — | — | — | — |

### Expected review
| key | state | opening_count | restock_count | observed_closing | calculated_closing | difference_count | evidence_refs |
|---|---|---|---|---|---|---|---|
| SKU-A/V1 | difference_recorded | 10 | 2 | 4 | 5 | 1 | QR1, ER1, ER2, ER3 |
| SKU-B/V1 | matched_recorded | 0 | 0 | 0 | 0 | 0 | QR2 |
| SKU-C/V1 | held_missing_admin | 3 | 1 | 3 | — | — | QR3, ER4 |

SKU-A expected closing5 vs observed4: +1. SKU-B affirmed zero. SKU-C held.
Metrics: known_required_count=3; assessed_count=2; matched_count=1; held_count=1; unidentified_partial_rows=1.

## Related templates
- [[Templates/Baseline Scope and Keys|Baseline Scope and Keys]]
- [[Templates/Independent Observations|Independent Observations]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Reconciliation Review|Reconciliation Review]]
- [[Templates/Craft Market Stock Carryback Reconcile Worksheet|Craft Market Stock Carryback Reconcile Worksheet]]
- [[Home]]
