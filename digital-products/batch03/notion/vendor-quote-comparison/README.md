# Vendor Quote Comparison

Compare supplier offers on equivalent specifications and landed cost before a manual purchase decision.

**Workflow:** Define → Compare → Verify → Decide

## Import & configure

1. Import this Markdown page into Notion, then import `data.csv` separately as a database.
2. Link the database from this page. CSV import does not create formulas, views or automation.
3. Convert fields to the property types listed below. First column is the title. Replace the two fictional example records.
4. Optionally export the provided original `cover.svg` as PNG and apply as a cover.

| Property | Suggested Notion type |
|---|---|
| Quote reference | Title |
| Vendor alias | Text |
| Specification | Text |
| Quantity | Number |
| Currency | Select |
| Unit price | Number |
| Freight | Number |
| Mandatory fees | Number |
| Total landed quote | Number |
| Lead time days | Number |
| Valid until | Date |
| Status | Select |

## Workflow

1. Define one exact specification, quantity, currency and delivery destination. Group only comparable quotes.
2. Calculate landed quote = quantity × unit price + freight + separately stated mandatory fees; confirm whether taxes are included to avoid double-counting.
3. Check expiry, lead time, minimum quantities, quality terms and independent references. Never treat a cheap quote as verified or accepted.
4. Record a decision according to approved authority; this template cannot issue a purchase order, place a payment or contact a vendor.

## Suggested views

- Comparison table — filter matching Specification and Currency, sort Total landed quote ascending.
- Expiry check — filter Status Review and sort Valid until.

## Example quality check

A: 100 × 12 + 100 = INR 1,300; B: 100 × 11 + 250 = INR 1,350. A is INR 50 lower under the stated comparable assumptions, but B has shorter quoted lead time.

## Data and workflow boundaries

Use reference IDs and aliases; keep vendor contracts, private banking information and pricing negotiations in the authorized system.

Portable Markdown + CSV + SVG package, not a live Notion database or external integration.
