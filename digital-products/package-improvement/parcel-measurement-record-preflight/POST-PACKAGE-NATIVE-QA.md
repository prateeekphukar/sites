# Native Google Sheets — exact blank editions, post-package QA

30 Dec 2026 04:02 IST. Four exact byte-final blank XLSX imports into private synthetic review copies. Populated all original fictional sample input rows; compared formula outputs and Dashboard KPIs with original cached values. Restored inputs to empty and checked initial KPI state and chart metadata. No actual parcel, carrier, measurement device, shipping label, payment, rates, address, customer or dispute data. No native visual or Excel runtime claim.

| Workbook | Initial/restored KPIs returned | Populated KPIs | Formula+KPI comparisons | CF rules | Chart | Restore |
|---|---|---|---:|---:|---|---|
| parcel-outer-axis-grid-volume-claim-audit.xlsx | 0, 0, 0, 0, 0 | 7, 3, 1, 3, 4 | 61 | 16 | Derived review quantities by group | PASS |
| parcel-sorted-snapshot-axis-delta-audit.xlsx | 0, 0, 0, 0, 0, 0 | 8, 2, 1, 1, 4, 6 | 110 | 16 | Derived review quantities by group | PASS |
| parcel-sorted-axis-length-girth-audit.xlsx | 0, 0, 0, 0, 0 | 7, 3, 1, 3, 4 | 40 | 16 | Derived review quantities by group | PASS |
| parcel-volume-interval-threshold-audit.xlsx | 0, 0, 0, 0, 0 | 8, 4, 1, 3, 4 | 53 | 31 | Derived review quantities by group | PASS |

**264 formula/KPI comparisons matched (61 + 110 + 40 + 53)**. All four restored input ranges were verified empty, initial KPI range states matched; snapshot range response initially/restored returned five zeros (trailing zero omitted by the range response), and separate final CellData retrieval of B6:C11 confirmed all six derived KPI cells, including C11, are actual numeric zero. Chart metadata verified. Selected source literal comparisons escape wildcard criteria; not all wildcard entries are automatically rejected, use literal evidence aliases without wildcards. Original B38 source content and immutable buyer ZIP preserved. Supplementary native proof only.
