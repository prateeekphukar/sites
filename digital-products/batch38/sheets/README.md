# Parcel measurement record arithmetic workbooks

Six original designed XLSX templates with three tabs, 200 prepared rows, graphic dashboards, formula-backed charts, validation, and synthetic examples. Enter explicit records and compare the independent claims to the derived arithmetic. Review held records. Zero is distinct from blank.

- [Per-axis grid volume](parcel-outer-axis-grid-volume-claim-audit.xlsx)
- [Piece versus grouped maximum](parcel-piece-vs-group-max-claim-audit.xlsx)
- [Sorted-axis length plus girth](parcel-sorted-axis-length-girth-audit.xlsx)
- [Volume interval threshold classification](parcel-volume-interval-threshold-audit.xlsx)
- [Parent/child gross aggregation](parcel-parent-child-gross-aggregation-audit.xlsx)
- [Orientation-independent snapshot deltas](parcel-sorted-snapshot-axis-delta-audit.xlsx)

Local [dashboard previews](previews/) and [native formula QA](NATIVE-QA.md). No actual shipment, measurement verification, carrier rates/fees/rules, label, reimbursement, dispute, booking, packaging, load capacity or operational guidance. Native chart rendering not inspected. Build with `python build_sheets.py` (XlsxWriter); verify with `python verify_sheets.py` (openpyxl). Native QA was run in isolated private synthetic copies and recorded separately.
