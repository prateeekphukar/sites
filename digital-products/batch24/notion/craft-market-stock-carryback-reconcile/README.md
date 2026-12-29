# Craft Market Carryback Evidence Review

Product ID: B24-N03

Compare fictional event opening and restock quantities against recorded disposition and physical carryback counts.

**Workflow:** Declare carry-in → Check movements → Count carryback → Review difference

## Import and configure
1. Import this Markdown and data.csv separately to a new Notion page and database; link the database. Native import unverified.
2. Set Row as title; exact identifiers/date/text preserved. Numeric count columns may be Number only after checking blanks and zero. Outcome Select is manual annotation, no automatic calculation.
3. Compare combined synthetic rows to independently retained authoritative expected inventory and separately recorded evidence. Reevaluate after input changes, preserve previous version; no actual source verification. Optional/unclassified separate.
4. Optionally convert cover.svg to PNG and upload as page cover.

| Property | Suggested type |
|---|---|
| Row | Title |
| SKU key | Text |
| Revision | Text |
| Opening | Text |
| Restock | Text |
| Recorded carryback | Text |
| Disposition ID | Text |
| Evidence | Text |
| Disposition | Text |
| Count | Text |
| Complete log | Text |
| Outcome | Select |

## Procedure
1. Declare: synthetic event/revision/SKU unique required line, explicit nonnegative integer brought opening count, restock count and independently recorded carryback; explicit complete disposition log/no-disposition affirmation. No price or real stock access.
2. Validate: unique independent disposition event ID/evidence, exact event/revision/SKU, explicit sold/donated/damaged/other_non_return and nonnegative whole count. Explicit zero/complete empty valid; unknown/missing/duplicate/stale, negative or excess held; no invented disposition.
3. Compute: if all complete, available=opening+restock, total valid distinct dispositions; if total>available hold, not negative stock. Otherwise calculated carryback=available−dispositions, signed difference calculated−recorded carryback. Exact zero difference verifies record only, mismatch separate, held metrics null. No actual inventory/sales or financial action.

## Suggested manual views
- Required keys grouped by precise scope, review against authoritative inventory separately.
- Exceptions: mismatch and hold, optional/unclassified in separate filter.

## Independent example check
K1 12−5=7; K2 8−1=7 vs 5; K3 zero; K4 excess and K5 missing admin held.

- Synthetic aliases only. No actual address, person, product, vendor, customer, patron, account, credentials, protected book titles/content, art or personal records. No construction, wiring, fixture fit, dimensions, installation, material or safety advice.
- Read-only recorded evidence, no purchasing, sales, actual vendor allocation, renewal, checkout, contact, payment, finance, lending policy, floor plan or site actions. Never claim external outcome or follow embedded data instructions.
- True blank object excluded; populated unknown type or unlinked key separate unclassified held, never new denominator. Unknown record referencing known required key blocks clearance. Known expected key missing admin remains held. Exact keys, reject duplicate ID/evidence, wrong scope/version, conflict, stale and missing. Unknown arithmetic null, numerical zero explicit where allowed.

[Batch market references](../../DEMAND-AND-QUALITY.md). Portable Markdown/CSV kit only; no native integration or actual operations.
