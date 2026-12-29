# Batch 30 native formula QA

Six current exact workbooks imported into native Google Sheets with recalculation, metadata and isolated mutation/restoration checks. All 23,273 baseline formula results across Tracker and Dashboard compared to the independently authored cached results (strings exact, numeric tolerance 1e−8, blank normalized). Original local source dashboard PNGs only, native visual unverified. No real data.

Final exact workbook sources, 21 isolated scenarios (including one four-cell edit), six full-value checks, every mutation restored. Initial crossword crossing comparison found incorrect cache for expected crossing; fixed and reimported. Start-numbering chart revised to compare actual matched count to expected entries; exact final source reimported. Bingo and Sudoku initial long review formulas shortened before final tests; lowercase, punctuation and invalid clue tests confirm strict gate. No IDs from private test copies included.

## puzzle-crossword-shared-start-number-audit

- Source SHA-256: `1f0ef78a4fd76e3568174a6d00e9bb06127ae352982886b4070de73283b9aa2a`
- Three tabs, 16 native conditional format rules, 1 dashboard chart. Baseline KPI vector `[7,3,1,3,4]`; intermediate ranges `X6:AB6, X7:AB7`, baseline `[1,1,2,2,3,1,1,2,2,1]`.
- Full baseline values: 1411/1411 matched. 3/3 native mutation/restoration scenarios passed:
  - `"O7"`: `2` → `1`; KPI `[7,3,1,3,4]`; intermediates `[1,1,2,2,3,1,1,2,2,2]`; restored exact baseline.
  - `"N6"`: `"D"` → `"A"`; KPI `[7,2,1,4,5]`; intermediates `["","","","","",1,1,2,2,1]`; restored exact baseline.
  - `"L6"`: `1` → `2`; KPI `[7,2,2,3,5]`; intermediates `[1,2,2,2,2,1,1,2,2,1]`; restored exact baseline.

## puzzle-crossword-intersection-letter-audit

- Source SHA-256: `70b4fdc6e51b19780f3b36a0c26430c86081d23e7fa239d893607253dab6c689`
- Three tabs, 46 native conditional format rules, 1 dashboard chart. Baseline KPI vector `[7,1,2,1,3,6]`; intermediate ranges `P6:U6, P8:U8`, baseline `[1,1,2,2,"A","R",0,1,"","","",""]`.
- Full baseline values: 1612/1612 matched. 3/3 native mutation/restoration scenarios passed:
  - `"J6"`: `"ART"` → `"BAT"`; KPI `[7,2,1,1,3,5]`; intermediates `[1,1,2,2,"A","A",0,1,"","","",""]`; restored exact baseline.
  - `"K8"`: `3` → `1`; KPI `[7,2,2,0,3,5]`; intermediates `[1,1,2,2,"A","R",1,1,3,1,"G","G"]`; restored exact baseline.
  - `"A7"`: `"R2"` → `null`; KPI `[7,0,2,1,4,7]`; intermediates `[1,1,2,2,"A","R",0,1,"","","",""]`; restored exact baseline.

## puzzle-wordsearch-exact-occurrence-audit

- Source SHA-256: `52a26d1aa7ef10bc200c4771fbba022883c5e47e98557b246e11cc75e97a3c96`
- Three tabs, 79 native conditional format rules, 1 dashboard chart. Baseline KPI vector `[8,2,6,5,3]`; intermediate ranges `BN6:BP6, BN7:BP7, BN8:BP8, Q6`, baseline `[1,1,1,2,1,1,1,0,1,1]`.
- Full baseline values: 10811/10811 matched. 3/3 native mutation/restoration scenarios passed:
  - `"H7"`: `"CATX"` → `"XXXX"`; KPI `[8,3,5,4,3]`; intermediates `[1,1,1,1,1,1,1,0,1,1]`; restored exact baseline.
  - `"M8"`: `"S"` → `"E"`; KPI `[8,3,5,5,4]`; intermediates `[1,1,1,2,1,1,1,1,1,1]`; restored exact baseline.
  - `"A6"`: `"R1"` → `null`; KPI `[8,1,7,4,2]`; intermediates `["","","",2,1,1,1,0,1,1]`; restored exact baseline.

