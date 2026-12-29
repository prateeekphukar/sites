# Batch 36 native formula QA

Six exact source files privately imported and recalculated in native Google Sheets. 22 isolated mutations restored; 10,679 full Tracker and Dashboard baseline formula values match (numeric tolerance 1e-8; blank normalized, exact strings). Native visual rendering unverified; all six direct local graphical dashboards checked. Batched multiple-cell edits applied together, then restored in a single update request. Synthetic geometry only; no actual sprite, animation media, asset rendering or engine behavior. Trim outside-crop diagnostic is recorded-local in the workbook, expected-local in prompt; held criteria compare both representations and source bounds. Padded exact overlap claims still hold if overlap positive.

## sprite-grid-row-major-index-origin-audit

- Source SHA-256: `a348d2baa71a230cf89f2e2e405ba342e944ea9f5d15c00650486b79676fa3ed`
- Three tabs, 16 CF rules and one chart. KPI baseline `[8,3,1,4,5]`; intermediate ranges AD6:AL6, AD7:AL7, AC6: `[65,51,3,3,9,1,2,36,15,65,51,3,3,9,1,2,36,15,1]`.
- 2211/2211 exact full formula values; 4/4 restored mutations:
  - `"P6"`: `5` → `8`; KPI `[8,2,2,4,6]`; intermediate `[65,51,3,3,9,2,2,36,29,65,51,3,3,9,1,2,36,15,1]`; restored baseline.
  - `["Q7","R7","S7","T7","U7","V7","W7"]`: `[4,4,16,1,1,19,15]` → `[3,3,9,1,2,36,15]`; KPI `[8,4,0,4,4]`; intermediate `[65,51,3,3,9,1,2,36,15,65,51,3,3,9,1,2,36,15,1]`; restored baseline.
  - `"P6"`: `5` → `9`; KPI `[8,2,1,5,6]`; intermediate `["","","","","","","","","",65,51,3,3,9,1,2,36,15,1]`; restored baseline.
  - `"A6"`: `"R1"` → `null`; KPI `[8,2,1,5,6]`; intermediate `["","","","","","","","","",65,51,3,3,9,1,2,36,15,1]`; restored baseline.

## sprite-trim-pivot-source-reconstruction-audit

- Source SHA-256: `94c39bee2210b8fee483d2927385ed52f61a86242969bdd6328db206093007b0`
- Three tabs, 16 CF rules and one chart. KPI baseline `[8,3,1,1,3,5]`; intermediate ranges V6:AA6, V7:AA7, V8:AA8, U6: `[10,27,16,35,1,0,10,27,16,31,1,1,-4,-5,2,3,1,0,1]`.
- 1612/1612 exact full formula values; 4/4 restored mutations:
  - `"O7"`: `23` → `27`; KPI `[8,4,0,1,3,4]`; intermediate `[10,27,16,35,1,0,10,27,16,35,1,0,-4,-5,2,3,1,0,1]`; restored baseline.
  - `"L6"`: `16` → `2`; KPI `[8,2,2,1,3,6]`; intermediate `[-4,27,16,35,1,0,10,27,16,31,1,1,-4,-5,2,3,1,0,1]`; restored baseline.
  - `"O6"`: `27` → `40`; KPI `[8,2,1,2,3,6]`; intermediate `[10,27,16,48,0,0,10,27,16,31,1,1,-4,-5,2,3,1,0,1]`; restored baseline.
  - `"A6"`: `"R1"` → `null`; KPI `[8,2,1,1,4,6]`; intermediate `["","","","","","",10,27,16,31,1,1,-4,-5,2,3,1,0,1]`; restored baseline.

## sprite-clockwise-quarter-turn-pixel-coordinate-audit

- Source SHA-256: `05a7a7087e1e8d3c5d159d47de83d18b6b28d14e2f70705a5926953975e4dfc4`
- Three tabs, 16 CF rules and one chart. KPI baseline `[7,3,2,2,4]`; intermediate ranges V6:AC6, V7:AC7, U6: `[3,5,0,1,10,21,1,2,3,5,0,1,10,21,1,1,1]`.
- 2011/2011 exact full formula values; 3/3 restored mutations:
  - `"N7"`: `11` → `10`; KPI `[7,4,1,2,3]`; intermediate `[3,5,0,1,10,21,1,2,3,5,0,1,10,21,1,2,1]`; restored baseline.
  - `"I6"`: `2` → `1`; KPI `[7,2,3,2,5]`; intermediate `[3,5,1,1,11,21,1,2,3,5,0,1,10,21,1,1,1]`; restored baseline.
  - `"A6"`: `"R1"` → `null`; KPI `[7,2,2,3,5]`; intermediate `["","","","","","","","",3,5,0,1,10,21,1,1,1]`; restored baseline.

