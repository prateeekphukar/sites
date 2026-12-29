# Peedeefff Sheets Kit • Batch 03

Seven original operational spreadsheet templates. Each includes a Start Here guide, 200 preallocated tracker rows, standard spreadsheet formulas, a styled chart dashboard, input validation, and fictional examples.

| Workbook | Spreadsheet workflow and family |
|---|---|
| wholesale-quantity-tier-landed-cost.xlsx | Compare alternative wholesale quantity discounts and landed cost, distinct from general vendor quote tracking |
| returns-refunds-reconciliation.xlsx | Calculate approved vs actual refunds and outstanding/overpaid differences; may be the same family as a Notion returns workflow |
| event-session-capacity-check-in.xlsx | Aggregate live session headcounts, seats and capacity gaps; may be a format variant of a workshop/check-in template |
| recurring-maintenance-interval-register.xlsx | Calculate routine maintenance due dates from a manually set interval |
| volunteer-shift-coverage-planner.xlsx | Aggregate staffing coverage and unfilled role/time slots |
| digital-product-bundle-discount-scenarios.xlsx | Compare bundle discount percentages and hypothetical contribution; distinct from break-even units and payment-fee workflows |
| monthly-project-resource-capacity-forecast.xlsx | Forecast role/month staffing capacity, future demand and shortages; distinct from personal time auditing and project profitability |

A workflow family may also have a separate Notion or Obsidian format; count these as distinct format deliverables, not additional unique workflow families.

## Use in Google Sheets

Upload an XLSX to Google Drive, choose Open with Google Sheets, and save as a Google Sheets spreadsheet if desired. Replace fictional inputs and preserve tinted formula cells. Inspect formula, chart and validation import behavior. Native import and formula-engine recalculation were not independently verified; these are tested XLSX deliverables.

## Rebuild and validate

```sh
python -m pip install xlsxwriter openpyxl
python build_sheets.py
python verify_sheets.py
```

Verification checks workbook integrity, chart and validation objects, formula row counts, unused-row cached blanks, calculated demo cells and independently expected KPI values. It does not claim native Google Sheets or external spreadsheet-engine calculation. All examples and costs are imaginary. No appointments/refunds/payments/orders/reminders are triggered. No tracking or external services are connected. Aggregate event and volunteer workbooks contain no individual personal data; operation and financial calculators are for general planning, not safety, accounting, tax or legal advice.
