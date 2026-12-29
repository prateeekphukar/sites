# Delivery Exception Resolution Desk

Track dispatch exceptions and owner-assigned next checks until the actual carrier outcome is verified.

**Workflow:** Flag → Investigate → Resolve → Verify

## Import & configure

1. Import this Markdown page into Notion, then import `data.csv` separately as a database.
2. Link the database from this page. CSV import does not create formulas, views or automation.
3. Convert fields to the property types listed below. First column is the title. Replace the two fictional example records.
4. Optionally export the provided original `cover.svg` as PNG and apply as a cover.

| Property | Suggested Notion type |
|---|---|
| Exception ID | Title |
| Order alias | Text |
| Carrier alias | Text |
| Exception type | Select |
| Flagged date | Date |
| Last carrier status | Text |
| Evidence reference | Text |
| Assigned role | Select |
| Next check date | Date |
| Proposed action | Text |
| State | Select |

## Workflow

1. Create an exception only from an actual order or carrier discrepancy, using order and carrier aliases.
2. Record the latest verifiable carrier status and date; investigate without promising a delivery ETA that was not confirmed.
3. Assign a responsible role and a review date. Any customer contact, reroute, reshipment or claim must occur through the agreed channel and authorized workflow.
4. Close only when the actual delivery or other agreed resolution is confirmed by evidence.

## Suggested views

- Open exceptions — filter State not Resolved, sort Next check date ascending.
- Carrier grouping — group Carrier alias for recurring issue analysis.

## Example quality check

SHIP-DEMO-01 remains investigating; SHIP-DEMO-02 illustrates a fictional verified delivery.

## Data and workflow boundaries

No names, full tracking numbers, actual addresses or customer messages. No tracking requests or messages are sent by the template.

Portable Markdown + CSV + SVG package, not a live Notion database or external integration.
