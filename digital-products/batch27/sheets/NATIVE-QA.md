# Batch27 — exact native Google Sheets synthetic QA

All six original frozen XLSX sources imported privately for real recalculation/metadata tests. 18 isolated scenarios (one two-cell split adjustment) observed and restored; exact native carry-cohort workbook 2,810/2,810 Tracker/Dashboard formula values matched the source cache. 14 conditional-format rules and one chart each. No actual work records, charges, financial decisions, payroll, external operations, native visual/rendering or LibreOffice claims. The private QA IDs are excluded. All six direct local source preview PNGs visually checked; chart values verified against independent sample expectations.

## freelance-session-boundary-pause-net-split

Source SHA256 `c9208c46e17deb5ed0740f4cc12a7fa8c885266b1af84872724b2e1de9e93cc5`; 14 CF, 1 chart. Baseline KPI [8,2,1,5,6]. Extra ranges AA6, AB6:AE6, AB7:AE7; values [1,20,20,40,20,10,20,30,30].

| Isolated Tracker edit | Expected and observed KPI vector | Observed extra ranges after edit | Restored |
|---|---|---|---|
| ["W7","X7"]: [20,10] → [10,20] | [8,3,0,5,5] | [1,20,20,40,20,10,20,30,30] | yes |
| "N6": 1450 → 1440 | [8,1,2,5,7] | [1,20,30,50,10,10,20,30,30] | yes |
| "A6": "R1" → null | [8,1,1,6,7] | [1,"","","","",10,20,30,30] | yes |

## freelance-overlap-exclusive-minute-allocation

Source SHA256 `d95ce6a2ec1f38d05cb1ea44ac2040d13d599a335be26e53734fcdcdd156eb05`; 14 CF, 1 chart. Baseline KPI [8,3,5,5]. Extra ranges T6, U6:Y6; values [1,30,30,30,90,120].

| Isolated Tracker edit | Expected and observed KPI vector | Observed extra ranges after edit | Restored |
|---|---|---|---|
| "P6": 30 → 60 | [8,3,5,5] | [1,0,60,30,90,90] | yes |
| "Q6": 90 → 130 | [8,2,6,6] | [1,"","","","",""] | yes |
| "A6": "R1" → null | [8,2,6,6] | [1,"","","","",""] | yes |

## freelance-rounding-level-minute-comparison

Source SHA256 `7d311ed6786595cbdc96b63d82be939e8d1744ee56d1bd71c996a7368a1fbce3`; 14 CF, 1 chart. Baseline KPI [8,2,1,1,4,5]. Extra ranges V6, W6:Z6; values [1,14,30,15,15].

| Isolated Tracker edit | Expected and observed KPI vector | Observed extra ranges after edit | Restored |
|---|---|---|---|
| "S7": 30 → 15 | [8,3,0,1,4,4] | [1,14,30,15,15] | yes |
| "J6": 7 → 0 | [8,1,2,1,4,6] | [1,7,15,15,0] | yes |
| "A6": "R1" → null | [8,1,1,1,5,6] | [1,"","","",""] | yes |

## freelance-rate-version-window-minute-split

Source SHA256 `a0a3d37a615bdffff5049c07802eaee7d2a2448d9f6dcb9de10658f24e4506ad`; 14 CF, 1 chart. Baseline KPI [7,1,1,1,4,5]. Extra ranges AD6, AE6:AL6, AE7:AL7; values [1,30,30,60,0,0,60,90,150,40,30,60,0,10,"","",""].

| Isolated Tracker edit | Expected and observed KPI vector | Observed extra ranges after edit | Restored |
|---|---|---|---|
| "O7": 30 → 40 | [7,1,2,1,3,5] | [1,30,30,60,0,0,60,90,150,40,20,60,0,0,80,60,140] | yes |
| "V9": 180 → 150 | [7,2,0,1,4,4] | [1,30,30,60,0,0,60,90,150,40,30,60,0,10,"","",""] | yes |
| "A6": "R1" → null | [7,0,1,1,5,6] | [1,"","","","","","","","",40,30,60,0,10,"","",""] | yes |

## freelance-retainer-carry-cohort-expiry-cap

Source SHA256 `dc7a0523569a0937b48a5bcb91d51e5ed77faf4ed0fd97926ad1c1f59f61684b`; 14 CF, 1 chart. Baseline KPI [8,4,4,4]. Extra ranges W6, X6:AI6, X8:AI8; values [1,0,40,40,0,40,0,0,40,50,0,10,0,40,40,0,20,40,20,0,30,0,30,20,0].

| Isolated Tracker edit | Expected and observed KPI vector | Observed extra ranges after edit | Restored |
|---|---|---|---|
| "N6": 10 → 11 | [8,4,4,4] | [1,40,40,0,40,20,20,40,20,30,0,30,0,40,40,0,20,40,20,0,30,0,30,20,0] | yes |
| "T8": 1 → 3 | [8,4,4,4] | [1,0,40,40,0,40,0,0,40,50,0,10,0,40,40,0,40,20,20,30,0,0,30,20,0] | yes |
| "A6": "R1" → null | [8,3,5,5] | [1,"","","","","","","","","","","","",40,40,0,20,40,20,0,30,0,30,20,0] | yes |

## freelance-time-export-revision-delta-reconcile

Source SHA256 `36c0b7391bcfb8ca23582ad11cd2a0e2d8cc657c485f153f3d183e4955becc41`; 14 CF, 1 chart. Baseline KPI [8,3,1,4,5]. Extra ranges Z6, AA6:AB6; values [1,55,-5].

| Isolated Tracker edit | Expected and observed KPI vector | Observed extra ranges after edit | Restored |
|---|---|---|---|
| "W7": 55 → -5 | [8,4,0,4,4] | [1,55,-5] | yes |
| "W6": -5 → 55 | [8,2,2,4,6] | [1,55,-5] | yes |
| "A6": "R1" → null | [8,2,1,5,6] | [1,"",""] | yes |

No source workbook was rebuilt after native verification. The full carry baseline shows formula-value equivalence for all 2,810 cells, not just KPI counts. Static verification.json documents local formula/chart checks separately. All 18 scenarios used only invented bounded integers and fictitious aliases, with no actual fee/contract advice or adjustment execution.
