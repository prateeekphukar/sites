# Native Google Sheets QA (synthetic, 29 Dec 2026)

Converted exact source `print-raster-effective-density-check.xlsx`, SHA-256 `884bfcd8974ab02e9497ec5663c54be15cd1cbfe7f33c82b4b26a1f2c622d944`, into a private native QA workbook. Native metadata confirmed three tabs, 14 Tracker conditional formatting rules, strict numeric validation and unit options, and chart "Mean Effective PPI by Submitted Size Unit". Native visual rendering not verified.

- Baseline Dashboard C6:C10 [11 reviewed,4 comparable,2 both directions meet supplied threshold,2 below,7 held]. Tracker M6:O6=300,300,300; 101.6×50.8 mm row8 yields exact 300×300 PPI. Chart sources in-group means 283.33/233.33, mm 300/300.
- Tracker E6 (width pixels) 1200→1000: M6/N6/O6 =250/300/250, P6 Below threshold, dashboard [11,4,1,3,7]; in-group width mean 266.67. Restored E6=1200 and original dashboard.
- Tracker D6:D9 revision changed to V0 for all comparable rows: [11,0,0,0,11], held version mismatch, directional values and chart sources C12:D13 blank, not false zero. Restored revisions V1,V1,V2,V1 and exact baseline.
- One native conversion with synthetic changes restored. No actual image inspection, file adjustments or provider/prepress certification. Other native imports unverified. All six local source dashboard previews inspected, not native visual evidence. Private QA URL intentionally omitted.
