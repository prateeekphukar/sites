# Peedeefff Sheets Kit • Batch 02

Seven original seller and agency operations templates. Each is an XLSX workbook with a Start Here guide, 200 preallocated tracker rows, formula-driven dashboard and chart, validations, and fictional examples.

| Workbook | Distinct use case |
|---|---|
| inventory-value-restock-planner.xlsx | Estimate carrying value and lead-time reorder requirements |
| order-fulfilment-backlog.xlsx | Identify partial dispatches and overdue fulfilment |
| break-even-units-scenario-lab.xlsx | Compare minimum whole units needed to cover fixed costs |
| payment-fee-scenario-estimator.xlsx | Apply user-entered percentage and fixed transaction fees |
| stocktake-variance-register.xlsx | Reconcile counted inventory and system balances |
| purchase-order-receiving-reconciliation.xlsx | Reconcile accepted/rejected receipts against PO lines |
| campaign-utm-performance-log.xlsx | Compare manually recorded aggregated campaign metrics |

## Use in Google Sheets

Upload an XLSX file to Google Drive, Open with Google Sheets, then save it as a Google Sheets spreadsheet if desired. Replace fictional sample inputs in white cells and preserve calculated cells. After conversion inspect chart, formula, validation and conditional-format rendering; the native conversion is not independently verified. All amounts are currency-neutral, so use one currency throughout the same workbook.

## Build and checks

```sh
python -m pip install xlsxwriter openpyxl
python build_sheets.py
python verify_sheets.py
```

Checks cover ZIP integrity, charts, validation objects, formula counts and blank formula caches, 21 KPI values, and specific demo formula-cell values against independently computed expectations. They do not claim Excel/LibreOffice/Google Sheets formula-engine recalculation. The workbooks use standard formulas and include cached fictional demo results so that charts have data on opening.

Inventory planning, stocktake reconciliation, PO receiving reconciliation and fulfilment are different manual workflows; no workbook alters stock, issues orders, processes payments, sends reminders or connects to external APIs. The fee estimator is a neutral calculator for entered assumptions, not a rate quote or provider endorsement. The campaign log handles aggregate data only. These organizers are not regulated financial, accounting, tax or legal advice.
