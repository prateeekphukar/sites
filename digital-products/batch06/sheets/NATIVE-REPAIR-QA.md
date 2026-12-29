# Native Google Sheets check — missing administrative alias correction

Six exact revised original XLSX workbooks imported to private native Google Sheets with entirely synthetic sample inputs. Each had three tabs, one chart and validation intact; conditional rules: 42 for acceptance, 21 for each other workbook. Native visual rendering not inspected.

For each, the synthetic A6 alias was cleared, B204 was set to valid category Other without a row alias, and row 205 left wholly empty. Native effective values were read before and after restoration. Each calculated status in populated rows 6 and 204 was `Review missing row ID`; completely empty row 205 remained blank. The original demo alias was restored and B204 cleared. All baseline metrics restored. No real records or user account changes.

| Exact source | SHA-256 | Dashboard C6:C8 baseline → mutation → restore |
|---|---|---|
| acceptance-defect-retest-coverage.xlsx | ab2c3c22df708fa8c9e85b0c8a6582a2974d22d8f0e28e6f68e3b23f6eff0e71 | [6,1/3,5] → [7,1/7,7] → [6,1/3,5] |
| change-impact-dependency-review-matrix.xlsx | 7bfb8297e20f9edfe0f75a062d670e5111a0f607ae53748a6e11b686e95e2966 | [7,1,4] → [8,0,5] → [7,1,4] |
| client-feedback-conflict-resolution-log.xlsx | d1ee8f18f05d996629b001c2c58c1a9a91c842d9da6678ecb721f9534929dcf9 | [6,1,5] → [7,0,7] → [6,1,5] |
| handoff-exception-remediation-gate.xlsx | 1444e488b7289cc07933f678a5cbef6c694832ff973638d803282349cfd7fef9 | [5,4,2] → [6,6,3] → [5,4,2] |
| scope-baseline-delta-review.xlsx | 2978985e41b16abdc97f90b0f5e695e45f706beee088478f51887e5e5ccf51b4 | [38,2,15] → [38,-2,19] → [38,2,15] |
| support-policy-evidence-escalation-review.xlsx | 5f7780b7fa417c2e8d83702bf254098fec55a5ab2ce5d0acb9fbe40fe12f2456 | [5,4,1] → [6,6,1] → [5,4,1] |

Acceptance H6/H204 `Missing current evidence`, H205 blank: no passing evidence from a missing logical row alias. Recorded criterion row remains in the reviewed-row denominator; not a claim that the missing alias represents a particular unique criterion.

Handoff chart source Documentation changed from cleared/unresolved [1,1] to [0,2], Other [0,0]→[0,1]. Support Refunds [1,0]→[0,1], Other [0,1]→[0,2]. Both charts' original source values restored. Scope raw/approved/held signed delta K6:M6 [4,4,0]→[4,0,4], K204:M204 and K205:M205 all blank; Web chart [4,7]→[0,11] and restored. Additional stale approved proposal J6 prop-v2→prop-v1 caused K6:M6 [4,0,4], `Review approval version` and [38,-2,19]; restore prop-v2 gives baseline.

All original baseline stored sample values, source Dashboard/chart XML, styles, validation and all ZIP members except Tracker XML were byte-identical to prior workbooks. 2,000 revised Tracker cells; staged generator reproduces all 2,074 formulas and sample values. Original verifier checks 63 sample cells and 18 dashboard values; passed. Local Calc mutation attempt canceled without proof; native mutations above are actual independently evaluated engine evidence. Source files unchanged during native QA; no proof of every possible malformed input, native visual display or real-world authority, safety, completion or approval.

## Direct local visual previews (29 Dec 2026)

All six exact corrected source XLSX files above were directly rendered into local Dashboard PNGs and visually inspected. No XLSX bytes, formula values or chart definitions changed. All visible KPI and chart values matched independently checked original native baseline KPI values and stored chart source/cache values; all charts legible.

| Source | Chart category sequence | First series | Second series |
|---|---|---|---|
| acceptance | UI/API/Export/Other | 1/1/0/0 | 1/1/2/0 |
| dependency | IT/Data/Design/Operations/Web/Other | 1/0/0/0/0/0 | 1/2/1/1/1/0 |
| feedback | Layout/Copy/Behavior/Other | 1/0/0/0 | 1/2/2/0 |
| handoff | Documentation/Access/Deployment/Training/Other | 1/0/0/0/0 | 1/1/1/1/0 |
| scope | Web/Data/Design/Other | 4/0/-2/0 | 7/4/4/0 |
| support | Refunds/Exchanges/Accounts/Delivery/Other | 1/0/0/0/0 | 0/1/1/1/1 |

Six direct previews in [previews/](previews/) are local rendering evidence, not native Google Sheets screenshots. This does not increase template or product-type totals. All exact source SHA-256 hashes above confirmed unchanged after this visual check.
