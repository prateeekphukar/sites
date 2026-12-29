---
kit_id: "garden-harvest-container-net-weight-reconcile-room"
type: example
status: fictional
---
# Synthetic Example

> [!example] All identifiers, events, records, values and dates below are fictional.

### Declared context



### Batches

| batch_id | batch | crop | revision | unit | reported_net | batch_ref |
|---|---|---|---|---|---|---|
| B1 | HAR-A | CROP-A | V1 | kg | 7 | BR1 |
| B2 | HAR-B | CROP-B | V1 | g | 20 | BR2 |

### Expected Containers

| requirement_id | batch | crop | revision | unit | container | requirement_ref |
|---|---|---|---|---|---|---|
| R1 | HAR-A | CROP-A | V1 | kg | CONT-A | QR1 |
| R2 | HAR-A | CROP-A | V1 | kg | CONT-B | QR2 |
| — | HAR-B | CROP-B | V1 | g | CONT-C | QR3 |

### Weighing Observations

| observation_id | batch | crop | revision | unit | container | gross | tare | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|---|---|
| O1 | HAR-A | CROP-A | V1 | kg | CONT-A | 8 | 2 | ER1 | weighing |
| O2 | HAR-A | CROP-A | V1 | kg | CONT-B | 1 | 1 | ER2 | weighing |
| O3 | HAR-B | CROP-B | V1 | g | CONT-C | 25 | 5 | ER3 | weighing |
| O4 | — | CROP-B | V1 | g | CONT-C | 25 | 5 | ER4 | weighing |
| — | — | — | — | — | — | — | — | — | — |

### Hand-calculated expected review

HAR-A two verified containers, calculated 6 kg vs reported 7, difference −1; HAR-B missing expected admin held.

| key | state | expected_container_count | verified_container_count | reported_net | calculated_net | difference | evidence_refs |
|---|---|---|---|---|---|---|---|
| HAR-A/CROP-A/V1/kg | difference_recorded | 2 | 2 | 7 | 6 | -1 | ['BR1', 'ER1', 'ER2'] |
| HAR-B/CROP-B/V1/g | held_missing_admin | 1 | 0 | 20 | — | — | ['BR2', 'QR3', 'ER3'] |

needs_user_approval=False, held_count=1, unidentified_partial_rows=1, known_batch_count=2, assessed_count=1. Null is not zero.

## Companion workflow: Garden Harvest Disposition Quantity Reconcile



### Batches
| batch_id | batch | crop | revision | unit | declared_total | completeness | batch_ref |
|---|---|---|---|---|---|---|---|
| B1 | HAR-A | CROP-A | V1 | count | 10 | True | BR1 |
| B2 | HAR-B | CROP-B | V1 | kg | 5 | True | BR2 |
| B3 | HAR-C | CROP-C | V1 | count | 0 | True | BR3 |
| — | HAR-D | CROP-D | V1 | g | 4 | True | BR4 |

### Allocations
| allocation_id | batch | crop | revision | unit | disposition | quantity | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|---|
| A1 | HAR-A | CROP-A | V1 | count | retained | 6 | ER1 | allocation |
| A2 | HAR-A | CROP-A | V1 | count | shared | 3 | ER2 | allocation |
| A3 | HAR-A | CROP-A | V1 | count | recorded_loss | 0 | ER3 | allocation |
| A4 | HAR-B | CROP-B | V1 | kg | other | 6 | ER4 | allocation |
| A5 | — | CROP-D | V1 | g | retained | 1 | ER5 | allocation |
| — | — | — | — | — | — | — | — | — |

HAR-A allocated 9/10 count, remaining 1; HAR-B over-allocation held; HAR-C explicit affirmed zero; HAR-D missing admin held.

| key | state | declared_total | allocated_total | remaining | evidence_refs |
|---|---|---|---|---|---|
| HAR-A/CROP-A/V1/count | partial_recorded | 10 | 9 | 1 | ['BR1', 'ER1', 'ER2', 'ER3'] |
| HAR-B/CROP-B/V1/kg | held_overallocation | 5 | — | — | ['BR2', 'ER4'] |
| HAR-C/CROP-C/V1/count | balanced_recorded | 0 | 0 | 0 | ['BR3'] |
| HAR-D/CROP-D/V1/g | held_missing_admin | 4 | — | — | ['BR4'] |

## Related templates
- [[Templates/Baseline and Expected Keys|Baseline and Expected Keys]]
- [[Templates/Independent Observations|Independent Observations]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Reconciliation Review|Reconciliation Review]]
- [[Templates/Garden Harvest Disposition Quantity Reconcile Worksheet|Garden Harvest Disposition Quantity Reconcile Worksheet]]
- [[Home]]
