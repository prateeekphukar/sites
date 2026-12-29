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

Upload an XLSX file to Google Drive, Open with Google Sheets, then save it as a Google Sheets spreadsheet if desired. Replace fictional sample inputs in white cells and preserve calculated cells. After conversion inspect chart, formula, validation and conditional-format rendering; the revised sources passed targeted independent native conversion and recalculation checks; see the QA note below. Native visual rendering was not verified. All amounts are currency-neutral, so use one currency throughout the same workbook.

## Build and checks

```sh
python -m pip install xlsxwriter openpyxl
python build_sheets.py
python verify_sheets.py
```

Checks cover ZIP integrity, charts, validation objects, formula counts and blank formula caches, 21 KPI values, and specific demo formula-cell values against independently computed expectations. They do not claim Excel/LibreOffice/Google Sheets formula-engine recalculation. The workbooks use standard formulas and include cached fictional demo results so that charts have data on opening.

Inventory planning, stocktake reconciliation, PO receiving reconciliation and fulfilment are different manual workflows; no workbook alters stock, issues orders, processes payments, sends reminders or connects to external APIs. The fee estimator is a neutral calculator for entered assumptions, not a rate quote or provider endorsement. The campaign log handles aggregate data only. These organizers are not regulated financial, accounting, tax or legal advice.

## Revised eligible-input controls (29 Dec 2026)

All seven workbooks now contain an **Input review** column and dashboard Held input rows KPI (C9). Populated missing administrative/logical aliases, duplicate case-insensitive aliases, unknown categories, invalid or missing numeric inputs and invalid dates are held; fully empty inputs remain blank, and numeric zero is explicit. Enter aliases without surrounding or repeated whitespace. The original data-entry columns remain unchanged; calculated columns and dashboards use the same eligible scope. Review raw input values in Tracker rather than treating held rows as cleared or actionable.

The payment scenario gross, estimated fees and net now use the same eligible records and a single comparable currency. Do not combine incompatible hypothetical alternatives. The purchase order reconciliation excludes a fully held excess-receipt line (raw observed quantities/value remain in the input, not claims of acceptance or payment). The original excess example therefore changes the eligible accepted-at-PO-cost baseline from 224 to 164, and shows one held input row. Order backlog holds overdispatch instead of masking it behind zero open units. Break-even chart uses a true gap for the no-finite-break-even case in its original XLSX cache, with blank numeric breakdown rather than zero; distinct zero-fixed-cost scenario still calculates zero. Actual post-edit chart rendering depends on spreadsheet engine. Campaign ratios use the same eligible scope and report undefined denominators as blank (including zero spend); conversion counts may exceed clicks as documented. Inventory and stocktake hold incomplete SKU records rather than creating an actionable reorder or inferred physical count.

### Independent repair regression

The static verifier checks all original sample values as applicable, 28 dashboard KPIs, revised cached input statuses, chart breakdown cells and embedded chart cache values, packaging, balanced formula syntax, and optional blank rows. It does not calculate formulas. The independent mutation runner specifies eight cases per workbook (56 cases), including admin/key absence, missing number, invalid number, unknown category, duplicate alias, explicit zero, and populated partial vs wholly empty. For precise expected outcomes, run:

```sh
python verify_repair_mutations.py --slug payment-fee-scenario-estimator
python verify_repair_mutations.py --prepare-dir /tmp/repair-mutations --slug payment-fee-scenario-estimator
# Recalculate the synthetic copies in an authorized spreadsheet engine and save to another directory.
python verify_repair_mutations.py --converted-dir /tmp/recalculated-mutations --slug payment-fee-scenario-estimator
```

Actual native spreadsheet mutation recalculation of all seven exact revised sources passed the targeted baseline, missing-alias + partial-row, explicit-zero and restoration cases; the three priority workbooks additionally passed missing-number cases. See [NATIVE-REPAIR-QA.md](NATIVE-REPAIR-QA.md) for exact source hashes and readbacks. Not all 56 proposed cases were executed natively; native visuals remain unverified. No source workbook changes are made by the mutation runner.

[Corrected dashboard previews](previews/) (local source layout; proof details in [NATIVE-REPAIR-QA.md](NATIVE-REPAIR-QA.md)).
