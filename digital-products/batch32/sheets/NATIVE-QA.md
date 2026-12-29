# Batch 32 native formula QA

Six final exact source workbooks imported into native Google Sheets. 18 isolated mutation/restoration scenarios (including multiple edits in single scenarios), 13,675 full baseline formula-value matches across every Tracker and Dashboard source formula. Numeric tolerance 1e−8, exact strings, normalized blank. Native visual appearance unverified; original local dashboard PNGs checked. Only synthetic recreational records, no real people, official records, staking/wagering, predictions or external game administration.

## club-two-leg-swapped-side-aggregate-audit

- Source SHA-256: `f336306093b5bd2dc6f740a589ac914ecc9bd203fa043b650301f1491a47f9d1`
- Three tabs, 46 native CF rules, one chart. Baseline KPI vector `[7,1,1,2,3,4]`; intermediate ranges `Y6:AC6, Y7:AC7, X6`: `[4,2,2,"Unequal totals","Team A",4,2,2,"Unequal totals","Team A",1]`.
- 1412/1412 baseline formula values; 3/3 isolated scenarios passed and restored:
  - `["T7","U7"]`: `[1,5]` → `[4,2]`; KPI `[7,2,0,2,3,3]`; intermediates `[4,2,2,"Unequal totals","Team A",4,2,2,"Unequal totals","Team A",1]`; restored baseline.
  - `"O6"`: `0` → `2`; KPI `[7,0,2,2,3,5]`; intermediates `[4,4,0,"Tie unresolved","",4,2,2,"Unequal totals","Team A",1]`; restored baseline.
  - `"A6"`: `"R1"` → `null`; KPI `[7,0,1,2,4,5]`; intermediates `["","","","","",4,2,2,"Unequal totals","Team A",1]`; restored baseline.

## club-tied-trio-mini-table-audit

- Source SHA-256: `35e4b63db296c8c2171486bd935ac5cdf810ea721e54316b3e83fce929ec00d3`
- Three tabs, 16 native CF rules, one chart. Baseline KPI vector `[7,3,1,3,4]`; intermediate ranges `AK6:AV6, AK7:AV7, AJ6`: `[3,3,1,2,3,2,3,-1,3,1,2,-1,3,3,1,2,3,2,3,-1,3,1,2,-1,1]`.
- 2814/2814 baseline formula values; 3/3 isolated scenarios passed and restored:
  - `["AE7","AF7","AG7"]`: `[3,-2,-1]` → `[2,-1,-1]`; KPI `[7,4,0,3,3]`; intermediates `[3,3,1,2,3,2,3,-1,3,1,2,-1,3,3,1,2,3,2,3,-1,3,1,2,-1,1]`; restored baseline.
  - `"O6"`: `3` → `2`; KPI `[7,2,2,3,5]`; intermediates `[3,2,1,1,3,2,2,0,3,1,2,-1,3,3,1,2,3,2,3,-1,3,1,2,-1,1]`; restored baseline.
  - `"A6"`: `"R1"` → `null`; KPI `[7,2,1,4,5]`; intermediates `["","","","","","","","","","","","",3,3,1,2,3,2,3,-1,3,1,2,-1,1]`; restored baseline.

## club-shared-competition-rank-reconcile

- Source SHA-256: `e73dacf463fdf2682c10f4378bc7a58974853da10315db5fca4f9201bfa6481d`
- Three tabs, 16 native CF rules, one chart. Baseline KPI vector `[7,3,1,3,4]`; intermediate ranges `AG6:AO6, AG7:AO7, AF6`: `[5,5,5,14,1,1,3,4,4,5,5,5,14,1,1,3,4,3,1]`.
- 2211/2211 baseline formula values; 3/3 isolated scenarios passed and restored:
  - `"Q7"`: `2` → `1`; KPI `[7,4,0,3,3]`; intermediates `[5,5,5,14,1,1,3,4,4,5,5,5,14,1,1,3,4,4,1]`; restored baseline.
  - `"I6"`: `10` → `9`; KPI `[7,2,2,3,5]`; intermediates `[4,5,5,14,3,1,2,4,2,5,5,5,14,1,1,3,4,3,1]`; restored baseline.
  - `"A6"`: `"R1"` → `null`; KPI `[7,2,1,4,5]`; intermediates `["","","","","","","","","",5,5,5,14,1,1,3,4,3,1]`; restored baseline.

