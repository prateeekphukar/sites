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

Upload XLSX to Drive, open with Google Sheets, and save in native format if desired. Remove or replace fictional data in the white input cells; preserve teal formula cells. Inspect chart, number-format, conditional-format and data-validation behavior following import. Native Google Sheets import and selected synthetic recalculation checks were independently verified for repair v2; see [NATIVE-REPAIR-QA.md](NATIVE-REPAIR-QA.md). Native visual fidelity is unverified. Standard spreadsheet formulas and fictional cached values are used.

## Reproducibility checks

```sh
python -m pip install xlsxwriter openpyxl
python build_sheets.py
python verify_sheets.py
```

Verification checks workbook packaging, chart titles, validations and conditional formatting objects, expected formula counts, unused row blanks, and computed demo row cells plus KPI expectations. The test compares cached outputs against independently computed sample values, not a full spreadsheet calculation engine. README and manifest identify each family.

No external APIs, tracked visitor data, messages, service probes, accessibility compliance claims, actual accounting figures, or live business actions are included. All numerical assumptions and examples are fictional; organizers are not financial, tax, legal, contractual, safety, or accessibility-compliance advice.

## Legacy review repair v2

All seven workbooks preserve the original fictional samples and dashboard charts.
Every populated input row now receives an assessed status, **Held** for a known
key with incomplete, invalid or duplicate evidence, or **Unlinked** for a missing
logical key. The latter two are excluded from all assessed numeric comparisons
and separately counted in Dashboard C9:C10; their original inputs remain in the
Tracker for investigation. A duplicate key holds all matching rows (exact,
case-insensitive spreadsheet text equality; no wildcard expansion; spaces in a
nonempty alias are significant). Category labels must be in the listed options.
No measured amount/average/rate is inferred from a blank; an undefined numeric
metric is blank. Count metrics may legitimately be zero assessed records;
zero-rate metrics require a positive denominator. Category count charts show
assessed counts, including 0 when none assessed, not claims about unresolved
rows. Numeric chart categories without observations are blank.

Formula guards reject missing, negative, fractional count, over-limit, invalid
date/status and chronology inputs even when pasted past validation. Distinct
cohort keys use period+source/channel; other workbooks use unique record aliases.
Existing valid queued publication items remain outside completed-cycle averages.
Review held rows before treating assessed totals as complete; no financial,
accessibility or other real-world assurance is conferred.

`mutation_expectations.py /tmp/b04-engine-input` prepares 32 separate copies and
independently specified expected cells. This script does not run a spreadsheet
engine or verify formula execution. The included `verification.json` describes cached sample/structure checks only.
Separate live native Google Sheets conversion and mutation evidence is documented
in [NATIVE-REPAIR-QA.md](NATIVE-REPAIR-QA.md); native visual rendering remains
unverified.

[Corrected dashboard previews](previews/) (local source layout; proof details in [NATIVE-REPAIR-QA.md](NATIVE-REPAIR-QA.md)).
