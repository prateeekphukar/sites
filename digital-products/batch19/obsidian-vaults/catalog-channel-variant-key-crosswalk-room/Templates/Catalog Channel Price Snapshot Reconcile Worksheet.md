---
kit_id: "catalog-channel-variant-key-crosswalk-room"
template_type: "catalog-channel-price-snapshot-reconcile-worksheet"
status: draft
review_date:
tags:
  - template/catalog-channel-variant-key-crosswalk-room
---
# Catalog Channel Price Snapshot Reconcile Worksheet

> [!info] Compare independently observed synthetic price snapshots with exact declared expected master records.

## Review context
- Review alias:
- Explicit scope / cutoff and timezone:
- Reviewer role:
- Source limitations:

## Working table
### Expected Prices
| requirement_id | product | variant | revision | channel | market | price_type | currency | expected_minor | expected_utc | requirement_ref |
|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | |

### Snapshots
| snapshot_id | product | variant | revision | channel | market | price_type | currency | observed_minor | observed_utc | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | | |

### Results
| key | state | expected_minor | observed_minor | difference_minor | evidence_refs |
|---|---|---|---|---|---|
| | | | | | |

## Verification gate
- [ ] 1. Synthetic product/variant/revision/channel/market/price_type/currency exact key, price_type base or sale, explicit currency three-letter alias; nonnegative integer minor units including zero. No FX/discount/tax/fees, pricing recommendation, scraping or listing action. UTC/offset time expected<=observed<=cutoff.
- [ ] 2. Unique expected key/admin/ref and expected time; known key missing admin retained held, missing logical alias partial separate, wholly null ignored. Duplicate key/ID/ref held.
- [ ] 3. Unique observation admin/ref, snapshot record type, exact key including currency and price_type, explicit amount/time. Duplicate/reused evidence, wrong revision/basis/currency, missing fields, unknown type, stale/future time held. Unmatched extra separate. Explicit zero comparable, null missing; do not infer absent sale price or conversion.
- [ ] 4. Compare only complete exact comparable pair; difference observed−expected signed minor units, matched if zero else difference_recorded. Held observed/difference null, known expected amount retained. Report unique required denominator and assessed/matched count, no pooling currency or setting prices.

**Unknowns / next evidence required:**
- 

## Linked notes
- [[Templates/Reconciliation Review|Reconciliation Review]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Home]]
