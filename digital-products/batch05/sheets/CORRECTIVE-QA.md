# Batch 05 corrective QA — frozen source candidates

The six workbook families are unchanged. All samples synthetic; no real procurement, personnel assessment, supplier rating, contract action, stock valuation/write-off or shipment safety decision. Formula caches, XLSX structure and chart source were independently compared against hand-calculated baseline expectations and parsed for syntax; actual recalculation is a separate evidence layer. All five KPI values in rows 6–10 are ordered as shown on each dashboard. Blank means undefined/not assessed, not numeric zero.

| Workbook | Baseline KPIs C6:C10 | High-value independent expected mutation (isolated; restore between tests) |
|---|---|---|
| Purchase request | 570, 3, 2, 0, 0 | Clear F7: H7 200,I7 Above threshold,J7 Review decision; [570,3,3,0,0], chart Tools 200. Clear A7: [370,2,2,0,1], K7 Review missing identity, Tools chart blank. |
| SOP | 5, 2, 40%, 1, 0 | Clear C6: I6 blank,J6 Review missing identity; [4,1,25%,1,1], Operator chart sign-offs 0/other 1. Clear D8: I8 blank,J8 Review date; [5,2,40%,1,0]. |
| Contract | 4,2000,300,0,0 | Clear A6: [3,800,0,0,1], IT chart current500/proposed450, L6 Review missing identity. Clear dashboard C3: first three KPIs blank, held5, unlinked0 and all chart values blank, L rows held cutoff. |
| Supplier | 24/28,464/490,26,0,0 | Clear A6: [15/18,274/290,16,0,1], G/H blank,I6 Review missing identity; supplier A chart 6/6 & 89/90. |
| Packaging | 4,3,1,0,0 | Clear A6: [3,2,1.1,0,1], K/N unlinked and Compact chart blank. Clear I6: [4,3,1.1,1,0], K remains Fits dimensionally; N Review costs; M blank. |
| Stock ageing | 218,110,60,0,0 | Clear A7: [158,50,0,0,1], M7 Review missing identity; chart 90+ days50. Clear C7: [158,50,0,1,0], M Review receipt date. Clear L8: [158,110,60,1,0], held movement evidence. |

Common partial/blank fixture: add an otherwise blank row 204 B only (valid category/group/role), leave logical identity absent; all assessed baseline metrics/chart unchanged, unlinked KPI increases by 1; row 204 shows Review missing identity, row205 remains wholly blank. Restore B204 and confirm originals. Formula/metadata/source cells only; no actual data collection, account actions, or native visual rendering claimed.

Other numeric stress cases: purchase C7=0 yields [370,2,2,0,0] with H7 zero, threshold Within; supplier C6/D6=0 yields G6 blank and independent H6 .95; packaging I6/J6=0 yields eligible zero (C8 zero, group cost zero); stock movement basis Unknown holds values, date absent is not implied No movement recorded; SOP E6=0 invalid required denominator, holds sign-off. These are expected values, not claims of executed native tests.
