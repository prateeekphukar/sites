# Batch 31 native formula QA

Six exact final workbook sources imported into native Google Sheets and tested with synthetic inputs. 18 isolated edits restored to baseline, 12,478 baseline formula values matched across all Tracker and Dashboard formula cells (blank normalized, numeric tolerance 1e−8). Workbook source hashes and scope below. Dashboard PNGs are local visual previews, not native visual QA. No actual brand, protected chart, material, cutting or purchase actions/claims.

## stitch-fabric-count-asymmetric-margin-fit

- Source SHA-256: `2326ed64177fbc437354a276512509461b93f2f1d8b141403f470ccef98b5c15`
- Three tabs, 48 native conditional format rules, one chart. Baseline KPI vector `[8,3,2,3,5]`, intermediate ranges `S6:AB6, S7:AB7, R6`: `[182,109,232,149,232,149,0,0,"YES","YES",182,109,232,149,231,150,-1,1,"NO","YES",1]`.
- 2417/2417 full values; 3/3 isolated mutations passed and restored:
  - `"N7"`: `231` → `232`; KPI `[8,4,1,3,4]`; intermediate `[182,109,232,149,232,149,0,0,"YES","YES",182,109,232,149,232,150,0,1,"YES","YES",1]`; restored baseline.
  - `"N6"`: `232` → `231`; KPI `[8,2,3,3,6]`; intermediate `[182,109,232,149,231,149,-1,0,"NO","YES",182,109,232,149,231,150,-1,1,"NO","YES",1]`; restored baseline.
  - `"A6"`: `"R1"` → `null`; KPI `[8,2,2,4,6]`; intermediate `["","","","","","","","","","",182,109,232,149,231,150,-1,1,"NO","YES",1]`; restored baseline.

## stitch-two-project-color-deficit-rounding

- Source SHA-256: `1afa5bcbadf89093fd7f38108ea4131c1c067af95e88c9fc8f99dfe94be25c9d`
- Three tabs, 18 native conditional format rules, one chart. Baseline KPI vector `[8,4,4,4]`, intermediate ranges `U6:AB6, T6`: `[120,100,20,20,1,1,2,1,1]`.
- 2010/2010 full values; 3/3 isolated mutations passed and restored:
  - `"K6"`: `100` → `120`; KPI `[8,4,4,4]`; intermediate `[120,100,0,20,0,1,1,1,1]`; restored baseline.
  - `"Q6"`: `100` → `50`; KPI `[8,4,4,4]`; intermediate `[120,100,20,20,1,1,2,"",1]`; restored baseline.
  - `"A6"`: `"R1"` → `null`; KPI `[8,3,5,5]`; intermediate `["","","","","","","","",1]`; restored baseline.

## stitch-continuous-strand-remnant-bundle-capacity

- Source SHA-256: `6b670214509839b144524066f26f77fb60a8de807061c0bf69970ec3c1f1ab0c`
- Three tabs, 17 native conditional format rules, one chart. Baseline KPI vector `[8,2,2,4,6]`, intermediate ranges `U6:AD6, T6`: `[0,0,0,0,0,1,40,40,40,1,1]`.
- 2411/2411 full values; 3/3 isolated mutations passed and restored:
  - `"K6"`: `40` → `120`; KPI `[8,3,1,4,5]`; intermediate `[2,0,0,2,1,1,0,40,40,0,1]`; restored baseline.
  - `"H6"`: `2` → `1`; KPI `[8,2,2,4,6]`; intermediate `[0,0,0,0,0,2,40,40,40,1,1]`; restored baseline.
  - `"A6"`: `"R1"` → `null`; KPI `[8,2,1,5,6]`; intermediate `["","","","","","","","","","",1]`; restored baseline.

## stitch-chart-page-rectangular-overlap-union

- Source SHA-256: `0fe4a0ee48de926ba1a6804dc58ef8dc043533349dfb1ebbc1d49d5de3bcd2c3`
- Three tabs, 17 native conditional format rules, one chart. Baseline KPI vector `[7,2,2,1,2,5]`, intermediate ranges `X6:AE6, X7:AE7, X8:AE8, W6`: `[24,24,8,40,40,0,1,1,24,18,6,36,40,4,1,0,24,24,8,40,40,0,0,1,1]`.
- 2015/2015 full values; 3/3 isolated mutations passed and restored:
  - `"Q7"`: `2` → `1`; KPI `[7,2,3,0,2,5]`; intermediate `[24,24,8,40,40,0,1,1,24,24,8,40,40,0,0,1,24,24,8,40,40,0,0,1,1]`; restored baseline.
  - `"T8"`: `48` → `40`; KPI `[7,3,1,1,2,4]`; intermediate `[24,24,8,40,40,0,1,1,24,18,6,36,40,4,1,0,24,24,8,40,40,0,1,1,1]`; restored baseline.
  - `"A6"`: `"R1"` → `null`; KPI `[7,1,2,1,3,6]`; intermediate `["","","","","","","","",24,18,6,36,40,4,1,0,24,24,8,40,40,0,0,1,1]`; restored baseline.

## stitch-chart-center-half-cell-parity

- Source SHA-256: `3dc8679a36a885381632c6cedabca613e1c74624c7c069a9b1237d9604413aa4`
- Three tabs, 48 native conditional format rules, one chart. Baseline KPI vector `[7,3,2,2,4]`, intermediate ranges `M6:T6, M7:T7, M8:T8, L6`: `[5,4,"Mid-cell","Boundary",0,0,0,0,5,4,"Mid-cell","Boundary",-1,0,1,0,4,5,"Boundary","Mid-cell",0,1,0,1,1]`.
- 2011/2011 full values; 3/3 isolated mutations passed and restored:
  - `"H7"`: `4` → `5`; KPI `[7,4,1,2,3]`; intermediate `[5,4,"Mid-cell","Boundary",0,0,0,0,5,4,"Mid-cell","Boundary",0,0,0,0,4,5,"Boundary","Mid-cell",0,1,0,1,1]`; restored baseline.
  - `"I8"`: `6` → `5`; KPI `[7,4,1,2,3]`; intermediate `[5,4,"Mid-cell","Boundary",0,0,0,0,5,4,"Mid-cell","Boundary",-1,0,1,0,4,5,"Boundary","Mid-cell",0,0,0,0,1]`; restored baseline.
  - `"A6"`: `"R1"` → `null`; KPI `[7,2,2,3,5]`; intermediate `["","","","","","","","",5,4,"Mid-cell","Boundary",-1,0,1,0,4,5,"Boundary","Mid-cell",0,1,0,1,1]`; restored baseline.

## stitch-thread-lot-single-source-capacity

- Source SHA-256: `61bbffd78945cfe43537097e9cba384002eda71775aa2a4aeb432f6d8b82f180`
- Three tabs, 17 native conditional format rules, one chart. Baseline KPI vector `[8,2,3,3,6]`, intermediate ranges `V6:AA6, U6`: `[100,60,0,1,0,20,1]`.
- 1614/1614 full values; 3/3 isolated mutations passed and restored:
  - `"I6"`: `"YES"` → `"NO"`; KPI `[8,3,2,3,5]`; intermediate `[100,60,0,1,1,0,1]`; restored baseline.
  - `"M6"`: `60` → `80`; KPI `[8,3,2,3,5]`; intermediate `[120,80,1,1,1,0,1]`; restored baseline.
  - `"A6"`: `"R1"` → `null`; KPI `[8,2,2,4,6]`; intermediate `["","","","","","",1]`; restored baseline.


