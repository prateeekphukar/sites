# Peedeefff • Video, collection and fictional practice evidence records

Six original designed XLSX kits, 200 prepared Tracker rows, input validation, formula output cells, filter/freeze panes, color-coded review and KPI dashboards with zero-based original charts. Fabricated aliases and synthetic metadata only, no actual media, audio, copyrighted card art, real student or personal data, grades, ranking, trading, valuation or external actions.

| Workbook | Scope and bounded synthetic example |
|---|---|
| Video Ingest Media Card Clip Coverage | Exact shoot/revision/media card/clip alias, required vs optional, distinct capture/evidence, recorded copied/not copied/failed; 9 known keys, 1/1/1 recorded, 6 held. Does not access, ingest or verify real media or storage. |
| Video Edit Source Range Duration Reconcile | Same clip/revision source duration consistent across rows, positive length half-open integer-ms in/out, zero-in valid; check out-minus-in against independently recorded duration, 9 known required keys, 1 match, 1 mismatch, 7 held. No real editing or frame conversion. |
| Collectible Card Binder Pocket Occupancy | Exact synthetic binder/layout/page/pocket, consistent bounds and unique copy identity. 10 known keys, 1 occupied match, 1 explicit empty, 1 mismatch, 7 held. No real catalog, artwork, grade or trading. |
| Collectible Card Set Variant Copy Coverage | Exact set/base/variant/revision, target 1–2 and at most two explicit records, distinct owned copies and evidence, affirmative zero; 10 known keys, 1 match, 2 shortfall, 1 surplus, 6 held. No valuation, authentication or real catalogs. |
| Assessment Rubric Criterion Record Coverage | Fictional practice exercise, exact criterion/revision, positive max and independently entered nonnegative score; zero valid, blank held, explicit not scored. This limited workbook doesn't implement exemptions. 9 known keys, 5 recorded, 1 not scored, 3 held; coherent aggregate for Config A 7/20 and Config E 0/10. Record arithmetic only, never a real person's grades. |
| Gradebook Category Weight Allocation Audit | Fictional category config/version with exact required counts and matching observed weights, percentage points to two decimals; 9 known keys, 5 matched, 1 mismatch, 3 other held. Coherent synthetic examples 100.00/100, gap 0; 60/100, signed gap −40. No recommendation or grade calculation. |

Use a private XLSX copy, test synthetic edits first. White inputs and formula outputs are distinct; preserve formulas and chart ranges. Read each Start Here tab for supported limits. Unknown or missing evidence is not zero. Administrative omissions retain known logical denominator. Review flags do not attest to real facts or outcomes.

## QA and reproduction

Run `python build_sheets.py` (XlsxWriter), then `python verify_sheets.py` (openpyxl). Rebuilds alter binary metadata; preserve exact verified sources for native proof. Static QA checked 4,400 Tracker formulas, 252 authored sample cells, 33 KPI and 150 chart source/cache checks, zero axis and anchor bounds. [Visual dashboard previews](previews/) directly rendered from original XLSX sources, six inspected. [Native QA](NATIVE-QA.md): five exact synthetic imports, 15 isolated changes and restoration; 814/814 exact native formula-value comparison for source-range workbook. No LibreOffice result (unavailable after workspace reset). Native appearance unverified. No actual system access.
