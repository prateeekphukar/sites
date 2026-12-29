# Peedeefff Sheets Kit • Batch 07

Six independent evidence/consistency review workflows, with navy/teal dashboards, KPI cards, meaningful chart titles, status highlights that distinguish ready versus held rows, input validation, 200 formula-ready tracker rows, and synthetic exception cases. Time-window calculations use a fixed fictional reporting date of 2027-01-31, with an editable date field guarded against missing/invalid inputs.

| Workbook | Workflow family |
|---|---|
| warranty-evidence-readiness.xlsx | Compare explicitly supplied period dates and observed issue date, exact item/receipt aliases, receipt reference and description; no legal claim decision |
| pantry-use-first-label-date-review.xlsx | Organize recorded label dates using quantity/unit/type completeness; dates alone do not determine edibility |
| assignment-deadline-capacity-check.xlsx | Compare remaining effort against three complete explicitly entered dated daily slots before the deadline, holding missing/invalid/duplicate/out-of-window slots |
| assignment-submission-evidence-check.xlsx | Exact artifact/receipt version, rubric ref, required attachment count plus exact-list manual verification and receipt evidence |
| asset-usage-scope-review.xlsx | Exact permission record revision, asset ID/version, supplied date window, planned channel and conflict check; not a rights decision |
| asset-attribution-completeness.xlsx | Compare supplied creator/source/credit rule/format revision against applied values; missing, conflicting, mismatched or unchecked format needs review |

Equivalent Notion or Obsidian versions are separate format deliverables, not additional unique workflow families. Family keys in the manifest make deduplication explicit.

## Market context only

- Warranty tracker: https://www.etsy.com/listing/4584429761/appliance-warranty-tracker-spreadsheet
- Pantry tracker: https://www.etsy.com/listing/4512435321/pantry-inventory-expiry-date-tracker
- Assignment tracker: https://www.etsy.com/listing/4532012108/assignment-tracker-google-sheets-student
- Asset usage tracker: https://www.etsy.com/listing/4566845064/creator-usage-rights-tracker-excel-ugc

These public listing references are market/domain context, not copied template source, artwork or data; no sales, price, rank or licensing claims are made in these deliverables.

## Import and use

Upload an XLSX file to Drive and Open with Google Sheets, then save as native Google Sheets if desired. Remove or replace all synthetic examples, including deliberately invalid negative fixtures, before entering your own allowed information. Preserve tinted formulas. Inspect chart labels, conditional formatting, validation and formula rendering after conversion. Native Google Sheets conversion and independent spreadsheet calculation-engine recalc have not been verified; these are reproducibly built and inspected XLSX files.

## Build and tests

```sh
python -m pip install xlsxwriter openpyxl
python build_sheets.py
python verify_sheets.py
```

Checks include complete ZIP, chart title, conditional-format objects, input validation, expected formula count, tokenized balanced formula syntax, unused formula blank caches, independent expected negative-case row outcomes and demo KPI values. This compares cached formula results to independently derived expectations and parses formula structure; it does not execute a full spreadsheet engine. Each new gate requires the specific provided facts described in that workbook. Evidence references are manually recorded aliases, not validated source records.

All records are synthetic. No private purchase records, personal names, homework, account credentials, actual submission, claims, legal rights decisions, content publication, food safety assessment or external actions are included. These templates are general organization tools, not professional legal, warranty, licensing, educational, health or food-handling advice. For dated capacity, same due-date slots are deliberately excluded; even adequate entered hours do not guarantee completion, and the sheet does not resolve overlapping assignments.

## Independent QA: rendered dashboards and native capacity gate

The six original synthetic XLSX dashboards were rendered locally and visually inspected (not screenshots of Google Sheets). Each chart and KPI panel was readable and matched the checked demonstration metrics. See the PNGs in [previews/](previews/).

A private native Google Sheets QA copy of assignment-deadline-capacity-check.xlsx was imported and checked: three tabs, chart “Assignment Readiness by Explicit Capacity”, 58 tracker conditional format rules, date and numeric validations and formulas. On fictional row 6, reducing F6 from 2 to 1 hour changed K6/L6 from 6/0 to 5/1 and N6 Shortfall; dashboard shortfall count 2→3. Changing G6 to duplicate date 2027-02-01 held the record with blank availability/shortfall and raised held count 5→6. Restoring F6=2 and G6=2027-02-03 restored all row outputs and dashboard [8,2,5]. Source workbook unchanged, native visual rendering not inspected. Other five workbooks remain native-import unverified. These are single-assignment manual allocations, not a cross-assignment timetable or guarantee of completion.

## Missing administrative-ID regression

A wholly empty **input range** returns blank. A partially populated input row with an absent or whitespace-only administrative alias now returns a visible `Review missing ... alias` outcome. An outcome propagated from the assignment capacity gate remains `Held for review`; capacity hours and gap stay blank, and held pantry rows do not calculate days. The ordinary evidence decision expressions are unchanged.

Run the original static verification with `python verify_sheets.py` (sample metrics 69 formula cells / 18 KPIs), and the new engine regression with `python verify_missing_id_recalc.py` (requires openpyxl and LibreOffice Calc/soffice; uses only temporary synthetic mutations, not the generated workbooks). It clears A6 while retaining the other inputs, populates B204 only while A204 remains empty, leaves row205 wholly empty, and checks exact held/review status, dependent arithmetic and dashboard KPIs. Temporary recalculated XLSX files are evidence only; do not substitute them for the original XlsxWriter templates.

Repair verification: all six generated files retained the original cached sample results and dashboard/chart XML; original normal formula expressions remained unchanged across 2,000 corrected status/derived formula cells. The exact final source dashboards render identically to the existing previews.

The temporary LibreOffice mutation (A6 cleared, B204 populated without an ID, row205 wholly empty) passed **five** workbooks: attribution [8,0,8], asset usage [8,0,8], assignment capacity [9,2,7], assignment submission [7,0,7], warranty [8,0,8]. Status and dependent arithmetic assertions passed, no formula errors. The pantry LibreOffice conversion was interrupted after a prolonged wait, so no Calc execution is claimed for pantry. The parent verified pantry separately in a native Google Sheets copy of the exact generated source: A6 cleared produced G6 blank, H6 `Review missing item alias`, dashboard [1,0,4]; row205 was blank, sample inputs restored to [1,1,3]. The exact assignment capacity source was also sampled in native Google Sheets. These checks use only fictional example data; no native rendering or live real-record validation is claimed.
