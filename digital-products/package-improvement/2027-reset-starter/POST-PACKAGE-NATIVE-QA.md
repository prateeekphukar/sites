# Native Google Sheets — exact blank editions post-package QA

30 Dec 2026 03:32 IST. Three exact final blank XLSX files imported into private synthetic QA copies. Populated all original source synthetic sample input rows, compared original cached tracker formula and KPI results, restored all test cells. Then ran controlled zero versus missing-identity scenarios with single sample row 6 and restored again. No personal plans or account changes. Native visual appearance and Excel runtime not measured.

| Workbook | Initial/restored KPIs | Populated KPIs | Formula/KPI comparisons | CF rules | Chart | Result |
|---|---|---|---:|---:|---|---|
| 2027-resolution-milestones.xlsx | 0, 0, blank, 0, 0 | 5, 1, 0.44666666666666666, 0, 5 | 15 | 1 | Verified rows — at a glance | PASS |
| weekly-habit-scorecard.xlsx | 0, 0, blank, 0, 0 | 6, 3, 0.8079365079365081, 0, 6 | 17 | 1 | Verified rows — at a glance | PASS |
| weekly-time-budget-audit.xlsx | 0, 0, 0, 0, 0 | 38, 39, 1, 0, 5 | 15 | 1 | Verified rows — at a glance | PASS |

**47 formula/KPI comparisons matched** (15 + 17 + 15). Blank goal/habit rate stayed empty when no valid records. Three exact initial states restored.

| Workbook | Explicit zero D6 KPIs / row result | Missing A6 KPIs / row result | Restored |
|---|---|---|---|
| 2027-resolution-milestones.xlsx | 1, 0, 0, 0, 1 / 0; Valid | 0, 0, blank, 1, 0 / blank; Held missing resolution | 0, 0, blank, 0, 0; PASS |
| weekly-habit-scorecard.xlsx | 1, 0, 0, 0, 1 / 0; Valid | 0, 0, blank, 1, 0 / blank; Held missing date | 0, 0, blank, 0, 0; PASS |
| weekly-time-budget-audit.xlsx | 12, 0, -12, 0, 1 / -12; Valid | 0, 0, 0, 1, 0 / blank; Held missing date | 0, 0, 0, 0, 0; PASS |

Six additional scenario checks verified explicit zero versus missing key; all returned to blank-state baseline. In time-budget case explicit zero actual hours is a valid −12 variance, but missing date holds record with derived variance blank. Undefined average remains blank rather than zero. All originally tested input rows were restored, chart metadata verified, native appearance not represented. Supplementary proof outside immutable buyer ZIP. Notion CSV/MD and Obsidian note files were not imported into native apps and do not automatically connect to these Sheets.

## Portable alternatives structure

All three original Notion data.csv files had exactly two synthetic sample rows with consistent widths (8/9/9 fields), and the new blank-data.csv files contain the corresponding exact header and no data rows. Notion import/runtime not verified. All three original Obsidian YAML frontmatters parse with unchanged template IDs and draft status. The Yearly Compass source includes a wiki-link with a display-title spelling different from the slug filename; the final guide explicitly advises retargeting the link to the user's actual review note or renaming a copied file. This is structural proof, not a native app link or synchronization test.
