# Batch 42 — exact-source native Google Sheets QA

Six exact XLSX source files were imported in a private synthetic QA workspace on 30 Dec 2026 IST, then tested with actual recalculation, conditional-format and chart metadata, independent reference expectations, restored input mutations and full baseline value comparison. Each imported file had the Start Here, Tracker and Dashboard tabs, one chart and conditional format rules. Native appearance was not inspected; direct local dashboard previews were individually inspected. No operational repair/customer/supplier records or live integrations.

| Workbook | Exact XLSX SHA-256 | Native scenarios (restored) | Exact Tracker + Dashboard formula value comparisons | Conditional format rules observed | Result |
|---|---|---:|---:|---:|---|
| [repair-accessory-custody-partition-audit](repair-accessory-custody-partition-audit.xlsx) | `a9d7a36ca4914a57af98f2435ba36acdf91587fce4de0ed3539ebcd19e9c3649` | 4 | 2,411 | 56 | PASS |
| [repair-revised-estimate-line-decision-crosswalk](repair-revised-estimate-line-decision-crosswalk.xlsx) | `fdb0276b3cf25e8ea0b1fe08a0da05a428a8bfbea10b0591254f8a52c55f9fd1` | 4 | 2,216 | 103 | PASS |
| [repair-two-receipt-hold-release-closure](repair-two-receipt-hold-release-closure.xlsx) | `17bd86cc2639a13cba32d2821419ebf2686780542bc0c5006edb5b77105de768` | 4 | 2,216 | 52 | PASS |
| [repair-two-ticket-reservation-release-closure](repair-two-ticket-reservation-release-closure.xlsx) | `1ceab61c8a85a9c1b9d2dc9a1d606ac40004263ee37c1e2519689592dd5561e8` | 3 | 1,813 | 52 | PASS |
| [repair-replacement-serial-alias-lineage-audit](repair-replacement-serial-alias-lineage-audit.xlsx) | `45cd2f681464c3c7a71940f8c0464e83474d8e2c1e2af0029e96082af1561f45` | 4 | 1,615 | 52 | PASS |
| [repair-two-wait-reason-exclusive-clock-audit](repair-two-wait-reason-exclusive-clock-audit.xlsx) | `01f138577ab24f94659a34bc91238c53465707e8c8c163d6292daea3ff767d69` | 5 | 2,016 | 52 | PASS |

**Aggregate:** 24 input mutation scenarios recalculated and restored, **12,287/12,287** formula cells matched including blank values and exact text after restoration. The source workbook verifier independently checked 12,200 Tracker formulas (200 preallocated rows each), 437 sample formula cells, 27 formula-backed KPI cells, 120 chart-value/cache comparisons, validation, chart title/axis/layout and structure, maximum formula length 4,002. Crosswalk independently recalculated **2,216** full formula cells using LibreOffice and matched. Original source files not overwritten by QA copies. All exact source previews rendered and reviewed locally.

## Adversarial examples

### repair-accessory-custody-partition-audit

Baseline dashboard: `[7,2,1,4,5]`; independently specified intermediate vector: `[1,0,3,0,0,0,4,0,0,2,0,1,0,0,2,1]`.
- Synthetic "L7" changed to 3: dashboard `[7,3,0,4,4]`, checked intermediate cells `[1,0,3,0,0,0,4,0,0,2,0,0,0,0,2,0]`; restored baseline; **PASS**.
- Synthetic "L6" changed to 3: dashboard `[7,1,2,4,6]`, checked intermediate cells `[0,0,3,1,0,0,3,1,0,2,0,1,0,0,2,1]`; restored baseline; **PASS**.
- Synthetic "H6" changed to "C1I*": dashboard `[7,1,1,5,6]`, checked intermediate cells `["","","","","","","","",0,2,0,1,0,0,2,1]`; restored baseline; **PASS**.
- Synthetic "H6" changed to "C1R0": dashboard `[7,1,1,5,6]`, checked intermediate cells `["","","","","","","","",0,2,0,1,0,0,2,1]`; restored baseline; **PASS**.

### repair-revised-estimate-line-decision-crosswalk

Baseline dashboard: `[7,3,4,4]`; independently specified intermediate vector: `["Unchanged accepted alignment","Changed fingerprint","Prior nonaccepted",1,1,0,1]`.
- Synthetic "Z6" changed to "FPB2": dashboard `[7,3,4,4]`, checked intermediate cells `["Unchanged accepted alignment","Unchanged accepted alignment","Prior nonaccepted",2,0,0,1]`; restored baseline; **PASS**.
- Synthetic "AF6" changed to "ACCEPTED": dashboard `[7,3,4,4]`, checked intermediate cells `["Unchanged accepted alignment","Changed fingerprint","Unchanged accepted alignment",2,1,0,0]`; restored baseline; **PASS**.
- Synthetic "L6" changed to "D": dashboard `[7,3,4,4]`, checked intermediate cells `["Unmatched current","Changed fingerprint","Prior nonaccepted",0,1,1,1]`; restored baseline; **PASS**.
- Synthetic "L6" changed to "A*": dashboard `[7,2,5,5]`, checked intermediate cells `["","","","","","",""]`; restored baseline; **PASS**.

