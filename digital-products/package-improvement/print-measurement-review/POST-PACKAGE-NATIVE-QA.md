# Print Measurement Review — fresh byte-final blank native Google Sheets QA
30 December 2026 IST • Shantaram. Two private native imports of exact blank files into the existing synthetic QA workspace. No source/ZIP edits, no actual media/image/PDF or printing use. Native visual appearance and blank desktop Excel runtime unverified; native chart metadata checked.

| Exact blank SHA256 | Formula/KPI/chart/edge values | Chart | Tracker CF | Restored |
|---|---:|---:|---:|---|
| Raster effective density `6540b0be1ea1574a904a7c9b111961db22212e49f4b2410540f9bf849046e44c` | 53 baseline values +12 edge values =65 | 1 | 14 | PASS |
| Page trim/bleed `0a365ed023a2be1fb200b58672f6a45f23fecb9ab7aff1cdedbd46ac0c1346ce` | 130 baseline values +33 edge values =163 | 1 | 14 | PASS |

Both blanks had 200 empty input and output rows initially, five KPIs zero, all quantity charts blank. Filled all eleven fictional original rows only and compared exact output/status, five KPI and four chart cells per workbook (numeric relative tolerance 1e-8 for fractional means; text and blanks exact). Both KPI vectors [11,4,2,2,7]. Density in-group means 283.333333/233.333333, mm 300/300. Bleed deficit counts [1,1,0,1]. After each full population, verified all 200 input/derived rows and chart data returned blank and 5 KPIs zero.
Six extra single-row native populations:
- 1000×600 at 4×2 in => 250/300/250 Below threshold.
- 1200×600 at 101.6×50.8 mm => 300/300/300 Density threshold met.
- Explicit zero horizontal supplied minimum => Held invalid threshold, all three density outputs blank.
- 100×200 mm trim, actual left bleed 2 with supplied minimum3 => 100/200/2/3/3/3/1/0/0/0, Bleed deficit.
- Explicit zero required left bleed and observed left bleed0 =>100/200/0/3/3/3/0/0/0/0, Trim and bleed matched.
- Mismatched requirement mm / coordinate in holds all ten numeric outputs blank, Held unit mismatch.
Every test restored, final 200 input/output rows blank and all five KPIs zero/chart values blank. 228 native formula/KPI/chart/edge comparisons total (183 +45; 65 and 163 by workbook), eight population scenarios restored; one chart and 14 conditional-format rules each. Historical exact B13 density source separately two native restored scenarios, bleed source 2,209 LibreOffice comparisons. No actual file inspection or universal printer spec/print certification, no measured human time savings.
