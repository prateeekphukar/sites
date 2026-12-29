# Product Batch Traceability Register

Reconcile physical quantities by lot and establish a clear hold/release trail for non-regulated products.

**Workflow:** Receive → Count → Inspect → Trace

## Import & configure

1. Import this Markdown page into Notion, then import `data.csv` separately as a database.
2. Link the database from this page. CSV import does not create formulas, views or automation.
3. Convert fields to the property types listed below. First column is the title. Replace the two fictional example records.
4. Optionally export the provided original `cover.svg` as PNG and apply as a cover.

| Property | Suggested Notion type |
|---|---|
| Lot reference | Title |
| Product code | Text |
| Supplier lot alias | Text |
| Received date | Date |
| Received units | Number |
| Released units | Number |
| Held units | Number |
| Dispatched units | Number |
| Remaining released | Number |
| Inspection evidence | Text |
| State | Select |

## Workflow

1. Create one row per physical lot and use a stable reference. Maintain supplier/source references only where authorized.
2. Reconcile received = released + held. If inspection is uncertain or there is a discrepancy, preserve a hold until the accountable role resolves it.
3. Calculate remaining released = released − dispatched; ensure quantities are nonnegative and dispatched ≤ released. Record inspection evidence and state.
4. Keep any dispatch or incident detail in the controlled inventory system. Do not treat this template as a regulated compliance or recall solution.

## Suggested views

- Hold queue — filter Held units greater than zero or State not Released.
- Trace table — sort Received date and group Product code.

## Example quality check

LOT 1: 90 + 10 = 100 received, and 90 − 30 = 60 released remaining. LOT 2: 75 + 0 = 75, and 75 − 20 = 55 remaining.

## Data and workflow boundaries

For ordinary non-regulated physical goods only; no personal information, confidential suppliers or safety-critical certification claims.

Portable Markdown + CSV + SVG package, not a live Notion database or external integration.
