# Peedeefff | Batch 33 original return record arithmetic workbooks

Six formula-backed XLSX workbooks, each with 200 prepared Tracker records, color-coded inputs/derived fields, conditional formatting, input validation, original synthetic examples and a visual dashboard. All quantities are fictional minor units or unit counts, not actual payments.

| Workbook | Bounded arithmetic | Dashboard |
|---|---|---|
| [Largest remainder allocation](return-order-discount-largest-remainder-audit.xlsx) | Three line weights; exact remainder and explicit tie priority; compare line claims | [PNG](previews/return-order-discount-largest-remainder-audit.png) |
| [Cumulative partial quantities](return-partial-quantity-cumulative-minor-unit-allocation.xlsx) | First floor, later cumulative delta, residual conservation | [PNG](previews/return-partial-quantity-cumulative-minor-unit-allocation.png) |
| [Split tender origin cap](return-split-tender-origin-cap-audit.xlsx) | Separate synthetic-origin remaining caps and pooled diagnostic | [PNG](previews/return-split-tender-origin-cap-audit.png) |
| [Linked ledger compensation](return-linked-ledger-compensation-reference-audit.xlsx) | Link one compensating record to its exact synthetic original, verify net by identity plus combined | [PNG](previews/return-linked-ledger-compensation-reference-audit.png) |
| [Original-sale cohort unit rate](return-original-sale-cohort-unit-rate-reconcile.xlsx) | Original-sale denominator and linked returns by inclusive observation cutoff; outside-cohort and cohort-after-cutoff disjoint | [PNG](previews/return-original-sale-cohort-unit-rate-reconcile.png) |
| [Cash versus noncash recovery](return-cash-versus-noncash-recovery-reconcile.xlsx) | Signed fictional cash outflow and separately adjusted noncash arithmetic, not accounting treatment | [PNG](previews/return-cash-versus-noncash-recovery-reconcile.png) |

Keep local/private copies. Read Start Here for each bounded rule; all records must be complete. Unknown differs from zero. No actual transaction tracking, refund processing, account identifiers, provider-specific policy, legal, tax, accounting or financial advice. Dashboard PNGs depict original fictional input examples; no native visual claim. See [native QA](NATIVE-QA.md) for exact source hashes and independent test scope.

Reproduce with XlsxWriter and openpyxl installed: `python build_sheets.py`, then `python verify_sheets.py`. No marketplace publication or sales are implied.
