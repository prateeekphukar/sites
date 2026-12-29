# Peedeefff Sheets Kit • Batch 05

Six original analytical templates with navy/teal styling, large KPI cards, contextual charts, status/variance conditional highlights, input validation, 200 preallocated tracker rows, and fictional examples.

| Workbook | Workflow family and outcome |
|---|---|
| supplier-on-time-quality-scorecard.xlsx | Supplier performance scorecard: weighted delivery and inspected-unit acceptance |
| purchase-request-threshold-review.xlsx | Manual purchase threshold and approval evidence review |
| sop-competency-signoff-evidence-matrix.xlsx | SOP competency evidence: demonstrated observations vs manually verified sign-off |
| packaging-fit-unit-cost-comparison.xlsx | Packaging fit/material comparison with axis-aligned dimensional rotations |
| stock-ageing-inactive-inventory-review.xlsx | Receipt age/last movement analytics and carrying-value review |
| recurring-contract-renewal-decision-dashboard.xlsx | Notice deadline, manual agreement decision and proposed annual cost scenarios |

These calculation-first deliverables are distinct from incoming-order reconciliation, lead-time restock, physical stocktake, subscription cohort retention, renewal-cost log, and earlier spreadsheet workflows. Any Notion/Obsidian template representing the same family is a format variant; do not count it as another unique workflow family. The manifest lists workflow family keys for deduplication.

## Import and use

Upload XLSX to Drive, open with Google Sheets, then save as Google Sheets if desired. Remove or replace fictional data in the white input cells and preserve tinted formulas. After conversion verify formulas, number formats, chart titles, conditional formatting and validation. Native Google Sheets import or independent formula-engine recalculation has not been verified; tested files are XLSX.

## Build and validate

```sh
python -m pip install xlsxwriter openpyxl
python build_sheets.py
python verify_sheets.py
```

The verifier inspects workbook/chart/conditional-format structure, validation objects, formula row counts and cached demo outputs against independent expected values. It does not claim a full calculation engine evaluation or external platform import.

No purchase order, approval, notice, supplier rating, employee assessment, safety determination, stock write-off or financial decision is made automatically. All figures and names are fictional. Use actual authorized records and human processes. This kit provides general organization and scenario calculation, not regulated financial, tax, accounting, occupational, safety, legal, procurement or HR advice.
