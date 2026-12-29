# Post-package exact blank derivatives: Google Sheets synthetic QA
30 Dec 2026 IST. The two exact blank workbooks contained in the verified v1 ZIP (SHA256 a56fe3d58864c1ed770cdb2418fb459cc843a2b943388798eff330581c802c35) were imported into two private synthetic QA copies. Their buyer-pack notes conservatively predate this check. Exact blank asset hashes:
- Path collision: 3bd263b31dba31ef66aebe290020bac7f0f5a4ec369ff9af9bc4e5c688776dd3
- Byte budget: 3efd18c1bc218deba62e3d6926e1a5a8aad249e6391762654f17179f814f01fb

| Test | Baseline | Populate exact original fictional Tracker sample input rows 6–15 | Restore blank |
|---|---|---|---|
| Portable path | [0,0,0,0,0] | [9,6,2,4,7] (expected exact source baseline) | [0,0,0,0,0] |
| Attachment byte budget | [0,0,0,0,0] | [8,5,1,2,3] (expected exact source baseline) | [0,0,0,0,0] |

All 20 KPI comparisons of populated and restored snapshots passed; initial blank 10 KPI values zero; both tested input ranges confirmed cleared. Conditional formatting rule counts 84 and 28. Original source values and untouched ZIP members were independently verified, native visual appearance and Excel runtime not verified. No real customer data, buyer journey or marketplace limits checked.

Additional buyer first-use verification: extracted the exact final ZIP into an empty local folder, ran its included Node suite (100/100), and reran both held JSON cases from the extracted code directory. Both returned byte-equivalent JSON data to the supplied worked-result files. Native chart metadata recovered for both blank derivatives (Canonical destinations and collision rows; Derived review quantities by group). Native visuals not checked.
