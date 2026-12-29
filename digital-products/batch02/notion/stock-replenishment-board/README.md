# Stock Replenishment Board

Flag simple quantity-based replenishment needs without accounting or pricing.

**Workflow:** Count → Compare → Plan → Recount

## Import & configure

1. Import this Markdown page into Notion. Import `data.csv` separately as a database.
2. Link or move that database under the page; the CSV does not create views, formulas or automation.
3. Edit property types to match the table below. First column is the title. Delete or replace the fictional examples.
4. Optionally convert the provided original `cover.svg` to PNG and set it as the page cover.

| Property | Suggested Notion type |
|---|---|
| Stock item | Title |
| Location | Text |
| Unit | Select |
| Counted quantity | Number |
| Reserved quantity | Number |
| Available quantity | Number |
| Reorder trigger | Number |
| Target quantity | Number |
| Suggested reorder | Number |
| Count date | Date |
| Action | Select |

## Workflow

1. Count physical stock and record the unit. Reserved stock is unavailable for new use.
2. Calculate Available = Counted − Reserved (investigate negative values). Do not treat incoming stock as already available.
3. If Available < Reorder trigger, suggest max(0, Target − Available); otherwise suggest 0. Validate Target ≥ Reorder trigger.
4. Review existing orders, lead times and supplier quantities before deciding any purchase. Record Action and recount later.

## Suggested views

- Reorder queue — filter Action = Review reorder.
- Stock check — group by Location and sort Count date.

## Example quality check

Paper sleeves: 18 − 5 = 13 available, below trigger 15, so 40 − 13 = 27 suggested. Display labels: 55 ≥ 20, so 0 suggested.

## Data and workflow boundaries

Quantity-only planning, no costs, financial statements, suppliers’ private terms or automatic purchasing. CSV imports numbers; suggested reorder is manual unless you add a formula yourself.

This kit is a portable Markdown + CSV + SVG source package. It is not a live Notion database or an integration.
