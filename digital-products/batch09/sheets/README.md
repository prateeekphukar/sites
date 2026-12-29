# Peedeefff Sheets Kit • Batch 09

Six original household and shared-resource evidence dashboards, with navy/teal high-contrast KPI cards, workflow-relevant formula-driven charts, validation rules, conditional status highlighting, and 200 preallocated rows. Every example and reference is fictional. These are manual review workbooks, not moving-service, shopping, rental, calendar, inspection or billing software.

| Workbook | Independent workflow |
|---|---|
| move-box-arrival-manifest-reconcile.xlsx | Union of dispatched and arrival box IDs. Distinguish matched, observed missing, wrong destination and unexpected arrival; duplicate IDs, absent evidence and unknown facts stay held. |
| move-item-condition-evidence-pair.xlsx | Distinct dated before/after condition evidence references matched by item; incomplete, unknown, duplicate and reused evidence held; changes are recorded observations, not responsibility or claims. |
| shared-home-essentials-assignment-conflict.xlsx | Separate personal records from shared setup commitments. Flag competing current owners, inconsistent item facts, missing owners/evidence and quantity mismatch. Split ownership is deliberately held rather than assumed valid. |
| shared-gear-loan-capacity-check.xlsx | Quantity-aware confirmed overlap at every start using half-open UTC intervals and repeated consistent usable stock per pool, including zero stock. The chart compares maximum simultaneous units to usable stock; an unresolved input or stock conflict holds the pool. |
| gear-return-inspection-clearance.xlsx | Component-level expected vs returned counts, explicit recorded condition, unique return and inspection evidence lines; duplicate loan/component, missing/damaged/uninspected/duplicate evidence held. All entered components must be documented for loan review; not equipment certification or proof of manifest completeness. |
| utility-meter-reading-discrepancy.xlsx | Actual start/end readings compared with reported interval usage only for matching meter, unit and dates; validates tolerance, duplicate interval/line evidence, reset/rollover, estimate and conflicting reused boundary evidence. No tariff or bill calculation. |

Each manifest family key identifies the same practical workflow in other file formats, not an additional globally unique workflow. 

## Quick start

Upload the XLSX to Google Drive and choose Open with Google Sheets (or use a recent Excel version). Clear all fictional examples and replace WHITE input cells with relevant aliases and recorded facts. Preserve SEAFOAM calculations, including formulas in all 200 preallocated rows. The chart and dashboard summarize that fixed range. To extend, extend all referenced ranges, filter, validation and formulas together. Verify formulas, charts, validation and conditional rules after conversion. For an unknown unentered source record, enter a row with a supplied stable review ID and an unknown state; blank IDs with provided inputs now explicitly flag missing record ID. Pasted values may bypass spreadsheet validation. Invalid/missing grouping values may be visible in overall held counts without a chart category.

## Key input and metric distinctions

- Evidence references are local, manually entered aliases, not verified photos, confirmations, authenticated reports or inspections. Use consistent case-insensitive IDs; avoid linking real personal records in public files. Moving arrival must have explicit search evidence before “not located” counts as a recorded missing box; use Unknown for unobserved boxes. A before/after pair on the same day requires source chronology already known.
- Gear loans use UTC calendar dates and integer minutes 0–1439, not local device time or spreadsheet fractional time. Midnight is next date minute zero. Convert and verify authoritative times first. Absolute start/end helpers are integer spreadsheet date serials ×1440 + minutes, so exact adjacency doesn't overlap. Concurrent load at each start includes all valid same-pool confirmed loans whose start ≤ that time < end, including simultaneously starting loans. The maximum of these loads is the peak for that pool. A single within-capacity start is not a guarantee that its whole interval is within capacity. Supply all relevant confirmed loans and a consistent recorded usable stock per pool, excluding unavailable equipment. For zero usable stock, a positive confirmed loan is over capacity. Unknown pool holds all capacity results; a held shared-pool record or conflicting stock holds that pool. Blank capacity results/chart values mean not assessable, never verified zero. An actual zero available stock can be represented as zero. MAXIFS uses the modern Excel function; Google Sheets conversion must be checked. The dashboard over-capacity fraction counts assessed loan-start rows, not unique timestamps, and is blank if no assessed starts.
- Return component records need distinct evidenced source line keys (use a verified line key if one report covers several components). “All entered components documented” does not guarantee every component was entered or that the equipment is safe to use. Inspect according to applicable qualified procedures; no safety, repair or reuse recommendation.
- Utility boundaries are calendar dates, not times. Enter Actual observations with evidence, same meter and explicit kWh/m³/L/therm units, matching reported dates, recorded reported usage and tolerance in the same unit. Adjacent intervals can reuse an exact, consistent boundary observation alias; inconsistent meter/unit/date/value/type for a repeated alias holds affected records. Reported interval evidence is unique by line. Readings/difference/tolerance interpreted to six decimal places; compare rounded discrepancy and tolerance to avoid floating-point equality artifacts. Zero usage is valid when actual readings match. Negative observed difference means reset/rollover/incorrect input requiring review; don't infer consumption. Overlapping intervals and different units must not be summed. Charts count intervals by outcome, not consumption; assessed discrepancy rate blank if denominator is zero.

