# Product Launch Readiness Gate

Catch missing product assets, QA and fulfillment steps before offering a product for sale.

**Workflow:** Package → Test → Approve → Release

## Import & configure

1. Import this Markdown page into Notion. Import `data.csv` separately as a database.
2. Link or move that database under the page; the CSV does not create views, formulas or automation.
3. Edit property types to match the table below. First column is the title. Delete or replace the fictional examples.
4. Optionally convert the provided original `cover.svg` to PNG and set it as the page cover.

| Property | Suggested Notion type |
|---|---|
| Launch gate | Title |
| Product alias | Text |
| Gate area | Select |
| Acceptance check | Text |
| Owner role | Select |
| Due date | Date |
| Result | Select |
| Evidence ref | Text |
| Blocking | Select |
| Resolution | Text |

## Workflow

1. Create gates for packaging, licensing, instructions, functionality, listing claims, price, checkout/receipt, fulfillment, accessibility and support.
2. Define one observable acceptance check per gate. Use Passed, Failed, Not tested or Not applicable.
3. Record evidence only after inspecting a result. Mark Not applicable with a reason; never call an untested production payment successful.
4. Review all blocking gates. Release only after every applicable blocker has evidence-backed Passed and release has appropriate authorization.

## Suggested views

- Gate board — group by Result.
- Launch blockers — filter Blocking = Yes and Result not Passed or Not applicable.

## Example quality check

The fictional Study Kit is not release-ready: checkout is not tested.

## Data and workflow boundaries

Do not store payment credentials or actual customer order data. This planner does not charge, publish or process orders.

This kit is a portable Markdown + CSV + SVG source package. It is not a live Notion database or an integration.
