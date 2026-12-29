# Batch 43 — exact-source native Sheets QA

Six exact XLSX files were imported into a private synthetic QA workspace on 30 Dec 2026 IST. Actual recalculation, conditional formats/chart metadata, full formula-value readback and restoration compared to expected values. Each source chart preview rendered locally and inspected. Native visual appearance not verified. No actual book content, PDF, printing or other operations.

| Workbook | Exact source SHA-256 | Restored mutation scenarios | Exact formula comparisons | Native CF rules | Result |
|---|---|---:|---:|---:|---|
| [booklet-fixed-vs-minimal-signature-padding-audit](booklet-fixed-vs-minimal-signature-padding-audit.xlsx) | `608b526d6522eba2e5756442e2bc4af0b624d35c680f086a196744c096532aa6` | 4 | 2,611 | 49 | PASS |
| [booklet-saddle-sheet-four-position-claim-audit](booklet-saddle-sheet-four-position-claim-audit.xlsx) | `5fa84e126f2191a71f3fd1c0c8e8f3eec686383e00aa2eb59592337ff1e0dac2` | 5 | 2,011 | 50 | PASS |
| [booklet-three-section-side-parity-offset-audit](booklet-three-section-side-parity-offset-audit.xlsx) | `3963fa00c6401bbf913b2fca30a55928c8a912be89d464d4801904270c7e0763` | 4 | 3,211 | 49 | PASS |
| [booklet-three-leaf-two-pass-permutation-audit](booklet-three-leaf-two-pass-permutation-audit.xlsx) | `e6b97d0507eb9ef26815eaab916498d27e5f3b8536e28c975fbc8a8bb02d83aa` | 4 | 1,811 | 98 | PASS |
| [booklet-three-signature-complete-set-yield-audit](booklet-three-signature-complete-set-yield-audit.xlsx) | `84e409dcbbd0164f48826155ab5cd0657d1893120db907dcecdc5e83650d6934` | 4 | 3,011 | 53 | PASS |
| [booklet-six-position-visible-folio-prefix-audit](booklet-six-position-visible-folio-prefix-audit.xlsx) | `df968c53fe3eefb3c23bebd92bac771287b5a33747277794b45f0a15bb637d05` | 6 | 2,811 | 146 | PASS |

**27 restored scenarios, 15,466/15,466 full formula values independently compared (including blank and exact text).** 15,400 preallocated Tracker formula cells, 539 demo formula values, 30 KPIs, 72 chart value/cache checks, max formula length 5,179; charts and validation verified. Visible folio independently recalculated in LibreOffice: 2,811 full formula values, exact match. All workbooks preserved exact original source; private copies restored. Shared canonical valid/adversarial values were normalized across six output formats in [verify_cross_format.py](../verify_cross_format.py): 72 comparisons; no actual model/native Notion or n8n deployment. Claim matching is arithmetic only, not actual production readiness.

## Actual synthetic native mutations

### booklet-fixed-vs-minimal-signature-padding-audit

Baseline dashboard `[7,1,1,5,6]`, separately checked intermediate values `[2,5,3,40,3,10,48,11,12,2,5,3,40,3,10,48,11,12]`.
- Cell(s) "V7" set to 11: recalculated KPI `[7,2,0,5,5]`, intermediate `[2,5,3,40,3,10,48,11,12,2,5,3,40,3,10,48,11,12]`; restored baseline **PASS**.
- Cell(s) "L6" set to 10: recalculated KPI `[7,0,1,6,7]`, intermediate `["","","","","","","","","",2,5,3,40,3,10,48,11,12]`; restored baseline **PASS**.
- Cell(s) "I6" set to 32: recalculated KPI `[7,0,2,5,7]`, intermediate `[2,0,2,32,0,8,32,0,8,2,5,3,40,3,10,48,11,12]`; restored baseline **PASS**.
- Cell(s) "G6" set to "B1ID*": recalculated KPI `[7,0,1,6,7]`, intermediate `["","","","","","","","","",2,5,3,40,3,10,48,11,12]`; restored baseline **PASS**.

### booklet-saddle-sheet-four-position-claim-audit

Baseline dashboard `[7,1,1,5,6]`, separately checked intermediate values `[26,19,20,25,0,4,26,19,20,25,2,2]`.
- Cell(s) "M6" set to 1: recalculated KPI `[7,0,2,5,7]`, intermediate `[28,17,18,27,4,0,26,19,20,25,2,2]`; restored baseline **PASS**.
- Cell(s) "M6" set to 4: recalculated KPI `[7,0,1,6,7]`, intermediate `["","","","","","",26,19,20,25,2,2]`; restored baseline **PASS**.
- Cell(s) "Q6" set to 19: recalculated KPI `[7,0,1,6,7]`, intermediate `["","","","","","",26,19,20,25,2,2]`; restored baseline **PASS**.
- Cell(s) ["Q7","T7"] set to [26,19]: recalculated KPI `[7,2,0,5,5]`, intermediate `[26,19,20,25,0,4,26,19,20,25,0,4]`; restored baseline **PASS**.
- Cell(s) "G6" set to "B1ID*": recalculated KPI `[7,0,1,6,7]`, intermediate `["","","","","","",26,19,20,25,2,2]`; restored baseline **PASS**.

### booklet-three-section-side-parity-offset-audit

