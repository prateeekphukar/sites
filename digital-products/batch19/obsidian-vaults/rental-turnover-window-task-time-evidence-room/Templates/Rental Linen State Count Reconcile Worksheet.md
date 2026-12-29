---
kit_id: "rental-turnover-window-task-time-evidence-room"
template_type: "rental-linen-state-count-reconcile-worksheet"
status: draft
review_date:
tags:
  - template/rental-turnover-window-task-time-evidence-room
---
# Rental Linen State Count Reconcile Worksheet

> [!info] Compare declared synthetic linen totals to a complete mutually exclusive recorded state allocation.

## Review context
- Review alias:
- Explicit scope / cutoff and timezone:
- Reviewer role:
- Source limitations:

## Working table
### Snapshots
| snapshot_id | property | revision | linen_kind | unit | declared_total | snapshot_ref |
|---|---|---|---|---|---|---|
| | | | | | | |

### Bucket Observations
| bucket_id | property | revision | linen_kind | unit | state | quantity | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | |

### Results
| key | state | declared_total | verified_bucket_count | recorded_sum | difference | evidence_refs |
|---|---|---|---|---|---|---|
| | | | | | | |

## Verification gate
- [ ] 1. Synthetic property/version(snapshot)/linen kind/unit logical key; explicit count unit and nonnegative integer declared total (0 valid). No actual inventory, procurement recommendation, laundering methods, safety or guest-ready claim. Four required mutually exclusive state labels: available_clean (recorded as available clean), in_use (recorded allocated), away_laundry (recorded out for laundry), withdrawn (recorded removed from active circulation). These are supplied labels not hygiene assessment.
- [ ] 2. Unique snapshot admin ID/ref and exact key; known missing admin held denominator, partial missing logical key separately, wholly null ignored. Duplicate baseline key/admin/ref held.
- [ ] 3. One distinct observed bucket per expected label/key, unique bucket admin/evidence, record type bucket, explicit nonnegative integer quantity. Zero valid; null missing. Wrong revision/unit, duplicate label/ID/ref, unknown state/unclassified or record type, extra/missing bucket, missing evidence holds aggregate; unknown/unlinked separate. Do not infer withdrawn zero from omission.
- [ ] 4. Verified bucket count includes qualifying distinct explicit labels; a missing snapshot admin prevents assessment. Only all four complete and no unresolved extra/conflict for scope permit sum and difference=recorded sum−declared total; otherwise sum/difference null. One result per known scope, units never pooled. No actual stock or readiness decision.

**Unknowns / next evidence required:**
- 

## Linked notes
- [[Templates/Reconciliation Review|Reconciliation Review]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Home]]
