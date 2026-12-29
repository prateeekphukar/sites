# Native Google Sheets — scoped synthetic QA

Both exact source XLSX files were converted into private Google Sheets. All samples are synthetic. Native tab/chart metadata and effective values were inspected, not native visual appearance. Each isolated input mutation was restored and baseline observed again.

## Trip odometer coverage

Exact SHA-256 `f40fa57c21dbabf401b8dafaf1a7c8e309e9ffabc5aa40be18b8b482731d61b1`. Three tabs, one dashboard chart, 28 Tracker conditional-format rules. Dashboard baseline C6:C11 [11,1,3,2,1,6]; Tracker row6 X:AA [50,50,0,0], explicit no recorded trips row10 [20,0,20,0], explicit zero distance row11 [0,0,0,0]; row205 blank. Chart km [25,10] and mi [20,0], no pooling units.
- T6 120→121: [50,49,1,0], Gap recorded, dashboard [11,0,4,2,1,6].
- T6 120→119: [50,50,0,1], Overlap recorded, dashboard [11,0,3,3,1,6].
- Clear A6: held missing record ID; X:AA blank, AC6 still 1 for known logical period, dashboard [11,0,3,2,1,7].
- Restored T6=120 and A6=R1 after respective tests; all measured baseline ranges returned exactly.

## Consignment sale statement line coverage

Exact SHA-256 `1268e8061112d616f8f11ae2fb8cb278a2cbfda0180ec4fe5ac54ca21151e2c4`. Three tabs, one dashboard chart, 14 Tracker conditional-format rules. Dashboard baseline C6:C10 [8,2,6,0.25,7]. Source row6 and row7 line matched (difference zero) and row8 comparable amount mismatch (-100); chart baseline USD 0.5, EUR 0, INR 0. Row205 blank.
- Clear T7 recorded numeric 0: row7 held missing statement line, W7 blank, X7 remains 1. Dashboard [8,1,7,0.125,8].
- Clear A6 administrative record ID: row6 held, W6 blank; X6 remains 1. Dashboard [8,1,7,0.125,8].
- T8 400→500: row8 exact line match with numeric W8=0, X8=1. Dashboard [8,3,5,0.375,7].
- Original values restored after each test; all measured baseline ranges returned exactly.

No live financial/vehicle details, account, transaction, tax, legal, driving or maintenance advice. These are evidence recordkeeping tests, not exhaustive correctness or actual custody proof. Native copies remain private; no native sharing or external action.

## Fuel workbook independent actual LibreOffice proof and visual QA

Exact fuel source SHA-256 `829c5ea1dd0fe62dd1176428703fc3da49b3fb1c00c56d7026a5027743eb9ef1`. LibreOffice independently recalculated and matched all 1,008 formula cells (Tracker and Dashboard). Native Google Sheets conversion of this specific workbook not tested.

All six exact XLSX dashboards rendered directly into local PNGs, inspected for legibility, chart group labels and plotted quantities, and compared against separately verified KPI and sample values. Six direct previews included, not native Sheets screenshots. Across all six workbooks: 4,800 Tracker formulas, 282 independent demo values, 30 KPIs, and 62 chart source/cache checks. No exhaustive real-record or native rendering claim.
