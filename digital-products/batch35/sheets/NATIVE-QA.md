# Batch 35 native formula QA

Six exact source files privately imported and recalculated in native Google Sheets. 21 isolated mutations restored; 9,891 full Tracker and Dashboard baseline formula values match (numeric tolerance 1e-8; blank normalized, exact strings). Native visual rendering unverified; all six direct local graphic dashboard previews checked. Synthetic independent bread record arithmetic only, no actual recipe or safety/feeding advice. Full-flour denominator may be positive when added flour is zero: the added-only diagnostic then remains blank, not zero; native baseline confirms. Held classifications agree by requirement; intermediate diagnostics can differ in availability across formats (e.g. signed invalid total in workbook vs withheld in prompt), not proof of actual preparation.

## bread-starter-hydration-substitution-equivalence-audit

- Source SHA-256: `9edfb8540c93798072f746bf08d44fcf86ddd1ac88cc2ec25406fe75b8ef074c`
- Three tabs, 16 CF rules and one chart. KPI baseline `[8,3,1,4,5]`; intermediate ranges R6:W6, R7:W7, Q6: `[100,70,100,200,270,370,100,70,100,200,270,370,1]`.
- 1614/1614 exact full formula values; 4/4 restored mutations:
  - `"K7"`: `300` → `270`; KPI `[8,4,0,4,4]`; intermediate `[100,70,100,200,270,370,100,70,100,200,270,370,1]`; restored baseline.
  - `"H6"`: `10000` → `5000`; KPI `[8,2,2,4,6]`; intermediate `[100,70,50,150,320,370,100,70,100,200,270,370,1]`; restored baseline.
  - `"F6"`: `170` → `171`; KPI `[8,2,1,5,6]`; intermediate `["","","","","","",100,70,100,200,270,370,1]`; restored baseline.
  - `"A6"`: `"R1"` → `null`; KPI `[8,2,1,5,6]`; intermediate `["","","","","","",100,70,100,200,270,370,1]`; restored baseline.

## bread-total-flour-basis-hydration-salt-audit

- Source SHA-256: `37964c4a1a13e93592aff26e715476ce994abd42ad21256c1dbf8fa85727fe95`
- Three tabs, 16 CF rules and one chart. KPI baseline `[8,3,1,4,5]`; intermediate ranges U6:Z6, U7:Z7, U8:Z8, T6: `[450,330,7333,200,7000,225,450,330,7333,200,7000,225,100,70,7000,0,"","",1]`.
- 1611/1611 exact full formula values; 3/3 restored mutations:
  - `"H6"`: `50` → `0`; KPI `[8,2,2,4,6]`; intermediate `[400,330,8250,225,7000,225,450,330,7333,200,7000,225,100,70,7000,0,"","",1]`; restored baseline.
  - `["M7","N7"]`: `[7000,225]` → `[7333,200]`; KPI `[8,4,0,4,4]`; intermediate `[450,330,7333,200,7000,225,450,330,7333,200,7000,225,100,70,7000,0,"","",1]`; restored baseline.
  - `"A6"`: `"R1"` → `null`; KPI `[8,2,1,5,6]`; intermediate `["","","","","","",450,330,7333,200,7000,225,100,70,7000,0,"","",1]`; restored baseline.

## bread-inverse-total-mass-percentage-closure-audit

- Source SHA-256: `7e41de3661caaead2e623eaeb2217932316a09a6ef2d6f934717ada42ef2c923`
- Three tabs, 16 CF rules and one chart. KPI baseline `[8,3,1,4,5]`; intermediate ranges T6:X6, T7:X7, S6: `[1000,700,20,80,1800,1000,700,20,80,1800,1]`.
- 1417/1417 exact full formula values; 3/3 restored mutations:
  - `"F6"`: `1800` → `1801`; KPI `[8,2,1,5,6]`; intermediate `["","","","","",1000,700,20,80,1800,1]`; restored baseline.
  - `["L7","M7"]`: `[80,20]` → `[20,80]`; KPI `[8,4,0,4,4]`; intermediate `[1000,700,20,80,1800,1000,700,20,80,1800,1]`; restored baseline.
  - `"A6"`: `"R1"` → `null`; KPI `[8,2,1,5,6]`; intermediate `["","","","","",1000,700,20,80,1800,1]`; restored baseline.

