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

## Corrective review-gate release

Each Tracker now has an explicit **Review status** column and Dashboard **Held rows** and **Valid rows** KPIs. The status distinguishes an entirely empty input row from a populated missing or invalid record. Derived numeric cells stay blank on held rows; all summary and category chart totals use the same validated record population. These are reviewed user-entered records rather than independently verified real-world transactions. The counts refer to Tracker rows, not unique people or outside records.

- Cash ledger: transaction date, direction, category and nonnegative amount required; description optional. Separate undated or invalid entries remain visible as held, not included in net cash.
- Profitability: project and listed category, revenue, direct cost, actual hours and labor rate required; estimated hours optional context. Zero revenue is a recorded value with undefined margin, not a zero percent margin.
- Invoice follow-up: invoice reference is a unique trimmed text alias, client alias required, dates valid and ordered, issued by editable report date, nonnegative invoiced/received amounts. Excess receipt held rather than clamped to a paid invoice. Actual receipt dates are not modeled; use a manually supplied as-of snapshot. No payment/reminder action.
- Weekly time and habit: valid date/category, unique date-category key, numeric plan/actual values; habit targets 1–7 integer days and completed 0–7 integer days. Explicit zero is valid except target; dates need not be inferred from adjacent rows.
- Resolutions: positive target, nonnegative completion, declared category and target date, with capped progress. No evidence means no calculated progress.
- Subscriptions: valid label, category, cycle, nonnegative charge and renewal date. No subscription cancellation, payment or reminder action.

Changing category options requires matching edits to formula validation, dropdown and chart breakdown. These templates use a single user-chosen currency where applicable. Empty average/ratio denominators remain undefined (blank); no matching category in the habit or resolution average chart is represented as a missing point in its serialized chart cache. Sum/count chart categories may correctly show zero verified total even when held items exist; refer to Held rows before reliance. Explicit zero is not a blank. The fixed 200-row allocation is unchanged. Formula gates complement dropdown validation, including pasted inputs that bypass dropdowns. Rebuild all seven sources, rerun verify_sheets.py, and if available run verify_review_recalc.py; that runner modifies only temporary synthetic copies, discards formula caches, and records actual results separately in review-recalc.json. --extended adds separately documented mutations; an unexecuted scenario is only a test specification, not engine proof. Native Google Sheets behavior is not implied by Calc tests.

The reset ZIP elsewhere in the factory bundles three affected sources; rebuild that pack from the revised resolution, habit and time-budget spreadsheets before distribution.

All seven revised source workbooks passed actual native Sheets baseline, missing-input and explicit zero mutations with restoration; four also passed combined missing-ID plus partial-row and required-input cases. [Native QA evidence](NATIVE-REPAIR-QA.md); visual proof is separate. Calc timed out, not counted as successful.

[Corrected dashboard previews](previews/) (local source layout; proof details in [NATIVE-REPAIR-QA.md](NATIVE-REPAIR-QA.md)).
