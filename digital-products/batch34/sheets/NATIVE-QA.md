# Batch 34 native formula QA

Six exact source files privately imported and recalculated in native Google Sheets. 19 isolated mutations restored; 10,293 full Tracker and Dashboard baseline formula values match (numeric tolerance 1e-8; blank normalized, exact strings). Native visual rendering unverified; all six direct local graphic dashboard previews checked. The checkerboard full-read alignment was corrected to start at A1 instead of the cropped used range; no workbook change. Precut read initially rate-limited; backed off, reran on the same copy and confirmed baseline and all mutations restored. Synthetic arithmetic only; no actual quilt pattern or fabrication/purchase action.

## quilt-block-grid-checkerboard-parity-audit

- Source SHA-256: `2d4401775e650cc7bc958ea9ac21b9baf659b21fbf2feddd8ac1b0dc8026d7b8`
- Three tabs, 16 CF rules and one chart. KPI baseline `[8,4,1,3,4]`; intermediate ranges Q6:U6, Q7:U7, P6: `[15,8,7,7,8,15,8,7,7,8,1]`.
- 1411/1411 exact full formula values; 3/3 restored mutations:
  - `"H6"`: `"B"` → `"A"`; KPI `[8,3,2,3,5]`; intermediate `[15,8,7,8,7,15,8,7,7,8,1]`; restored baseline.
  - `["I7","J7"]`: `[8,7]` → `[7,8]`; KPI `[8,5,0,3,3]`; intermediate `[15,8,7,7,8,15,8,7,7,8,1]`; restored baseline.
  - `"A6"`: `"R1"` → `null`; KPI `[8,3,1,4,5]`; intermediate `["","","","","",15,8,7,7,8,1]`; restored baseline.

## quilt-sashing-segment-cornerstone-count-audit

- Source SHA-256: `1d5b4e9a8e83a4c17dfc22583cf2244a6b226286557fe55268331c7d3f3f50d8`
- Three tabs, 16 CF rules and one chart. KPI baseline `[8,4,1,3,4]`; intermediate ranges Q6:T6, Q7:T7, P6: `[8,9,6,17,8,9,6,17,1]`.
- 1214/1214 exact full formula values; 3/3 restored mutations:
  - `"F6"`: `3` → `1`; KPI `[8,3,2,3,5]`; intermediate `[0,3,0,3,8,9,6,17,1]`; restored baseline.
  - `["H7","I7"]`: `[9,8]` → `[8,9]`; KPI `[8,5,0,3,3]`; intermediate `[8,9,6,17,8,9,6,17,1]`; restored baseline.
  - `"A6"`: `"R1"` → `null`; KPI `[8,3,1,4,5]`; intermediate `["","","","",8,9,6,17,1]`; restored baseline.

## quilt-sequential-border-dimension-provenance

- Source SHA-256: `80d2157bc5b8243a41bbfc8b75695f9999ed985fb663f704cce38b6c08a50029`
- Three tabs, 16 CF rules and one chart. KPI baseline `[7,2,2,3,5]`; intermediate ranges Z6:AG6, Z7:AG7, Y6: `[1030,870,1050,930,0,0,0,0,1030,870,1050,930,10,0,0,0,1]`.
- 2017/2017 exact full formula values; 3/3 restored mutations:
  - `"L7"`: `1020` → `1030`; KPI `[7,3,1,3,4]`; intermediate `[1030,870,1050,930,0,0,0,0,1030,870,1050,930,0,0,0,0,1]`; restored baseline.
  - `"H6"`: `10` → `20`; KPI `[7,1,3,3,6]`; intermediate `[1040,870,1060,930,10,0,10,0,1030,870,1050,930,10,0,0,0,1]`; restored baseline.
  - `"A6"`: `"R1"` → `null`; KPI `[7,1,2,4,6]`; intermediate `["","","","","","","","",1030,870,1050,930,10,0,0,0,1]`; restored baseline.

## quilt-backing-panel-join-overlap-axis-audit

