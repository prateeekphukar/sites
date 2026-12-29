# Post-package exact-source native review checklist QA
30 Dec 2026 IST. Imported the exact 18-check XLSX from the v1 buyer ZIP into a private synthetic QA copy. This supplements the packaging-time verification in the immutable ZIP (whose conservative notes predate this native test).

| Practice edit | Actual row state | Summary (total, Pass, N/A, Held, Open) |
|---|---|---|
| Baseline | Open | 18, 0, 0, 0, 18 |
| D6 Pass; E6 blank | Held missing evidence | 18, 0, 0, 1, 17 |
| D6 Pass; E6 SRC1 | Pass recorded | 18, 1, 0, 0, 17 |
| Restore D6/E6 blank | Open | 18, 0, 0, 0, 18 |

All observed values matched independently expected results and original inputs were restored. The source spreadsheet contains one native conditional-format rule. No actual business data, client contact or invoice was created. Native visual appearance not verified; six blank workbook derivatives remain static-verified only. This verifies two controlled synthetic edit paths, not all possible user inputs.