## sprite-padded-rectangle-disjoint-bounds-audit

- Source SHA-256: `cbb3990dd3db57c1d4a89360b156fc89951d475f44ccfa1354d88eb4b24ab845`
- Three tabs, 16 CF rules and one chart. KPI baseline `[7,2,1,1,1,2,5]`; intermediate ranges AD6:AJ6, AD7:AJ7, AD8:AJ8, AC6: `[1,1,0,0,1,320,320,1,1,1,16,0,320,320,1,1,1,16,0,320,320,1]`.
- 1816/1816 exact full formula values; 4/4 restored mutations:
  - `"O7"`: `21` → `22`; KPI `[7,3,0,1,1,2,4]`; intermediate `[1,1,0,0,1,320,320,1,1,0,0,1,320,320,1,1,1,16,0,320,320,1]`; restored baseline.
  - `["V7","W7"]`: `["YES",0]` → `["NO",16]`; KPI `[7,2,0,1,2,2,5]`; intermediate `[1,1,0,0,1,320,320,1,1,1,16,0,320,320,1,1,1,16,0,320,320,1]`; restored baseline.
  - `"O6"`: `22` → `21`; KPI `[7,1,2,1,1,2,6]`; intermediate `[1,1,1,16,0,320,320,1,1,1,16,0,320,320,1,1,1,16,0,320,320,1]`; restored baseline.
  - `"A6"`: `"R1"` → `null`; KPI `[7,1,1,1,1,3,6]`; intermediate `["","","","","","","",1,1,1,16,0,320,320,1,1,1,16,0,320,320,1]`; restored baseline.

## sprite-nine-slice-fixed-edge-center-extent-audit

- Source SHA-256: `539766f3f94a51f8b4c2c3b3df25b79ca9d1255b907de395aae1d7d999ef2ddd`
- Three tabs, 16 CF rules and one chart. KPI baseline `[7,3,1,1,2,4]`; intermediate ranges X6:AA6, X7:AA7, X8:AA8, W6: `[20,14,38,20,20,14,38,20,20,14,0,0,1]`.
- 1218/1218 exact full formula values; 3/3 restored mutations:
  - `"P7"`: `40` → `38`; KPI `[7,4,0,1,2,3]`; intermediate `[20,14,38,20,20,14,38,20,20,14,0,0,1]`; restored baseline.
  - `"H8"`: `12` → `11`; KPI `[7,2,1,2,2,5]`; intermediate `[20,14,38,20,20,14,38,20,20,14,-1,0,1]`; restored baseline.
  - `"A6"`: `"R1"` → `null`; KPI `[7,2,1,1,3,5]`; intermediate `["","","","",20,14,38,20,20,14,0,0,1]`; restored baseline.

## sprite-pingpong-endpoint-duration-cycle-audit

- Source SHA-256: `c250f5c3d63a54025084c9f01a230168b54d9ba8acf3cda6a5bac97803fcc7ca`
- Three tabs, 76 CF rules and one chart. KPI baseline `[8,2,3,3,6]`; intermediate ranges X6:AD6, X7:AD7, X8:AD8, W6: `["A","B","C","B",4,470,4,"A","B","C","B",4,470,3,"A","B","C","B",4,470,4,1]`.
- 1811/1811 exact full formula values; 4/4 restored mutations:
  - `"O7"`: `"C"` → `"B"`; KPI `[8,3,2,3,5]`; intermediate `["A","B","C","B",4,470,4,"A","B","C","B",4,470,4,"A","B","C","B",4,470,4,1]`; restored baseline.
  - `"Q8"`: `350` → `470`; KPI `[8,3,2,3,5]`; intermediate `["A","B","C","B",4,470,4,"A","B","C","B",4,470,3,"A","B","C","B",4,470,4,1]`; restored baseline.
  - `"I6"`: `120` → `100`; KPI `[8,1,4,3,7]`; intermediate `["A","B","C","B",4,430,4,"A","B","C","B",4,470,3,"A","B","C","B",4,470,4,1]`; restored baseline.
  - `"A6"`: `"R1"` → `null`; KPI `[8,1,3,4,7]`; intermediate `["","","","","","","","A","B","C","B",4,470,3,"A","B","C","B",4,470,4,1]`; restored baseline.

