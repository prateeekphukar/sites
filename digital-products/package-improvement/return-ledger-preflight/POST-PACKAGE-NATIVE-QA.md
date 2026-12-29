# Native Google Sheets — exact blank editions, post-package QA

2026-12-30 03:03 IST. Four separately imported private synthetic QA copies, exact final blank files. Populated the original source sample input rows only, compared cached expected formula outputs and dashboard C6:C10, then restored input ranges to empty. No real orders, payment activity, or customer data. Native visual appearance and Excel runtime not measured.

| Workbook | Initial/restored KPIs | Populated KPIs | Formula + KPI comparisons | CF rules | Chart metadata | Restore |
|---|---|---|---:|---:|---|---|
| return-split-tender-origin-cap-audit.xlsx | 0, 0, 0, 0, 0 | 7, 2, 2, 3, 5 | 75 | 17 | 1: Derived review quantities by group | PASS |
| return-partial-quantity-cumulative-minor-unit-allocation.xlsx | 0, 0, 0, 0, 0 | 7, 3, 1, 3, 4 | 61 | 15 | 1: Derived review quantities by group | PASS |
| return-cash-versus-noncash-recovery-reconcile.xlsx | 0, 0, 0, 0, 0 | 7, 3, 1, 3, 4 | 54 | 15 | 1: Derived review quantities by group | PASS |
| return-order-discount-largest-remainder-audit.xlsx | 0, 0, 0, 0, 0 | 8, 3, 1, 4, 5 | 133 | 15 | 1: Derived review quantities by group | PASS |

**323 formula/KPI comparisons matched** (75 + 61 + 54 + 133), across all four populated scenarios. All restored exact blank states. Chart metadata checked separately; no visual/native rendering claim. Source was preserved. These are arithmetic review records, not refund controls or authorization.
