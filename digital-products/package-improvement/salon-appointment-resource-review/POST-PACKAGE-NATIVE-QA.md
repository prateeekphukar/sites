# Post-package exact blank derivatives: native Google Sheets QA

30 Dec 2026 IST. Private synthetic imports of the four exact blank XLSX entries in immutable v1 buyer ZIP SHA-256 `64e9d6cae2486d6277e4b22eb76a926f02fb87b848b5e33053130ae5c9fcf6fc`. Package-time notes conservatively predate this test. Populated source fictional Tracker sample and the original date-input cells (attendance and waitlist only), compared to exact original baseline, restored blank input grids and date cells.

| Module | Initial | Populated expected and actual | Restored | CF rules | Result |
|---|---|---|---|---:|---|
| salon-two-resource-grid-slot-intersection-audit.xlsx | `[0,0,0,0,0]` | `[8,2,1,5,6]` | `[0,0,0,0,0]` | 49 | PASS, all inputs cleared |
| salon-three-phase-staff-vs-station-occupancy-audit.xlsx | `[0,0,0,0,0]` | `[7,1,1,5,6]` | `[0,0,0,0,0]` | 49 | PASS, all inputs cleared |
| appointment-attendance-outcome-audit.xlsx | `[0,null,0,0,0]` | `[3,0.3333333333333333,1,150,5]` | `[0,null,0,0,0]` | 39 | PASS, all inputs cleared |
| cancelled-slot-waitlist-match.xlsx | `[0,0,0]` | `[11,1,10]` | `[0,0,0]` | 39 | PASS, all inputs cleared |

All 54 values over initial, populated and restored snapshots matched (18 KPI values × 3; attendance undefined no-show rate explicitly blank, not 0%). Four exact blank source hashes verified by package manifest. No real data or booking activity, calendar connection, staff allocation or treatment. Native visual appearance and Excel runtime not verified.


Each exact native blank import also retained one chart: grid and occupancy derived review quantities by group, attendance recorded outcomes by service and waitlist matches vs holds by service. Conditional formatting metadata retained as in table. No native visual rendering claim.