## club-semifinal-final-participant-provenance

- Source SHA-256: `14c5113ae4e7199474add48e45a4513317f2f46d0879e0e2aa6d162427330503`
- Three tabs, 46 native CF rules, one chart. Baseline KPI vector `[7,2,2,3,5]`; intermediate ranges `U6:W6, U7:W7, T6`: `["A","D",2,"A","D",1,1]`.
- 1011/1011 baseline formula values; 3/3 isolated scenarios passed and restored:
  - `"Q7"`: `"C"` → `"D"`; KPI `[7,3,1,3,4]`; intermediates `["A","D",2,"A","D",2,1]`; restored baseline.
  - `"J6"`: `2` → `1`; KPI `[7,1,2,4,6]`; intermediates `["","","","A","D",1,1]`; restored baseline.
  - `"A6"`: `"R1"` → `null`; KPI `[7,1,2,4,6]`; intermediates `["","","","A","D",1,1]`; restored baseline.

## club-three-team-bye-round-partition-audit

- Source SHA-256: `e953cbf618d69fbf7cfd9e07e076075bde6d6416c6fc9968aae99232989e0a89`
- Three tabs, 16 native CF rules, one chart. Baseline KPI vector `[7,3,1,1,2,4]`; intermediate ranges `X6:AI6, X7:AI7, W6`: `[1,1,1,1,1,1,3,3,3,2,2,2,1,1,1,1,2,0,2,3,1,2,2,2,1]`.
- 2815/2815 baseline formula values; 3/3 isolated scenarios passed and restored:
  - `"L7"`: `"B"` → `"C"`; KPI `[7,4,0,1,2,3]`; intermediates `[1,1,1,1,1,1,3,3,3,2,2,2,1,1,1,1,1,1,3,3,3,2,2,2,1]`; restored baseline.
  - `["R10","S10","T10"]`: `["A","B","C"]` → `["B","C","A"]`; KPI `[7,4,1,0,2,3]`; intermediates `[1,1,1,1,1,1,3,3,3,2,2,2,1,1,1,1,2,0,2,3,1,2,2,2,1]`; restored baseline (this scenario specifically compares KPI; other scenarios test changed row intermediates)
  - `"A6"`: `"R1"` → `null`; KPI `[7,2,1,1,3,5]`; intermediates `["","","","","","","","","","","","",1,1,1,1,2,0,2,3,1,2,2,2,1]`; restored baseline.

## club-four-player-rotating-partner-audit

- Source SHA-256: `ab136e5fe42e55ad4ae40bd83ef0d51bda95a6fb1d5a641ed02d279cca5fefd1`
- Three tabs, 16 native CF rules, one chart. Baseline KPI vector `[7,3,1,1,2,4]`; intermediate ranges `AB6:AP6, AB7:AP7, AA6, AB10:AP10`: `[1,1,1,1,1,1,2,2,2,2,2,2,3,6,6,2,1,0,0,1,2,1,2,3,3,2,1,3,2,2,1,"","","","","","","","","","","","",2,"",""]`.
- 3412/3412 baseline formula values; 3/3 isolated scenarios passed and restored:
  - `["V7","W7","X7"]`: `["B","C","D"]` → `["D","B","C"]`; KPI `[7,4,0,1,2,3]`; intermediates `[1,1,1,1,1,1,2,2,2,2,2,2,3,6,6,1,1,1,1,1,1,2,2,2,2,2,2,3,6,6,1,"","","","","","","","","","","","",2,"",""]`; restored baseline.
  - `"L10"`: `"A"` → `"B"`; KPI `[7,4,1,0,2,3]`; intermediates `[1,1,1,1,1,1,2,2,2,2,2,2,3,6,6,2,1,0,0,1,2,1,2,3,3,2,1,3,2,2,1,1,1,1,1,1,1,2,2,2,2,2,2,3,6,6]`; restored baseline.
  - `"A6"`: `"R1"` → `null`; KPI `[7,2,1,1,3,5]`; intermediates `["","","","","","","","","","","","","","","",2,1,0,0,1,2,1,2,3,3,2,1,3,2,2,1,"","","","","","","","","","","","",2,"",""]`; restored baseline.


