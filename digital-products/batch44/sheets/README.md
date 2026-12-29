# Salon resource record checks

Six original designed 200-row, formula-backed XLSX workbooks with Start Here, Tracker, Dashboard chart, conditional formatting, validation, independently evidenced fictional records, and meaningful held/claim-aligned outputs. Copy locally or import privately into Google Sheets. Scope is abstract record arithmetic; no live bookings and no actual service duration or treatment recommendations.

| Workbook | Distinct mechanism |
|---|---|
| [Three-phase staff/station occupancy](salon-three-phase-staff-vs-station-occupancy-audit.xlsx) | Compare declared continuous station span and independently declared released staff gap. |
| [Two-resource grid intersection](salon-two-resource-grid-slot-intersection-audit.xlsx) | Count complete abstract grid starts within both windows; empty endpoints if valid count zero. |
| [Three request/station matching](salon-three-request-distinct-station-matching-audit.xlsx) | Enumerate six permutations, count feasible and compare independently declared distinct assignment. |
| [Three-service precedence/parallel span](salon-three-service-precedence-parallel-span-audit.xlsx) | Sequential A to B and independent C, relative elapsed vs summed minutes, supplied claim comparison. |
| [Historical snapshot and override precedence](salon-duration-snapshot-override-precedence-audit.xlsx) | Declared current duration precedence kept separate from immutable historical record. |
| [Three addon included-minute closure](salon-three-addon-included-minute-closure-audit.xlsx) | Only eligible provided quantities; included minutes not counted again. |

[Native exact-source QA](NATIVE-QA.md), [direct local previews](previews/), [static verification](verification.json), [cross-format canonical results](../verify_cross_format.py). Regenerate with `python build_sheets.py` plus XlsxWriter and verify `python verify_sheets.py` plus openpyxl. Native visual appearance not verified. A number or arithmetic match does not guarantee service availability, actual staff deployment, legal obligation or safe treatment; no real calendar, client, employee, or owner data, scheduling/communication, pricing, medical or chemical procedure is performed. The two-workbook convenience bundle is not an additional type.