Baseline dashboard `[7,1,1,5,6]`, separately checked intermediate values `[1,3,5,0,6,7,1,9,12,2,13,9,1,3,5,0,6,7,1,9,12,2,13,9]`.
- Cell(s) "Z7" set to 9: recalculated KPI `[7,2,0,5,5]`, intermediate `[1,3,5,0,6,7,1,9,12,2,13,9,1,3,5,0,6,7,1,9,12,2,13,9]`; restored baseline **PASS**.
- Cell(s) "I6" set to 3: recalculated KPI `[7,0,2,5,7]`, intermediate `[0,3,5,0,6,7,1,9,12,1,13,9,1,3,5,0,6,7,1,9,12,2,13,9]`; restored baseline **PASS**.
- Cell(s) "P6" set to 0: recalculated KPI `[7,0,1,6,7]`, intermediate `["","","","","","","","","","","","",1,3,5,0,6,7,1,9,12,2,13,9]`; restored baseline **PASS**.
- Cell(s) "G6" set to "B1ID*": recalculated KPI `[7,0,1,6,7]`, intermediate `["","","","","","","","","","","","",1,3,5,0,6,7,1,9,12,2,13,9]`; restored baseline **PASS**.

### booklet-three-leaf-two-pass-permutation-audit

Baseline dashboard `[7,1,1,5,6]`, separately checked intermediate values `["C","B","A",3,0,"C","B","A",1,2]`.
- Cell(s) "R6" set to "SAME": recalculated KPI `[7,0,2,5,7]`, intermediate `["A","B","C",1,2,"C","B","A",1,2]`; restored baseline **PASS**.
- Cell(s) "U6" set to "D": recalculated KPI `[7,0,1,6,7]`, intermediate `["","","","","","C","B","A",1,2]`; restored baseline **PASS**.
- Cell(s) "U6" set to "B": recalculated KPI `[7,0,1,6,7]`, intermediate `["","","","","","C","B","A",1,2]`; restored baseline **PASS**.
- Cell(s) "G6" set to "B1ID*": recalculated KPI `[7,0,1,6,7]`, intermediate `["","","","","","C","B","A",1,2]`; restored baseline **PASS**.

### booklet-three-signature-complete-set-yield-audit

Baseline dashboard `[7,1,1,5,6]`, separately checked intermediate values `[6,4,5,4,1,2,0,1,0,1,0,6,4,5,4,1,2,0,1,0,1,0]`.
- Cell(s) "AD7" set to 4: recalculated KPI `[7,2,0,5,5]`, intermediate `[6,4,5,4,1,2,0,1,0,1,0,6,4,5,4,1,2,0,1,0,1,0]`; restored baseline **PASS**.
- Cell(s) "S6" set to 6: recalculated KPI `[7,0,1,6,7]`, intermediate `["","","","","","","","","","","",6,4,5,4,1,2,0,1,0,1,0]`; restored baseline **PASS**.
- Cell(s) "I6" set to 0: recalculated KPI `[7,0,2,5,7]`, intermediate `[6,4,5,4,0,2,0,1,0,0,0,6,4,5,4,1,2,0,1,0,1,0]`; restored baseline **PASS**.
- Cell(s) "G6" set to "B1ID*": recalculated KPI `[7,0,1,6,7]`, intermediate `["","","","","","","","","","","",6,4,5,4,1,2,0,1,0,1,0]`; restored baseline **PASS**.

### booklet-six-position-visible-folio-prefix-audit

Baseline dashboard `[7,1,1,5,6]`, separately checked intermediate values `[7,"BLANK",8,9,"BLANK",10,4,11,0,6,7,"BLANK",8,9,"BLANK",10,4,11,1,5]`.
- Cell(s) "Y7" set to 9: recalculated KPI `[7,2,0,5,5]`, intermediate `[7,"BLANK",8,9,"BLANK",10,4,11,0,6,7,"BLANK",8,9,"BLANK",10,4,11,0,6]`; restored baseline **PASS**.
- Cell(s) "Q6" set to 7: recalculated KPI `[7,0,2,5,7]`, intermediate `[7,"BLANK",8,9,"BLANK",10,4,11,1,5,7,"BLANK",8,9,"BLANK",10,4,11,1,5]`; restored baseline **PASS**.
- Cell(s) "P6" set to 2: recalculated KPI `[7,0,1,6,7]`, intermediate `["","","","","","","","","","",7,"BLANK",8,9,"BLANK",10,4,11,1,5]`; restored baseline **PASS**.
- Cell(s) "Q6" set to null: recalculated KPI `[7,0,1,6,7]`, intermediate `["","","","","","","","","","",7,"BLANK",8,9,"BLANK",10,4,11,1,5]`; restored baseline **PASS**.
- Cell(s) "G6" set to "B1ID*": recalculated KPI `[7,0,1,6,7]`, intermediate `["","","","","","","","","","",7,"BLANK",8,9,"BLANK",10,4,11,1,5]`; restored baseline **PASS**.
- Cell(s) "H7" set to "B1EV0": recalculated KPI `[7,0,0,7,7]`, intermediate `["","","","","","","","","","","","","","","","","","","",""]`; restored baseline **PASS**.

No source replacement or real-world printer action; all input values synthetic. Do not equate match with printed proof. No protected content, PDF loading, printer setup, operation, or live external actions performed.

