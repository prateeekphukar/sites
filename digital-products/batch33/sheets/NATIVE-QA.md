# Batch 33 native formula QA

Six current exact source files tested privately in native Google Sheets. 23 isolated mutations with original values restored; 10,890 full baseline formula results matched in Tracker and Dashboard (numbers tolerance 1e−8, exact strings, blank normalized). Cohort formula shortened prior to release; revised source imported and independent alias duplication and outside-cohort late date mutated successfully. The other five XLSX sources stayed byte-for-byte unchanged. Local dashboard PNGs visually checked; native visual rendering unverified. Synthetic inputs only, no real refunds, payments, financial/accounting/tax/eligibility decisions.

## return-order-discount-largest-remainder-audit

- Source SHA-256: `eb62b701b25b5b4094d079a8693638f87b440736d906e3537e3d6ffe1e0a0e2e`
- Three tabs, 15 CF rules, one chart. Baseline KPI vector `[8,3,1,4,5]`; intermediate ranges `Y6:AL6, Y7:AL7, X6`: `[300,0,0,0,200,200,200,2,1,1,0,99,99,100,300,0,0,0,200,200,200,2,1,1,0,99,99,100,1]`.
- 3214/3214 full baseline formula values; 3/3 isolated mutations passed and restored:
  - `["K7","U7"]`: `[0,1]` → `[1,0]`; KPI `[8,4,0,4,4]`; intermediates `[300,0,0,0,200,200,200,2,1,1,0,99,99,100,300,0,0,0,200,200,200,2,1,1,0,99,99,100,1]`; restored baseline.
  - `"F6"`: `2` → `1`; KPI `[8,2,2,4,6]`; intermediates `[300,0,0,0,100,100,100,1,1,0,0,99,100,100,300,0,0,0,200,200,200,2,1,1,0,99,99,100,1]`; restored baseline.
  - `"A6"`: `"R1"` → `null`; KPI `[8,2,1,5,6]`; intermediates `["","","","","","","","","","","","","","",300,0,0,0,200,200,200,2,1,1,0,99,99,100,1]`; restored baseline.

## return-partial-quantity-cumulative-minor-unit-allocation

- Source SHA-256: `ee7c598c8ca920819db1e0d1a76b022773b204076dc2e77693364744227447ef`
- Three tabs, 15 CF rules, one chart. Baseline KPI vector `[7,3,1,3,4]`; intermediate ranges `U6:Z6, U7:Z7, T6`: `[33,100,67,100,0,0,33,100,67,100,0,0,1]`.
- 1614/1614 full baseline formula values; 3/3 isolated mutations passed and restored:
  - `"Q7"`: `66` → `67`; KPI `[7,4,0,3,3]`; intermediates `[33,100,67,100,0,0,33,100,67,100,0,0,1]`; restored baseline.
  - `"P6"`: `2` → `1`; KPI `[7,2,2,3,5]`; intermediates `[33,66,33,66,34,1,33,100,67,100,0,0,1]`; restored baseline.
  - `"A6"`: `"R1"` → `null`; KPI `[7,2,1,4,5]`; intermediates `["","","","","","",33,100,67,100,0,0,1]`; restored baseline.

## return-split-tender-origin-cap-audit

- Source SHA-256: `343c2472820198f236db603001a1221a46bbc3f4bc7a72df801ea126d980cc75`
- Three tabs, 17 CF rules, one chart. Baseline KPI vector `[7,2,2,3,5]`; intermediate ranges `S6:Z6, R6`: `[10,40,10,0,50,30,1,0,1]`.
- 2017/2017 full baseline formula values; 3/3 isolated mutations passed and restored:
  - `"I6"`: `20` → `10`; KPI `[7,3,1,3,4]`; intermediates `[10,40,0,0,50,20,1,1,1]`; restored baseline.
  - `"N6"`: `10` → `40`; KPI `[7,2,2,3,5]`; intermediates `[10,40,10,0,50,60,0,0,1]`; restored baseline.
  - `"A6"`: `"R1"` → `null`; KPI `[7,2,1,4,5]`; intermediates `["","","","","","","","",1]`; restored baseline.

## return-linked-ledger-compensation-reference-audit