- Source SHA-256: `f542c333af5afb946c3feb9a7527ca1995acebe755934c2cf51ea0e405f89005`
- Three tabs, 18 CF rules and one chart. KPI baseline `[8,2,1,2,3,6]`; intermediate ranges AA6:AH6, AA7:AH7, AA8:AH8, Z6: `[1150,900,1150,900,0,0,0,0,1150,900,1151,900,-1,0,0,0,1150,900,1150,901,0,-1,0,-20,1]`.
- 2018/2018 exact full formula values; 4/4 restored mutations:
  - `"Q7"`: `1151` → `1150`; KPI `[8,3,1,1,3,5]`; intermediate `[1150,900,1150,900,0,0,0,0,1150,900,1150,900,0,0,0,0,1150,900,1150,901,0,-1,0,-20,1]`; restored baseline.
  - `"T8"`: `920` → `900`; KPI `[8,2,0,3,3,6]`; intermediate `[1150,900,1150,900,0,0,0,0,1150,900,1151,900,-1,0,0,0,1150,900,1150,901,0,-1,0,0,1]`; restored baseline.
  - `"O6"`: `20` → `21`; KPI `[8,1,2,2,3,7]`; intermediate `[1149,900,1150,900,-1,0,-1,0,1150,900,1151,900,-1,0,0,0,1150,900,1150,901,0,-1,0,-20,1]`; restored baseline.
  - `"A6"`: `"R1"` → `null`; KPI `[8,1,1,2,4,7]`; intermediate `["","","","","","","","",1150,900,1151,900,-1,0,0,0,1150,900,1150,901,0,-1,0,-20,1]`; restored baseline.

## quilt-binding-closed-loop-join-length-reconcile

- Source SHA-256: `bd9964f2b57669ba814640ec60b947242468df4f8a3179c833a6f2e809173282`
- Three tabs, 17 CF rules and one chart. KPI baseline `[8,3,1,1,3,5]`; intermediate ranges S6:X6, S7:X7, R6: `[5,4,1000,1015,1000,0,5,4,1000,1015,1000,0,1]`.
- 1615/1615 exact full formula values; 3/3 restored mutations:
  - `"K7"`: `1015` → `1000`; KPI `[8,4,0,1,3,4]`; intermediate `[5,4,1000,1015,1000,0,5,4,1000,1015,1000,0,1]`; restored baseline.
  - `"J6"`: `15` → `16`; KPI `[8,2,2,1,3,6]`; intermediate `[5,4,995,1011,1000,-5,5,4,1000,1015,1000,0,1]`; restored baseline.
  - `"A6"`: `"R1"` → `null`; KPI `[8,2,1,1,4,6]`; intermediate `["","","","","","",5,4,1000,1015,1000,0,1]`; restored baseline.

## quilt-precut-bundle-integer-yield-reconcile

- Source SHA-256: `fc9bc557353a2e75a777d513600019315d7cff6c5e2ee74d9705c5ad95aee284`
- Three tabs, 17 CF rules and one chart. KPI baseline `[8,3,1,1,3,5]`; intermediate ranges Z6:AG6, Z7:AG7, Y6: `[5,3,4,3,5,0,5,0,5,3,4,3,5,0,5,1,1]`.
- 2018/2018 exact full formula values; 3/3 restored mutations:
  - `"O7"`: `4` → `3`; KPI `[8,4,1,0,3,4]`; intermediate `[5,3,4,3,5,0,5,0,5,3,4,3,5,0,5,0,1]`; restored baseline.
  - `"J6"`: `9` → `12`; KPI `[8,2,2,1,3,6]`; intermediate `[5,4,4,4,3,0,1,0,5,3,4,3,5,0,5,1,1]`; restored baseline.
  - `"A6"`: `"R1"` → `null`; KPI `[8,2,1,1,4,6]`; intermediate `["","","","","","","","",5,3,4,3,5,0,5,1,1]`; restored baseline.

