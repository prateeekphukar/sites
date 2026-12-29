---
kit_id: "catalog-channel-variant-key-crosswalk-room"
type: example
status: fictional
---
# Synthetic Example

> [!example] All identifiers, events, records, values and dates below are fictional.

### Declared context

as_of=2027-01-06, earliest_evidence_date=2027-01-01

### Requirements

| requirement_id | product | variant | revision | channel | market | requirement_ref |
|---|---|---|---|---|---|---|
| R1 | P-A | V-A | R2 | CH-A | M-A | QR1 |
| R2 | P-A | V-B | R2 | CH-A | M-A | QR2 |
| — | P-A | V-C | R2 | CH-B | M-A | QR3 |
| R4 | P-B | V-D | R2 | CH-A | M-A | QR4 |

### Mappings

| mapping_id | product | variant | revision | channel | market | listing_key | external_variant_key | observed_date | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | P-A | V-A | R2 | CH-A | M-A | L1 | X1 | 2027-01-05 | ER1 | mapping |
| E2 | P-A | V-B | R2 | CH-A | M-A | L1 | X2 | 2027-01-05 | ER2 | mapping |
| E3 | P-A | V-C | R2 | CH-B | M-A | L2 | X1 | 2027-01-05 | ER3 | mapping |
| E4 | P-B | V-D | R2 | CH-A | M-A | L1 | X2 | 2027-01-05 | ER4 | mapping |
| E5 | — | V-A | R2 | CH-A | M-A | L1 | X3 | 2027-01-05 | ER5 | mapping |
| — | — | — | — | — | — | — | — | — | — | — |

### Hand-calculated expected review

One of four distinct required mappings qualified; competing destination variant keys and missing admin held.

| key | state | listing_key | external_variant_key | evidence_refs |
|---|---|---|---|---|
| P-A/V-A/R2/CH-A/M-A | mapped_recorded | L1 | X1 | ['QR1', 'ER1'] |
| P-A/V-B/R2/CH-A/M-A | held_competing_key | — | — | ['QR2', 'ER2', 'ER4'] |
| P-A/V-C/R2/CH-B/M-A | held_missing_admin | — | — | ['QR3', 'ER3'] |
| P-B/V-D/R2/CH-A/M-A | held_competing_key | — | — | ['QR4', 'ER2', 'ER4'] |

needs_user_approval=False, held_count=3, unidentified_partial_rows=1, known_required_count=4, mapped_count=1. Null is not zero.

## Companion workflow: Catalog Channel Price Snapshot Reconcile

cutoff=2027-01-06T11:00:00Z

### Expected Prices
| requirement_id | product | variant | revision | channel | market | price_type | currency | expected_minor | expected_utc | requirement_ref |
|---|---|---|---|---|---|---|---|---|---|---|
| R1 | P-A | V-A | R2 | CH-A | M-A | base | USD | 1000 | 2027-01-06T09:00:00Z | QR1 |
| R2 | P-A | V-A | R2 | CH-A | M-A | sale | USD | 0 | 2027-01-06T09:00:00Z | QR2 |
| — | P-B | V-B | R2 | CH-A | M-A | base | USD | 500 | 2027-01-06T09:00:00Z | QR3 |

### Snapshots
| snapshot_id | product | variant | revision | channel | market | price_type | currency | observed_minor | observed_utc | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | P-A | V-A | R2 | CH-A | M-A | base | USD | 1100 | 2027-01-06T10:00:00Z | ER1 | snapshot |
| S2 | P-A | V-A | R2 | CH-A | M-A | sale | USD | 0 | 2027-01-06T10:00:00Z | ER2 | snapshot |
| S3 | P-B | V-B | R2 | CH-A | M-A | base | USD | 500 | 2027-01-06T10:00:00Z | ER3 | snapshot |
| S4 | — | V-B | R2 | CH-A | M-A | base | USD | 500 | 2027-01-06T10:00:00Z | ER4 | snapshot |
| — | — | — | — | — | — | — | — | — | — | — | — |

Two of three known exact price keys assessed: base +100 minor-unit variance, explicit zero sale exact; one held.

| key | state | expected_minor | observed_minor | difference_minor | evidence_refs |
|---|---|---|---|---|---|
| P-A/V-A/R2/CH-A/M-A/base/USD | difference_recorded | 1000 | 1100 | 100 | ['QR1', 'ER1'] |
| P-A/V-A/R2/CH-A/M-A/sale/USD | matched_recorded | 0 | 0 | 0 | ['QR2', 'ER2'] |
| P-B/V-B/R2/CH-A/M-A/base/USD | held_missing_admin | 500 | — | — | ['QR3', 'ER3'] |

## Related templates
- [[Templates/Requirements|Requirements]]
- [[Templates/Mappings|Mappings]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Reconciliation Review|Reconciliation Review]]
- [[Templates/Catalog Channel Price Snapshot Reconcile Worksheet|Catalog Channel Price Snapshot Reconcile Worksheet]]
- [[Home]]
