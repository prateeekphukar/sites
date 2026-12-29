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

Upload XLSX to Drive, open with Google Sheets, then save as Google Sheets if desired. Remove or replace fictional data in the white input cells and preserve tinted formulas. After conversion verify formulas, number formats, chart titles, conditional formatting and validation. The exact six XLSX sources were tested after native Google Sheets import and recalculation; independent visual rendering was not verified. See NATIVE-REPAIR-QA.md for evidence and limits.

## Build and validate

```sh
python -m pip install xlsxwriter openpyxl
python build_sheets.py
python verify_sheets.py
```

The verifier inspects workbook/chart/conditional-format structure, validation objects, formula row counts and cached demo outputs against independent expected values. It does not claim a full calculation engine evaluation or external platform import.

No purchase order, approval, notice, supplier rating, employee assessment, safety determination, stock write-off or financial decision is made automatically. All figures and names are fictional. Use actual authorized records and human processes. This kit provides general organization and scenario calculation, not regulated financial, tax, accounting, occupational, safety, legal, procurement or HR advice.

## Corrective legacy QA (December 29, 2026)

All six original product families retained, with updated formula scopes and validation. No new product type. The workbook dashboard now exposes both held identified input rows and unlinked populated rows lacking logical identity; wholly blank input rows remain blank. The two valid count/rate distinctions are consistent: zero is a known input, but missing or invalid measurements and zero denominators yield blank/held instead of inferred zero. Duplicate ID checks are case-insensitive and escape Excel wildcard characters; noncanonical spacing on logical IDs is held. Categories use exact allowed labels.

- Purchase request: value and threshold calculations share Measured scope; manual/approval-evidence review is separately explicit, including missing/invalid decision. Held numeric/identity requests don't enter measured totals or chart.
- SOP: sign-off denominator is **named member/SOP submitted rows**, including held named rows (not a count of unique people or competencies). Unknown member or competency is unlinked. Duplicate member+SOP+date records all held; genuine assessments at different dates allowed. Date/role/count guard the observed fraction; complete valid human-recorded sign-off and ref gate sign-off. Chart includes unclassified roles.
- Contract: all deadline and cost comparisons/chart share Assessed scope; absent/invalid reporting cutoff holds rows. Explicit zero cost valid, unknown cost/date/decision held. Date rule uses straightforward calendar notice days, not legal interpretation or actual renewal evidence.
- Supplier: both delivery/inspection rates guard positive respective denominators; counts are nonnegative whole, logically named unique supplier-period keys. Both chart and totals exclude held.
- Packaging: separate valid dimension and eligible-cost scopes; invalid costs for fitting options held, zero true cost allowed, absent eligible comparison blank, not zero.
- Inventory: added white input column L, Movement record basis, to distinguish explicit no movement from unknown. A known receipt, movement evidence basis, valid cutoff and valid quantities/costs are required for all assessed value measures and chart; held/unlinked rows visibly excluded. For a no-movement record, leave date D empty and choose No movement recorded; for recorded movement, supply date. This differs from old version, which inferred no movement from blank date.

The source verifier performs baseline cache checks, independent expected chart values and formula tokenization, not actual calculation. See CORRECTIVE-QA.md for mutation scenarios and proof boundary. No native visual inspection or vendor/account interaction is implied.

### Corrective native QA

All six exact frozen source workbooks passed the synthetic native Google Sheets baseline and 23 isolated mutation/restoration cases; see [NATIVE-REPAIR-QA.md](NATIVE-REPAIR-QA.md). Native chart metadata/source data were verified, not visual rendering.
[Corrected dashboard previews](previews/) (local source-layout proof, see [native QA](NATIVE-REPAIR-QA.md)).
