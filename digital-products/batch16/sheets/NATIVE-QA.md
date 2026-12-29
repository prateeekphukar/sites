# Native Google Sheets — utility evidence workbook QA

Both exact provided XLSX sources converted to private native Google Sheets with entirely synthetic aliases. Each returned 3 tabs, one native chart and 28 Tracker conditional-format rules. No native visual inspection. Actual connector effective values read before and after each isolated synthetic mutation; all original inputs restored and baseline confirmed.

## Billing-period coverage

Exact SHA-256 `7ec66443649519def52ddd3ed2135a3bb4f33c763875390d8fd8106904e8c0d5`.
Baseline C6:C12 [10,1,3,2,6,48,10] (distinct expected cycles; complete; gaps; overlaps; held rows; comparable uncovered days; duplicated days). Row6 X:AA [31,31,0,0]; adjacent intervals. Row10 explicit No recorded periods [31,0,31,0]. Chart values Unit A gap/overlap [5,0], B [12,10], C [31,0], D blank.
- T6 46402→46403: [31,30,1,0], Gap recorded; dashboard [10,0,4,2,6,49,10].
- T6 46402→46401: [31,31,0,1], Overlap recorded; dashboard [10,0,3,3,6,48,11].
- Clear A6 only: W6/AB6 Held missing record ID; X:AA blank; AC6 remains numeric 1, known required logical cycle remains denominator. Dashboard [10,0,3,2,7,48,10].
- All three restored original T6=46402 and R1 alias; baseline exact, row205 blank.

Workbook scope: at most two bill intervals fully inside one declared cycle; union of both durations less intersection. Other runnable formats can handle larger sets. No meter/consumption inference, tariff/payment, real account data, or billing accuracy assurance.

## Statement line total evidence

Exact SHA-256 `ae1b76947d171b20861fe547ec7acca763e015036aa9debaf81a4dbefa434de1`.
Baseline C6:C13 [6,2,1,3,9,4,1,0] (known statements; reconciled; comparable mismatch; held; component keys; held line rows; held unclassified; held unlinked). Same-currency signed integer minor-unit difference T6=0, T9=-100, T17=0. Currency chart USD [1,0,2], EUR [0,1,0], INR [1,0,1], Other [0,0,0].
- Clear A7 only: V7 remains 1, missing admin record held, header incomplete S6, T6 blank; KPI [6,1,1,4,9,5,1,0].
- Clear P10 explicit numeric 0: R10 Held missing/invalid signed amount, header held incomplete S9, T9 blank; [6,2,0,4,9,5,1,0]. Restore 0 as a valid recorded line.
- Change P11 400→500: header S9 reconciled, T9 numeric 0; [6,3,0,3,9,4,1,0].
- Every mutation restored original input, exact baseline returned; row22 unknown type stays held/unclassified separate, row205 wholly blank. Amounts not pooled across currencies.

This is recorded arithmetic/evidence reconciliation only. No tax, tariff, payment, collection, dispute or legal advice; no real account details. All actual QA copies private, no sharing or external action.

## Independent LibreOffice and direct visual checks

In-kind offer/receipt exact source SHA-256 `45358c5daab1412915ba0d55ab7252c244f63979e22e25fa6078eeed89f8174d`: all 610 formula cells independently recalculated by LibreOffice and compared with the source. Native Google Sheets import not verified for this workbook.

All six original XLSX Dashboard sheets were rendered locally and their visible KPI values, chart groups, status labels and layout inspected against the verified synthetic metrics and chart sources. Six direct PNG previews are included, not native Google Sheets screenshots. Across six workbooks: 4,200 Tracker formulas, 252 separately expected sample cells, 31 KPIs and 92 chart-source/cache checks. This establishes the scoped examples, not exhaustive validation of real records.