- Source SHA-256: `ecde0f04af7a7281161fd43b4b2f970202fc40905a5d377ee735e911797118b2`
- Three tabs, 15 CF rules, one chart. Baseline KPI vector `[8,2,1,5,6]`; intermediate ranges `AF6:AI6, AF7:AI7, AE6`: `[100,20,120,40,100,20,120,40,1]`.
- 1214/1214 full baseline formula values; 4/4 isolated mutations passed and restored:
  - `"T6"`: `"S2L1"` → `"S1L1"`; KPI `[8,1,2,5,7]`; intermediates `[60,60,120,40,100,20,120,40,1]`; restored baseline.
  - `["Z7","AA7"]`: `[60,60]` → `[100,20]`; KPI `[8,3,0,5,5]`; intermediates `[100,20,120,40,100,20,120,40,1]`; restored baseline.
  - `"W6"`: `3` → `2`; KPI `[8,1,1,6,7]`; intermediates `["","","","",100,20,120,40,1]`; restored baseline.
  - `"A6"`: `"R1"` → `null`; KPI `[8,1,1,6,7]`; intermediates `["","","","",100,20,120,40,1]`; restored baseline.

## return-original-sale-cohort-unit-rate-reconcile

- Source SHA-256: `f1535a68cbab0313b6846dde6beced04cf3e348908cce8bc23c51210b760beba`
- Three tabs, 15 CF rules, one chart. Baseline KPI vector `[8,3,1,4,5]`; intermediate ranges `AK6:AO6, AK7:AO7, AK8:AO8, AJ6`: `[8,2,3,1,2500,8,2,3,1,2500,0,0,3,0,"",1]`.
- 1417/1417 full baseline formula values; 6/6 isolated mutations passed and restored:
  - `"H6"`: `30` → `40`; KPI `[8,2,2,4,6]`; intermediates `[8,3,3,0,3750,8,2,3,1,2500,0,0,3,0,"",1]`; restored baseline.
  - `["AF7","AG7"]`: `[5,6250]` → `[2,2500]`; KPI `[8,4,0,4,4]`; intermediates `[8,2,3,1,2500,8,2,3,1,2500,0,0,3,0,"",1]`; restored baseline.
  - `"AG8"`: `null` → `0`; KPI `[8,2,1,5,6]`; intermediates `[8,2,3,1,2500,8,2,3,1,2500,"","","","","",1]`; restored baseline.
  - `"A6"`: `"R1"` → `null`; KPI `[8,2,1,5,6]`; intermediates `["","","","","",8,2,3,1,2500,0,0,3,0,"",1]`; restored baseline.
  - `"U6"`: `20` → `45`; KPI `[8,3,1,4,5]`; intermediates `[8,2,3,1,2500,8,2,3,1,2500,0,0,3,0,"",1]`; restored baseline.
  - `"Q6"`: `"C1O1"` → `"C1O0"`; KPI `[8,2,1,5,6]`; intermediates `["","","","","",8,2,3,1,2500,0,0,3,0,"",1]`; restored baseline.

## return-cash-versus-noncash-recovery-reconcile

- Source SHA-256: `fafa250eee26b024729a1f051af9a9bae69ba8d24823f3ffd1eacae7593328a7`
- Three tabs, 15 CF rules, one chart. Baseline KPI vector `[7,3,1,3,4]`; intermediate ranges `S6:W6, S7:W7, S8:W8, R6`: `[1300,50,400,1250,850,1300,50,400,1250,850,0,50,100,-50,-150,1]`.
- 1414/1414 full baseline formula values; 4/4 isolated mutations passed and restored:
  - `"N7"`: `850` → `1250`; KPI `[7,4,0,3,3]`; intermediates `[1300,50,400,1250,850,1300,50,400,1250,850,0,50,100,-50,-150,1]`; restored baseline.
  - `"L6"`: `400` → `0`; KPI `[7,2,2,3,5]`; intermediates `[1300,50,0,1250,1250,1300,50,400,1250,850,0,50,100,-50,-150,1]`; restored baseline.
  - `"A6"`: `"R1"` → `null`; KPI `[7,2,1,4,5]`; intermediates `["","","","","",1300,50,400,1250,850,0,50,100,-50,-150,1]`; restored baseline.
  - `"L8"`: `100` → `0`; KPI `[7,2,2,3,5]`; intermediates `[1300,50,400,1250,850,1300,50,400,1250,850,0,50,0,-50,-50,1]`; restored baseline.


