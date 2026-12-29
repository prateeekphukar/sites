# Batch26 — native synthetic Google Sheets QA

Six exact frozen XLSX sources imported privately into native Sheets. All 18 isolated input edits matched expected KPI results, observed Tracker markers, and after every edit the original input and baseline were restored. Native source lineage full formula-value baseline comparison: **2,419/2,419 exact or numeric-tolerance matches**. Chart metadata confirmed in each; native visual appearance and LibreOffice unverified. No actual archive/person data or external workflow execution. Private QA copy IDs are excluded.

## archive-finding-aid-folder-version-crosswalk

Source SHA256 `20bfc4285210b3563e4193a62032e4991fbcfaf523c35b4e6f7eba1684152c5e`; 14 CF rules, 1 chart. Baseline KPI vector [10,2,1,7,7]; sampled Tracker extras [1].

| Tracker edit | Expected and observed KPI values | Restored |
|---|---|---|
| A6: "R1" → null | [10,1,1,8,8] | yes |
| W8: 2 → 1 | [10,3,1,6,6] | yes |
| U9: "V0" → "V1" | [10,3,1,6,6] | yes |

## genealogy-source-root-lineage-audit

Source SHA256 `adf4de55d7ea5e229152595fe85f2e48b582fc6089ca1cfe656aa0455089244c`; 84 CF rules, 1 chart. Baseline KPI vector [9,4,3,1,2,3,5]; sampled Tracker extras [1,2,1].

| Tracker edit | Expected and observed KPI values | Restored |
|---|---|---|
| D6: 2 → 1 | [9,4,3,2,1,3,5] | yes |
| N9: "Wrong" → "Loc4" | [9,5,4,1,2,3,4] | yes |
| A6: "R1" → null | [9,2,2,1,1,4,6] | yes |

## genealogy-assertion-variant-review-evidence

Source SHA256 `60f6eea039adc7a95ab4e483763fff4ccca4ef44df2351dae34614f59ee83e89`; 28 CF rules, 1 chart. Baseline KPI vector [8,3,1,4,5]; sampled Tracker extras [1,2,3,"Conflict remains"].

| Tracker edit | Expected and observed KPI values | Restored |
|---|---|---|
| A6: "R1" → null | [8,2,1,5,6] | yes |
| O11: "Wrong" → "LOCA6" | [8,4,1,3,4] | yes |
| P9: "Open" → "Reviewed" | [8,3,0,5,6] | yes |

## archive-accession-range-disposition-coverage

Source SHA256 `94fd3af4cb77fa8c2e9bc6efd55b2d5c96987d0e5524aae7e89da890d9f740da`; 70 CF rules, 1 chart. Baseline KPI vector [6,1,5,15,9,1,5]; sampled Tracker extras [1].

| Tracker edit | Expected and observed KPI values | Restored |
|---|---|---|
| T6: 3 → 4 | [6,2,4,16,9,0,4] | yes |
| T7: 4 → 3 | [6,2,4,16,8,1,4] | yes |
| A6: "R1" → null | [6,1,5,11,9,0,5] | yes |

## genealogy-search-window-union-coverage

Source SHA256 `7769ffa9314f233fa15189706ee0c1325b3977db3a725c4516e93bde9d60f9c3`; 70 CF rules, 1 chart. Baseline KPI vector [6,1,5,15,1,9,5]; sampled Tracker extras [1].

| Tracker edit | Expected and observed KPI values | Restored |
|---|---|---|
| AA6: "INACCESSIBLE" → "NO_RESULT" | [6,2,4,16,0,9,4] | yes |
| T6: 1802 → 1803 | [6,1,5,15,1,9,5] | yes |
| A6: "R1" → null | [6,1,5,11,0,9,5] | yes |

## archive-multipart-parent-ordinal-coverage

Source SHA256 `e6667a3e012725b0856c61c6d3793ab601f1596a24f718e468aa690d5bfd565c`; 70 CF rules, 1 chart. Baseline KPI vector [7,1,6,5,1,4,6]; sampled Tracker extras [1].

| Tracker edit | Expected and observed KPI values | Restored |
|---|---|---|
| P7: 1 → 2 | [7,2,5,4,0,6,5] | yes |
| N8: "Part5" → "Part11" | [7,3,4,3,1,6,4] | yes |
| A6: "R1" → null | [7,0,7,5,1,2,7] | yes |

The source-lineage local renderer produced incorrect question-level calculated KPIs despite actual native values; the preview is therefore a labeled static rendering of exact stored sample values independently matched in native Sheets, not direct render or modified source. The other five local dashboard images directly rendered and visually inspected. All six source files remained unchanged after native testing. Static verification.json is separate from native QA.
