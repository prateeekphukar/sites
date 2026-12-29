# Native Google Sheets — scoped synthetic evidence QA

Two exact XLSX sources converted to private Google Sheets. Synthetic sample aliases only. Three isolated input edits in each workbook; measured baseline returned exactly after restoring every original input. Tab, chart, conditional-format metadata and effective values inspected. Native visual appearance not asserted.

## Rental turnover window task time evidence

Source SHA-256 `0f8890feac588144d02a83b4b0cdce2fde65054a8f8f73687504a6a13885bab9`. 3 tabs, 1 chart, 42 conditional rules. Baseline C6:C12 [9,3,6,6,1,7,2]. Row6 and 7 Task evidenced, Complete task evidence; adjacency accepted; row205 blank.
- O7 11:00→10:30 UTC overlaps a same-resource task. Both S6:S7 Held shared-resource overlap, T6:T7 Held incomplete turnover, [9,1,8,6,0,9,4].
- P7 12:00→11:00 (equal start/end) makes S7 Held invalid/outside interval, [9,2,7,6,0,8,2].
- Clear A6 administrative alias: U6 retains 1, S6 Held missing record ID, both T6:T7 Held incomplete turnover, [9,2,7,6,0,8,2].
- Restored original 11:00, 12:00 and R1 respectively. All baseline values matched; chart categories Turn A–F [2,0],[0,2],[0,1],[0,1],[0,1],[1,1].

This is record/time window review only, not a safety inspection, booking, cleaning procedure, actual availability or guest-readiness assurance.

## Catalog channel price snapshot reconcile

Source SHA-256 `d646b7f27e0b274d5bdfe13d05dd04bfac94d7a811ca25c82063670ff893d3c6`. 3 tabs, 1 chart, 14 conditional rules. Baseline C6:C10 [8,2,1,5,7]; W6/W7 numeric zero, W8 −100; X6:X8=1; row205 blank.
- Clear S7 explicit observed numeric zero: V7 Held missing observed price, W7 blank, X7=1; [8,1,1,6,8].
- S8 400→500: W8 numeric zero, Price matched; [8,3,0,5,7].
- Clear A6 administrative row alias: V6 Held missing record ID, W6 blank, X6=1; [8,1,1,6,8].
- Restored original 0,400,R1; all baseline ranges matched. Chart counts by currency USD [2,0,2], EUR [0,1,1], INR [0,0,2], Other [0,0,0].

No currency pooling, price recommendations, live listing reads, actual prices or account updates. Both private QA copies were not shared.

## Newsletter link slot destination reconcile

Source SHA-256 `548f38b0faed3720839cb8d0fa16562415eb76ff3240cb14e771ceb25002b434`. Private native import, 3 tabs, 1 dashboard chart and 14 conditional format rules. Baseline C6:C12 [7,2,5,2/7,2,8,1]; Issue A 50%, B 0%, C 1/3, D blank. Row205 blank.
- L7 TARGET-X→TARGET-B: Link matched, [7,3,4,3/7,2,7,1], Issue A 100%.
- Clear A6: Held missing record ID, Q6 remains 1 known required key, [7,1,6,1/7,2,9,1]; Issue A 0%.
- N8 explicit No link→Unknown: Held unknown link evidence, Q8 stays blank (excluded), [7,2,5,2/7,1,9,1].
- Original TARGET-X, R1, No link restored after separate mutations; all measured baseline ranges returned. No real link resolution, credentials, recipient data, sending, tracking or assurance of platform compliance. Native visual display unverified.

## Linen actual LibreOffice comparison and final layout improvement

Prior exact linen workbook SHA-256 `4121379ca2c5e63238c7f040ea3bf4e0cbda7d6df833ec211fe1be53996a7248` passed independent LibreOffice formula comparisons 817/817, recalculated file SHA-256 `007871403d1676057e61ec917a595b79703f03c485f7ce98e7112e2a6051b6ef`. During parent direct visual review the existing chart obscured the fourth source table column. Final source SHA-256 `679d533ea96ae073816856b0212f34d83538bb0aec27401a0554e402107365a6` moves chart to G5 and adjusts width within the dashboard. Old/new ZIP comparison only drawing1.xml chart anchor and core metadata differ; all formulas, caches, chart data, styles, validation unchanged. All 817 previously independently actual engine values compared again to the unchanged formula results. This is unchanged-formula engine proof, not a new exact-layout Calc execution. Native import/appearance of linen workbook not verified.

All six final source dashboards directly rendered as local PNGs and visually inspected against independent authored values and chart data. The final linen chart exposes all four table columns (available clean, in use, away laundry, withdrawn) and uses a zero axis; other five direct previews match. Across batch 3,600 Tracker formulas, 192 independent example cells, 36 KPIs and 112 chart-cache/source checks, plus all explicit zero-axis assertions. No native visual or exhaustive real world proof.