## Public market context

These links are domain demand signals, not sales, ranking, availability or license claims. No source templates, graphics or listing copy were reused.

- https://www.etsy.com/listing/1718587608/moving-planner-google-sheets-home-moving
- https://www.vertex42.com/ExcelTemplates/inventory-spreadsheet.html
- https://ko-fi.com/s/fe15a74489
- https://n8n.io/workflows/21972-track-equipment-loans-waitlists-and-late-returns-with-google-sheets-gmail-telegram-and-deepseek/
- https://www.etsy.com/listing/4512507473/tool-checkout-tracker-excel-template
- https://www.etsy.com/listing/4340646123/home-utility-usage-tracker-google-sheets

## Reproduce and verify

Requires Python and the independently licensed dependencies XlsxWriter (BSD-2-Clause) and openpyxl (MIT).

```sh
python -m pip install xlsxwriter openpyxl
python build_sheets.py
python verify_sheets.py
# Optional independent gear formula-engine QA (LibreOffice):
mkdir -p /tmp/gear-recalc
soffice --headless --convert-to xlsx --outdir /tmp/gear-recalc shared-gear-loan-capacity-check.xlsx
python verify_sheets.py --recalculated-gear /tmp/gear-recalc/shared-gear-loan-capacity-check.xlsx
```

Checks: ZIP integrity, real embedded chart/title, conditional formats, validation, formula token structure, expected formula counts, blank cached rows, independently specified **136 sample formula cells and 25 KPIs**. Cases include missing/unknown moving facts, duplicate IDs, wrong room and unexpected arrival; missing, contradictory/date and repeated condition evidence; duplicate shared commitments, personal exclusions and conflicting quantities; actual quantity overlap, midnight crossing, half-open adjacency, conflicting stock, duplicate loan IDs and zero stock; incomplete return groups, damaged/missing/overcounted components and duplicate return/inspection evidence; interval/unit mismatch, reset, estimated reads, duplicate interval, exact zero usage, decimal equality at tolerance and conflicted/consistent shared boundary evidence. Static formula denominator guards and cached samples are not full live-engine tests.

The independent LibreOffice recalculation of the final **gear capacity** workbook matched 1,014 formula cells, including all Tracker and Dashboard formulas, sample peaks Camera 6/stock 5, Tripod 3/stock 3, Audio 1/stock 0, and blank Projector/Other peaks and capacity because those pools were held. No native Google Sheets import claim for the gear workbook; other source files are locally cached/structurally validated, not yet independently recalculated at generation. The source XLSX files remain original XlsxWriter outputs; recalculated file is a temporary verification copy only.

No live calendar, purchase, payment, customer data, real reservations, equipment service, repair/inspection commitment, claim, collection, or external account operation is made by these workbooks. Never use their result alone to establish legal, billing, insurance, engineering or equipment safety conclusions.

Independent native Google Sheets QA of the final utility XLSX by the parent: baseline [5 assessed, 1 discrepancy, 10 held, 20%]. Changing synthetic Tracker P6 reported usage 59→55 produced [5, 2, 10, 40%]; restoring recovered baseline. Changing Actual start-evidence type on all five assessable records to Estimated produced [0, 0, 15, blank fraction]; restored baseline. No real records, payments or sharing changed. This test verifies the noted formula behavior in that private imported copy, not native visual rendering or native import of the other templates.
