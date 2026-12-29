# Native Google Sheets sample check — 29 Dec 2026

Converted the original synthetic Report Source Freshness Cutoff Gate workbook into a separate native QA copy. Three tabs, chart “Recorded Freshness by Source Group”, 15 conditional formatting rules and numeric/list validation verified. All fictional test edits were restored.

| Scenario | Required rows | Fresh required | Stale / held | Fresh fraction | Optional rows |
| --- | ---: | ---: | ---: | ---: | ---: |
| Initial | 9 | 2 | 7 | 22.2% | 1 |
| Tracker D7 max age 24→25 hours | 9 | 3 | 6 | 33.3% | 1 |
| Restored D7 | 9 | 2 | 7 | 22.2% | 1 |
| All ten source scopes Optional | 0 | 0 | 0 | blank/not assessable | 10 |
| Original scopes restored | 9 | 2 | 7 | 22.2% | 1 |

The exact 24-hour case and zero-hour age at zero threshold both matched, 24.0167 hours at threshold 24 was stale. Native recalculation and metadata checked; no native rendered visuals. Independent LibreOffice Calc test for the membership dues workbook (417 formula cells) is a separate proof level. The other four workbooks have local structural and cached-value verification, no native import or independent engine claim.

No live data connections, account actions, sharing changes or real source refreshes were involved.
