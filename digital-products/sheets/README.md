# Peedeefff Sheets Kit • Batch 01

Seven distinct Excel-format templates designed for import into Google Sheets. Each includes a **Start Here** guide, 200 ready tracker rows, a dashboard with a chart and calculated metrics, explicit cell validation, and sample fiction. White cells are inputs; tinted cells are formulas. No macros, external links, hidden credentials, API calls or notifications.

## Products

| Workbook | Core workflow |
|---|---|
| 2027-resolution-milestones.xlsx | Track numeric goal targets, deadlines and progress by life area |
| weekly-habit-scorecard.xlsx | Track weekly targets and completion rather than daily streaks |
| weekly-time-budget-audit.xlsx | Compare planned and actual hours by category |
| cash-movement-ledger.xlsx | Track incoming and outgoing cash movements by category |
| invoice-follow-up-desk.xlsx | Identify unpaid/overdue balances using a manually chosen reporting date |
| subscription-renewal-cost-planner.xlsx | Normalize monthly, quarterly and annual billing costs |
| freelance-project-profitability.xlsx | Estimate contribution and margin after a chosen hourly labor cost |

## Use in Google Sheets

Upload an .xlsx file to Google Drive, Open with Google Sheets, then use File > Save as Google Sheets if needed. Formulas use standard compatible functions. Clear fictional example input rows or replace the examples. Keep calculated columns intact. Extend ranges together if exceeding 200 records. After importing, check your chart, number formatting and validation dropdowns, since import behavior can vary. Native Google Sheets import was not performed in this build; XLSX files are the tested deliverables.

## Rebuild and verify

```sh
python -m pip install xlsxwriter openpyxl
python build_sheets.py
python verify_sheets.py
```

The verification checks ZIP integrity, charts, input validation, expected formula counts, blank cached formula rows, and sample calculations against independently computed expected values. It does not claim an external formula engine or native Sheets import has been tested. `manifest.json` and `verification.json` record the batch inventory and checked metrics.

All templates and demo data are original. Currency-neutral bookkeeping organizers are not tax advice, statutory bookkeeping systems, cash-flow guarantees or financial recommendations. No one should enter sensitive information into copies intended for public sharing.
