# Batch 23 native Google Sheets QA (synthetic private copies)

Five exact source workbooks imported privately to native Sheets. Each three tabs, one chart metadata and 14 conditional-format rules. 15 isolated synthetic cell changes and full measured baseline restoration. No actual files/media/card art/student records or grading decisions; native visual proof not claimed. LibreOffice was not installed after cloud workspace reset, so fourth exact native source had full-formula baseline comparison (814/814 values) in actual Google Sheets in addition to mutation checks. No LibreOffice result claimed.

## video-ingest-media-card-clip-coverage

Exact source SHA256 `5cfb1240c1a1117b7d2504b705648a68f2e69c254251aabb2134d1abc386c672`; 14 conditional format rules, 1 chart. Baseline [9,1,1,1,6,7]. Missing admin ID retains known clip key; explicit not copied→copied; stale observed revision correction.

| Tracker cell | Expected and observed KPI vector | Restored |
|---|---|---|
| A6 | [9,0,1,1,7,8] | yes |
| L7 | [9,2,0,1,6,7] | yes |
| I9 | [9,2,1,1,5,6] | yes |

## collectible-card-binder-pocket-occupancy-audit

Exact source SHA256 `5c41f6b6da58150dcf895acb8693b6f0013475f2cb95f35ac42df5e84aeca994`; 14 conditional format rules, 1 chart. Baseline [10,1,1,1,7,8]. Missing administrative ID retains pocket key; corrected observed pocket coordinate; corrected observed copy alias.

| Tracker cell | Expected and observed KPI vector | Restored |
|---|---|---|
| A6 | [10,0,1,1,8,9] | yes |
| P9 | [10,2,1,1,6,7] | yes |
| R8 | [10,2,1,0,7,8] | yes |

## assessment-rubric-criterion-record-coverage

Exact source SHA256 `e538ae5cbfcd250ca9b4d79a47a0eedcf95ba4608999585ed2d6d977da0de713`; 14 conditional format rules, 1 chart. Baseline [9,5,1,3,5]. Missing admin or blank rather than zero both suppress complete group aggregate; recorded zero→10 shows exact recorded 17 vs max20, not grading.

| Tracker cell | Expected and observed KPI vector | Restored |
|---|---|---|
| A6 | [9,4,1,4,6] | yes |
| M6 | [9,4,1,4,6] | yes |
| M6 | [9,5,1,3,5] | yes |

## video-edit-source-range-duration-reconcile

Exact source SHA256 `66c81bf872cee90ea56619c0996db04bdc85c4bb1a941386f454060bfade4692`; 14 conditional format rules, 1 chart. Baseline [9,1,1,7,8]. In 0→100 alters calculated duration to 400 vs recorded500; corrected reported 480→500 matches; inconsistent source duration across same clip/revision holds group. All 814 formula cells in original Tracker/Dashboard matched native after restoration, including blanks.

| Tracker cell | Expected and observed KPI vector | Restored |
|---|---|---|
| M6 | [9,0,2,7,8] | yes |
| O7 | [9,2,0,7,8] | yes |
| G6 | [9,0,0,9,11] | yes |

## gradebook-category-weight-allocation-audit

Exact source SHA256 `7f5751cece960f89470c34f5c22b185eccbdb038b5c7161ce0d6ed7fc12ca36c`; 14 conditional format rules, 1 chart. Baseline [9,5,1,3,6]. Explicit recorded zero→blank held; missing admin suppresses total; 60→59.99 held mismatch; complete 100.00 and non-100 example 60/−40 distinguish arithmetic only.

| Tracker cell | Expected and observed KPI vector | Restored |
|---|---|---|
| M8 | [9,4,1,4,7] | yes |
| A6 | [9,4,1,4,7] | yes |
| M6 | [9,4,2,3,7] | yes |

Source-range full actual native value comparison: 814/814 expected cells matched, original exact source SHA as above, zero discrepancies. Native connector read groups paced; no quota bypass. Six directly rendered local dashboard graphics match synthetic values and visible source table. Native visual appearance remains unverified.