## bread-flour-class-including-starter-residual-audit

- Source SHA-256: `7e44a5d01ec0f614e22dd434859d5f9643da5c73aafae5437ec61d0717584db1`
- Three tabs, 18 CF rules and one chart. KPI baseline `[8,3,1,1,3,5]`; intermediate ranges S6:Y6, S8:Y8, R6: `[150,350,100,50,50,300,350,150,350,200,50,-50,300,250,1]`.
- 1818/1818 exact full formula values; 3/3 restored mutations:
  - `"H6"`: `100` → `200`; KPI `[8,2,1,2,3,6]`; intermediate `[150,350,200,50,-50,300,250,150,350,200,50,-50,300,250,1]`; restored baseline.
  - `"H8"`: `200` → `150`; KPI `[8,4,1,0,3,4]`; intermediate `[150,350,100,50,50,300,350,150,350,150,50,0,300,300,1]`; restored baseline.
  - `"A6"`: `"R1"` → `null`; KPI `[8,2,1,1,4,6]`; intermediate `["","","","","","","",150,350,200,50,-50,300,250,1]`; restored baseline.

## bread-two-stage-component-conservation-ledger

- Source SHA-256: `06a6d87884600deeb5828569cada50b10384a3fd6a1e77d5d30fd40e3dfac324`
- Three tabs, 16 CF rules and one chart. KPI baseline `[8,2,2,4,6]`; intermediate ranges AG6:AN6, AG7:AN7, AF6: `[130,90,110,110,0,0,0,0,130,90,110,110,10,0,0,0,1]`.
- 2017/2017 exact full formula values; 4/4 restored mutations:
  - `"O7"`: `120` → `130`; KPI `[8,3,1,4,5]`; intermediate `[130,90,110,110,0,0,0,0,130,90,110,110,0,0,0,0,1]`; restored baseline.
  - `"O6"`: `130` → `120`; KPI `[8,1,3,4,7]`; intermediate `[130,90,110,110,10,0,0,0,130,90,110,110,10,0,0,0,1]`; restored baseline.
  - `"T6"`: `40` → `131`; KPI `[8,1,2,5,7]`; intermediate `["","","","","","","","",130,90,110,110,10,0,0,0,1]`; restored baseline.
  - `"A6"`: `"R1"` → `null`; KPI `[8,1,2,5,7]`; intermediate `["","","","","","","","",130,90,110,110,10,0,0,0,1]`; restored baseline.

## bread-feed-ratio-integer-reserve-closure-audit

- Source SHA-256: `5cabb9b76e16df805636c26df957de3a49f585ab3245fe8498a581d7ac6dc16e`
- Three tabs, 16 CF rules and one chart. KPI baseline `[8,3,1,4,5]`; intermediate ranges V6:Z6, V7:Z7, U6: `[50,100,100,230,20,50,100,100,230,20,1]`.
- 1414/1414 exact full formula values; 4/4 restored mutations:
  - `"O7"`: `70` → `20`; KPI `[8,4,0,4,4]`; intermediate `[50,100,100,230,20,50,100,100,230,20,1]`; restored baseline.
  - `"F6"`: `250` → `251`; KPI `[8,2,1,5,6]`; intermediate `["","","","","",50,100,100,230,20,1]`; restored baseline.
  - `"J6"`: `180` → `200`; KPI `[8,2,2,4,6]`; intermediate `[50,100,100,250,0,50,100,100,230,20,1]`; restored baseline.
  - `"A6"`: `"R1"` → `null`; KPI `[8,2,1,5,6]`; intermediate `["","","","","",50,100,100,230,20,1]`; restored baseline.

