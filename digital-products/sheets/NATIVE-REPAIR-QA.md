# Native Google Sheets — corrected Batch01 workbooks

Seven exact revised source workbooks imported into private native Sheets with fictional records only. Each has three tabs, chart metadata and retained input validation; no native visual rendering verified. Exact hashes:

- 2027-resolution-milestones.xlsx e17c0083f10c77a8c496a465f08e729a339394402faf3b4c69058e67b2f269ba
- cash-movement-ledger.xlsx 33dedf6ef70c41338350b2d6d2e508d1ce8a66ed006b5882ccd952f9454d1745
- freelance-project-profitability.xlsx 2984d06522e536fc2bd8b4e30cbc05c65ca14a13f833382568aad5ecf124c8af
- invoice-follow-up-desk.xlsx 68e4ec041de001271fdf9ca172920845b65309693dbdfa0f488510344cccf595
- subscription-renewal-cost-planner.xlsx e753300316a17ea6e90dcbe49dd22e57d94c272663e28e10d13e01426be23a48
- weekly-habit-scorecard.xlsx 2e1d5bbd1fc3862523906123de971f326ca552b473dc14eaf5047f6aa4c54221
- weekly-time-budget-audit.xlsx 6342a61b44fb010f74622a83188f8c9cc8473396c78cf5249f0f295ce52db6fd

For the four arithmetic/reconciliation priority sheets, cleared Tracker A6 (A7 for invoice), added partial B204, left row205 fully blank, then restored. Independently cleared one numeric or date input and restored, then entered explicit numeric zero and restored. Cash E6, contribution F6, invoice D7 missing / F7 zero, time D6. Each missing identity and partial row held visibly; derived outputs blank, eligible totals/charts only, row205 blank. Results Dashboard C6:C10:

| Workbook | Baseline | ID + partial | Missing required input | Explicit zero | End |
|---|---|---|---|---|---|
| cash-movement-ledger | [1680,172,1508,0,5] | [480,172,308,2,4] | [480,172,308,1,4] | [480,172,308,0,5] | restored |
| freelance-project-profitability | [1110,450,0.40540540540540543,0,4] | [610,170,0.2786885245901639,2,3] | [610,170,0.2786885245901639,1,3] | [1110,630,0.5675675675675675,0,4] | restored |
| invoice-follow-up-desk | [2150,1350,750,0,4] | [1350,900,300,2,3] | [1350,900,300,1,3] | [2150,1700,1100,0,4] | restored |
| weekly-time-budget-audit | [38,39,1,0,5] | [26,29,3,2,4] | [26,29,3,1,4] | [38,29,-9,0,5] | restored |

Goal, habit and subscription exact-source results, missing A6 / D6 explicitly zero and final restoration, are stored in [sanitized QA results](native-qa-resolution-habit-subscriptions.json). All pass. Native chart source cells and metadata verified, not native visual display. One initial concurrent request was rate-limited; all synthetic inputs verified restored before the paced successful tests. Calc timed out, no Calc comparisons claimed. Source XLSX files unchanged during native tests.


## Dashboard design proof
Each of the seven exact revised source workbooks was rendered directly via a local spreadsheet renderer; the seven [dashboard previews](previews/) were visually checked against expected sample KPIs and chart inputs. These are local source-layout previews, not native visual verification. Display rounding follows the workbook number format.
