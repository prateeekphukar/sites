# Peedeefff Sheets Kit • Batch 04

Seven original spreadsheet-specific workflows, with high-contrast navy/teal design, large dashboard KPI cards, contextual chart titles, percentage formatting/axes where appropriate, status and variance highlights, explicit input validations, 200 preallocated tracker rows, and fictional examples.

| Workbook | Practical outcome |
|---|---|
| lead-to-sale-funnel-conversion.xlsx | Weighted lead-to-win conversion; compare qualification, proposal, and win stages |
| event-expense-forecast-variance.xlsx | Forecast final line-item expenses vs approved event budgets |
| subscription-cohort-retention.xlsx | Weighted M1/M2/M3 strict retained-cohort ratios by acquisition source |
| recurring-service-sla-performance.xlsx | Measured service target pass rates and breach minutes |
| equipment-downtime-impact-estimator.xlsx | Estimated downtime losses and incremental recovery expenses |
| accessibility-qa-severity-closure-metrics.xlsx | Open and retested closure counts by severity, with dated issue ages |
| content-publication-cycle-time-analysis.xlsx | Production days vs post-ready waiting days for completed content |

These are different analytical workflow families from renewal-cost tracking, cash ledger, routine maintenance scheduling, UTM performance logs, and earlier opportunity trackers. Other formats representing the same workflow should not be counted as another unique family.

## Import and use

Upload XLSX to Drive, open with Google Sheets, and save in native format if desired. Remove or replace fictional data in the white input cells; preserve teal formula cells. Inspect chart, number-format, conditional-format and data-validation behavior following import. Native Google Sheets import and spreadsheet-engine recalculation have not been independently verified. Standard spreadsheet formulas and fictional cached values are used.

## Reproducibility checks

```sh
python -m pip install xlsxwriter openpyxl
python build_sheets.py
python verify_sheets.py
```

Verification checks workbook packaging, chart titles, validations and conditional formatting objects, expected formula counts, unused row blanks, and computed demo row cells plus KPI expectations. The test compares cached outputs against independently computed sample values, not a full spreadsheet calculation engine. README and manifest identify each family.

No external APIs, tracked visitor data, messages, service probes, accessibility compliance claims, actual accounting figures, or live business actions are included. All numerical assumptions and examples are fictional; organizers are not financial, tax, legal, contractual, safety, or accessibility-compliance advice.