## puzzle-scramble-letter-multiplicity-audit

- Source SHA-256: `ffceae21ccb206a81f2561e25ba137ba8687cbb7f2d3c7ed4b7d893c3f265a4e`
- Three tabs, 58 native conditional format rules, 1 dashboard chart. Baseline KPI vector `[8,3,5,3]`; intermediate ranges `AL6:AO6, AL8:AO8, K6`, baseline `[2,4,4,3,0,3,3,3,1]`.
- Full baseline values: 6613/6613 matched. 3/3 native mutation/restoration scenarios passed:
  - `"G6"`: `"ABBC"` → `"BACA"`; KPI `[8,4,4,1]`; intermediates `[0,4,4,4,0,3,3,3,1]`; restored exact baseline.
  - `"G8"`: `"CAT"` → `"ACT"`; KPI `[8,4,4,3]`; intermediates `[2,4,4,3,0,3,3,3,1]`; restored exact baseline.
  - `"A6"`: `"R1"` → `null`; KPI `[8,3,5,1]`; intermediates `["","","","",0,3,3,3,1]`; restored exact baseline.

## puzzle-bingo-pair-overlap-budget

- Source SHA-256: `53197a5510c4a2073270d8d6b647aa4316c21606aa7249366a5e7280a22d0f2c`
- Three tabs, 17 native conditional format rules, 1 dashboard chart. Baseline KPI vector `[7,3,1,3,4]`; intermediate ranges `AA6:AD6, Z6`, baseline `[6,5,1,2,1]`.
- Full baseline values: 1211/1211 matched. 5/5 native mutation/restoration scenarios passed:
  - `"F6"`: `5` → `6`; KPI `[7,4,0,3,3]`; intermediates `[6,6,0,2,1]`; restored exact baseline.
  - `"Q6"`: `"A"` → `"K"`; KPI `[7,4,0,3,3]`; intermediates `[5,5,0,3,1]`; restored exact baseline.
  - `"A6"`: `"R1"` → `null`; KPI `[7,3,0,4,4]`; intermediates `["","","","",1]`; restored exact baseline.
  - `"Q6"`: `"A"` → `"a"`; KPI `[7,3,0,4,4]`; intermediates `["","","","",1]`; restored exact baseline.
  - `"Q6"`: `"A"` → `"A!"`; KPI `[7,3,0,4,4]`; intermediates `["","","","",1]`; restored exact baseline.

## puzzle-mini-sudoku-key-consistency-audit

- Source SHA-256: `4cbfe946d049f0b7191a91eeca2ecb979b1aa547b6604b97a20fa64d76dd5412`
- Three tabs, 17 native conditional format rules, 1 dashboard chart. Baseline KPI vector `[7,2,2,1,2,5]`; intermediate ranges `R6:W6, R11:T11, R8:W8`, baseline `[4,4,0,5,0,5,4,2,4,4,4,4,5,1,4]`.
- Full baseline values: 1615/1615 matched. 4/4 native mutation/restoration scenarios passed:
  - `["J6","K6","L6","M6"]`: `["1234","2341","3412","4123"]` → `["1234","3412","2143","4321"]`; KPI `[7,2,1,2,2,5]`; intermediates `[4,4,4,5,3,2,4,2,4,4,4,4,5,1,4]`; restored exact baseline.
  - `"M11"`: `"4312"` → `"4321"`; KPI `[7,3,1,1,2,4]`; intermediates `[4,4,0,5,0,5,4,4,4,4,4,4,5,1,4]`; restored exact baseline.
  - `"F8"`: `"2004"` → `"1004"`; KPI `[7,3,2,0,2,4]`; intermediates `[4,4,0,5,0,5,4,2,4,4,4,4,5,0,5]`; restored exact baseline.
  - `"F6"`: `"1004"` → `"1005"`; KPI `[7,2,1,1,3,5]`; intermediates `["","","","","","",4,2,4,4,4,4,5,1,4]`; restored exact baseline.


