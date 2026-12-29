# Native Google Sheets QA (synthetic, 29 Dec 2026)

Converted the exact `kitchen-batch-observed-yield-variance.xlsx`, SHA-256 `001c21fa6f95ac55396ea68b043323c9978215b2b408406d89f2c23802db300f`, privately to native Sheets. Native metadata: Start Here, Tracker, Dashboard; chart titled Observed / Planned Ratio (blank = no comparable rows), 13 Tracker conditional formatting rules, J7 strict number range 0–100,000,000. No native visual rendering verified.

- Dashboard C6:C10 baseline: 11 rows, 3 compared, 7 held, 1 future, 1 explicitly recorded comparable zero. Tracker J7=0, M7=-10, N7=0%, O7=Yield compared. Same-unit piece ratio Dashboard C12=60%; portion C13=80%; ml/g blank.
- J7 changed 0→10: C10=0, M7=0, N7=100%, piece ratio=110%. Restored J7=0, read back original metrics.
- Dashboard C3 cutoff moved 2027-01-15 12:00 to 2027-01-10 12:00 UTC. Dashboard 11 rows, 0 compared, 7 held, 4 future, 0 comparable actual-zero; chart-source ratios blank. Tracker M7/N7 blank, O7=Future observation. Restored original cutoff and full baseline exactly.
- This validates recalculation and metadata on one native conversion; no source code or personal records touched, no sharing changes. Other Batch12 native imports unverified. All six actual source dashboard PNGs inspected, not native visual proofs.

Private QA file is retained privately; this public report deliberately excludes its URL.
