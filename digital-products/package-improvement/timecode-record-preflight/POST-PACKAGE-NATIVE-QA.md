# Timecode Record Preflight — fresh byte-final blank native Google Sheets verification
30 December 2026 IST • Shantaram. Imported two private blank XLSX copies into the existing synthetic QA workspace, with no real data, no sharing changes or buyer account. Original XLSX preserved. Native chart metadata verified, native visual appearance and Excel runtime not verified. This is supplementary evidence, not part of immutable buyer ZIP.
 
| Exact blank SHA-256 | Native comparison | Chart | Tracker CF | Restored |
|---|---:|---:|---:|---|
| 29.97 DF `a97f7fe11aca5edbc01a89a8c37bfab13366d428103b0e4e3fd9cb1f9b768979` | 67 exact baseline demo outputs/KPIs/chart-data +15 boundary values =82 | 1 | 49 | PASS |
| Three-segment `b4cfcdb8ce123c89423b5eb7f4af223269821eab44f708a444785bf14e19c643` | 91 exact baseline demo outputs/KPIs/chart-data +24 boundary values =115 | 1 | 49 | PASS |

Both imports initially had 200 completely empty input rows and derived quantities/empty chart data, five dashboard metrics exactly zero. Filled all eight original synthetic input rows only, compared all 7×8 / 10×8 output cells plus five KPIs and six chart values with exact cached source values. Both KPI vectors [8,2,1,5,6]. Group A chart pairs 37802/37764 DF (sum of comparable nominal counts/exact indices; not timeline), 18/16 rounding (sum of comparable per-segment totals and aggregate rounded counts; not a media duration). Other chart groups blank. Restored entire input region to empty, all 200 output rows blank, five KPIs zero, chart data blank. 
Independent native one-row cases (actual expected outputs compared, not real media):
- DF 00:00:00;00 explicitly zero: Matched / marker1 / nominal0 / skipped0 / index0.
- DF 00:01:00;00 invalid skipped label: Held invalid structure / marker1 / all three quantity outputs blank.
- DF 00:01:00;02 valid boundary: Matched / marker1 / 1802 /2 /1800.
- Rounding explicit zero segments: Matched / marker1 /0/0/0/0/0/0.
- Rounding abstract counts 2/0/0 at 24 to 30 (ratio 5/4), exact 2.5 half-up: Matched / marker1 /3/0/0/3/3/0.
- Original row 2+2+2 at 24 to30 with incorrect aggregate claim9: Held rounding drift mismatch / marker1 /3/3/3/9/8/1.
All six additional single-row populations restored; final 200 rows inputs and outputs empty, five KPIs zero and chart data blank. 197 formula/KPI/chart/boundary comparisons total, eight population scenarios restored. One chart metadata and 49 CF rules per imported workbook. User-supplied symbolic numbers only; no actual video/audio/editing/sync/rendering or certification; no measured human time.
