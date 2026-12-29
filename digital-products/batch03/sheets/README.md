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

## Corrective review: eligible subset and held evidence (29 Dec 2026)

The corrected seven workbooks preserve original fictional inputs, colors, charts, formulas' intended business meanings and workflow-family IDs. They add explicit row-level input review and held counts: a populated row with missing reference, invalid/missing input or duplicate logical key is held; a wholly empty row is blank. Numeric zero is valid where allowed, not equivalent to empty. The original baseline primary three KPIs are unchanged for all seven. All eligible summaries and comparisons now use the same eligible population. A missing administrative plan/shift/offer alias is held even if role/month, date/block or offer/tier is known; the row is visible rather than a fabricated eligible record. Labels are required by these templates.

| Correction | Independent synthetic mutation expectation (restore original input afterward) |
|---|---|
| Event capacity | Clear A9: Dashboard C6:C10 becomes 98,0,27,1,1; held L9 observed gap −2 (not an eligible session); Talk chart 0/0. Clear G9 instead: same eligible values, held observed over-capacity 0 because no complete observed count. Do not interpret as safe. |
| Resource forecast | Clear A7 or D7: eligible capacity/demand/shortage 468/445/20; held rows 1, separately recorded held demand 300. Development chart 180/200. Explicit FTE zero is valid and gives eligible shortage 320. |
| Returns/refunds | Clear A7: eligible approved/refunded/positive outstanding 55/60/0, 1 held, eligible excess 5, held positive observed gap 30, held excess 0. Clear A8 instead: eligible 80/50/30, 1 held, eligible excess 0, held excess 5. Signed difference is not silently clamped. |
| Volunteer | Clear A6: eligible required/confirmed/unfilled 9/8/2; 1 held, observed held shortage 2. Welcome chart 4/5. Confirmed zero is valid and increases eligible shortage to 8. |
| Maintenance interval | Clear A7: eligible overdue/due 7/upcoming 0/2/2, held 1, observed held overdue 1 (I7 = −11 days); chart shows Held separate from eligible overdue. Blank/zero interval invalid. |
| Bundle scenarios | Clear A7: 3 eligible alternatives, highest projected 160, largest discount 25%, 1 held. Pro chart blank, not zero. Explicit assumed quantity zero gives true projected contribution zero. |
| Wholesale tiers | Clear A6: 3 eligible tiers, min unit cost 2215/300, smallest outlay 810, 1 held. Tier A chart blank rather than falsely cheaper zero. Explicit quote unit price zero is valid. |

Static verification independently checks all cached sample formula results, KPI values, tracker blank rows, formula token structure, chart source cells and actual chart numeric caches, ZIP integrity and validation. The companion `verify_repair_mutations.py` prepares synthetic copies and verifies explicitly authored expected values against independently recalculated copies if supplied (does not calculate by itself):

```sh
python verify_sheets.py
python verify_repair_mutations.py --prepare-dir /tmp/b03-qa --case event-id
# Recalculate the copy using a spreadsheet engine, saving to a separate directory.
python verify_repair_mutations.py --recalculated-dir /tmp/b03-recalculated --case event-id
```

No actual refund, payment, maintenance instruction, staffing assignment, safety validation or other external action. The mutation predictions are local arithmetic expectations, not proof of native/engine execution until separately verified.
[Corrected dashboard previews](previews/) and [native calculation QA](NATIVE-QA.md).