### repair-two-receipt-hold-release-closure

Baseline dashboard: `[7,3,4,4]`; independently specified intermediate vector: `[14,4,9,3,2,1,2,"","","","","","",""]`.
- Synthetic "T7" changed to 3: dashboard `[7,4,3,3]`, checked intermediate cells `[14,4,9,3,2,1,2,14,4,10,2,2,0,2]`; restored baseline; **PASS**.
- Synthetic "T6" changed to 4: dashboard `[7,2,5,5]`, checked intermediate cells `["","","","","","","","","","","","","",""]`; restored baseline; **PASS**.
- Synthetic "M6" changed to "O1REL0": dashboard `[7,2,5,5]`, checked intermediate cells `["","","","","","","","","","","","","",""]`; restored baseline; **PASS**.
- Synthetic "S6" changed to "O1REL*": dashboard `[7,2,5,5]`, checked intermediate cells `["","","","","","","","","","","","","",""]`; restored baseline; **PASS**.

### repair-two-ticket-reservation-release-closure

Baseline dashboard: `[7,3,4,4]`; independently specified intermediate vector: `[13,3,1,4,9,"","","","",""]`.
- Synthetic "N7" changed to 6: dashboard `[7,4,3,3]`, checked intermediate cells `[13,3,1,4,9,14,0,6,6,8]`; restored baseline; **PASS**.
- Synthetic "G6" changed to 13: dashboard `[7,2,5,5]`, checked intermediate cells `["","","","","","","","","",""]`; restored baseline; **PASS**.
- Synthetic "P6" changed to "T1ISS0": dashboard `[7,2,5,5]`, checked intermediate cells `["","","","","","","","","",""]`; restored baseline; **PASS**.

### repair-replacement-serial-alias-lineage-audit

Baseline dashboard: `[7,2,1,1,3,5]`; independently specified intermediate vector: `[1,1,1,2,1,0,1,1,1,1,0,2]`.
- Synthetic "O7" changed to "L2MID": dashboard `[7,3,0,1,3,4]`, checked intermediate cells `[1,1,1,2,1,1,1,2,1,1,0,2]`; restored baseline; **PASS**.
- Synthetic "S8" changed to "L3NEW": dashboard `[7,3,1,0,3,4]`, checked intermediate cells `[1,1,1,2,1,0,1,1,1,1,1,2]`; restored baseline; **PASS**.
- Synthetic "K6" changed to "L1MID": dashboard `[7,1,2,1,3,6]`, checked intermediate cells `[0,1,1,1,1,0,1,1,1,1,0,2]`; restored baseline; **PASS**.
- Synthetic "J6" changed to "L1L2": dashboard `[7,1,1,1,4,6]`, checked intermediate cells `["","","","",1,0,1,1,1,1,0,2]`; restored baseline; **PASS**.

### repair-two-wait-reason-exclusive-clock-audit

Baseline dashboard: `[8,4,4,4]`; independently specified intermediate vector: `[30,20,20,30,70,100,30,40,0,30,70,100]`.
- Synthetic "O6" changed to 60: dashboard `[8,4,4,4]`, checked intermediate cells `[50,20,0,30,70,100,30,40,0,30,70,100]`; restored baseline; **PASS**.
- Synthetic "K6" changed to 60: dashboard `[8,4,4,4]`, checked intermediate cells `[0,40,0,60,40,100,30,40,0,30,70,100]`; restored baseline; **PASS**.
- Synthetic "N6" changed to "W1A": dashboard `[8,3,5,5]`, checked intermediate cells `["","","","","","",30,40,0,30,70,100]`; restored baseline; **PASS**.
- Synthetic "J6" changed to "W1*": dashboard `[8,3,5,5]`, checked intermediate cells `["","","","","","",30,40,0,30,70,100]`; restored baseline; **PASS**.
- Synthetic "M7" changed to "EAW1": dashboard `[8,2,6,6]`, checked intermediate cells `["","","","","","","","","","","",""]`; restored baseline; **PASS**.

These are exact tested source snapshots and bounded synthetic scenarios, not proof of every possible record or live workflow. Formula text and values are checked independently from native visual rendering; native visuals remain unverified. No approval, repair, diagnosis, actual inventory update, payment or customer communication was performed.

