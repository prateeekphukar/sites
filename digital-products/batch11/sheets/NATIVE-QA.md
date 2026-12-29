# Native Google Sheets sample check — 29 Dec 2026
The synthetic final Seed Batch Emergence Observation source workbook converted to a separate native QA copy. Three tabs, chart “Observed Emergence Fraction by Crop Group”, 15 conditional formatting rules, date/count validation verified. Tested exact synthetic inputs and restored all changes.

| Scenario | Assessable | Observed emerged | Sown assessable | Observed fraction | Held/not assessed | Future |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | 3 | 17 | 35 | 48.6% | 8 | 1 |
| H7 explicit zero → 5 | 3 | 22 | 35 | 62.9% | 8 | 1 |
| H7 restored to true zero | 3 | 17 | 35 | 48.6% | 8 | 1 |
| Cutoff C3 Jan15 → Jan2 | 0 | 0 | 0 | blank / not assessable | 11 | 4 |
| Cutoff restored | 3 | 17 | 35 | 48.6% | 8 | 1 |

Explicit zero observation showed 0%; missing observation showed “Not observed” with blank fraction; zero sown denominator held and blank. Exact imported formula behavior/metadata verified. Native visual rendering unverified. Independent LibreOffice Calc test of workshop allocation is separate verification. Other four native imports and independent engine calculations unverified. No actual garden advice/records, data connection, sharing change or external action.
