# Native corrective spreadsheet QA — Batch 05

All six frozen XLSX sources were imported into private native Google Sheets synthetic QA copies. Native spreadsheet metadata confirmed three tabs (Start Here, Tracker, Dashboard), one embedded chart per workbook, row data validations and conditional formatting. Readback compared native effective row status, KPI cells C6:C10 and relevant chart source values against independent expected results, exact for strings/blank and within 1e-7 for numbers. Each mutation was isolated, followed by restoring the original user-entered input and verifying both values and original validation condition plus baseline KPI and chart cells. Blank is not numeric zero. Native visual rendering and all possible inputs were not tested; chart presence and source cells were checked, not rendered appearance. An initial throttled contract restoration was completed and the entire contract suite rerun successfully. No real data or transactions.

**Result:** 6 baseline checks and 23 mutation/readback/restoration cases passed. See individual results below. Native copies are private QA artifacts, not delivered source files.

## recurring-contract-renewal-decision-dashboard

- Source SHA-256: `b3388a48d1e036117b36298d75174ec70c8514ab1093953e52536ad24531ab4b`
- Chart: Assessed Current vs Proposed Cost by Family; 21 Tracker conditional rules.
- Baseline KPI: 4, 2000, 300, 0, 0 — PASS.

- **clear agreement identity: PASS.** Dashboard!C6=3; Dashboard!C7=800; Dashboard!C8=0; Dashboard!C9=0; Dashboard!C10=1; Tracker!H6=blank; Tracker!J6=blank; Tracker!L6=Review missing identity; Dashboard!C12=500; Dashboard!D12=450. Original input and validation restored; baseline checked again.
- **clear cutoff: PASS.** Dashboard!C6=blank; Dashboard!C7=blank; Dashboard!C8=blank; Dashboard!C9=5; Dashboard!C10=0; Tracker!L6=Review reporting cutoff; Tracker!H6=blank; Tracker!J6=blank; Dashboard!C12=blank; Dashboard!D12=blank; Dashboard!C13=blank; Dashboard!D13=blank; Dashboard!C14=blank; Dashboard!D14=blank. Original input and validation restored; baseline checked again.
- **partial B204: PASS.** Dashboard!C6=4; Dashboard!C7=2000; Dashboard!C8=300; Dashboard!C9=0; Dashboard!C10=1; Tracker!L204=Review missing identity; Tracker!L205=blank; Dashboard!C12=1700; Dashboard!D12=1950. Original input and validation restored; baseline checked again.

## purchase-request-threshold-review

- Source SHA-256: `ad3961cdfc12597e86c7e957ac845e83e1016f1cc54022a5733ba428f70c3503`
- Chart: Measured Requested Purchase Value by Category; 31 Tracker conditional rules.
- Baseline KPI: 570, 3, 2, 0, 0 — PASS.

- **clear decision and evidence: PASS.** Dashboard!C6=570; Dashboard!C7=3; Dashboard!C8=3; Dashboard!C9=0; Dashboard!C10=0; Tracker!H7=200; Tracker!I7=Above threshold; Tracker!J7=Review decision; Dashboard!C13=200. Original input and validation restored; baseline checked again.
- **clear request ID: PASS.** Dashboard!C6=370; Dashboard!C7=2; Dashboard!C8=2; Dashboard!C9=0; Dashboard!C10=1; Tracker!H7=blank; Tracker!J7=Review missing identity; Dashboard!C13=blank. Original input and validation restored; baseline checked again.
- **explicit zero qty: PASS.** Dashboard!C6=370; Dashboard!C7=2; Dashboard!C8=2; Dashboard!C9=0; Dashboard!C10=0; Tracker!H7=0; Tracker!I7=Within threshold; Tracker!K7=Measured; Dashboard!C13=0. Original input and validation restored; baseline checked again.
- **partial B204: PASS.** Dashboard!C6=570; Dashboard!C7=3; Dashboard!C8=2; Dashboard!C9=0; Dashboard!C10=1; Tracker!K204=Review missing identity; Tracker!K205=blank; Dashboard!C12=130. Original input and validation restored; baseline checked again.

## sop-competency-signoff-evidence-matrix

- Source SHA-256: `5d1dc50b616087b4711c4018b5d59ad9967342f849666f72490684b733d5db92`
- Chart: Recorded Sign-offs vs Other Named Rows by Role; 21 Tracker conditional rules.
- Baseline KPI: 5, 2, 0.4, 1, 0 — PASS.

- **clear SOP identity: PASS.** Dashboard!C6=4; Dashboard!C7=1; Dashboard!C8=0.25; Dashboard!C9=1; Dashboard!C10=1; Tracker!I6=blank; Tracker!J6=Review missing identity; Tracker!K6=blank; Dashboard!C12=0; Dashboard!D12=1. Original input and validation restored; baseline checked again.
- **clear assessment date: PASS.** Dashboard!C6=5; Dashboard!C7=2; Dashboard!C8=0.4; Dashboard!C9=1; Dashboard!C10=0; Tracker!I8=blank; Tracker!J8=Review date; Dashboard!C13=0; Dashboard!D13=1. Original input and validation restored; baseline checked again.
- **zero required observations: PASS.** Dashboard!C6=5; Dashboard!C7=1; Dashboard!C8=0.2; Dashboard!C9=2; Dashboard!C10=0; Tracker!I6=blank; Tracker!J6=Review counts; Dashboard!C12=0; Dashboard!D12=2. Original input and validation restored; baseline checked again.
- **partial B204: PASS.** Dashboard!C6=5; Dashboard!C7=2; Dashboard!C8=0.4; Dashboard!C9=1; Dashboard!C10=1; Tracker!J204=Review missing identity; Tracker!J205=blank; Dashboard!C12=1; Dashboard!D12=1. Original input and validation restored; baseline checked again.

## supplier-on-time-quality-scorecard

- Source SHA-256: `8de9a95b072fc6b6edc04c9bedbb03886ad2e39ba04e8243b3c2e1f4a7ea2ccd`
- Chart: Assessed Delivery & Acceptance by Supplier; 10 Tracker conditional rules.
- Baseline KPI: 0.8571428571428571, 0.9469387755102041, 26, 0, 0 — PASS.

- **clear period: PASS.** Dashboard!C6=0.8333333333333334; Dashboard!C7=0.9448275862068966; Dashboard!C8=16; Dashboard!C9=0; Dashboard!C10=1; Tracker!G6=blank; Tracker!H6=blank; Tracker!I6=Review missing identity; Dashboard!C12=1; Dashboard!D12=0.9888888888888889. Original input and validation restored; baseline checked again.
- **true zero delivery denom: PASS.** Dashboard!C6=0.8333333333333334; Dashboard!C7=0.9469387755102041; Dashboard!C8=26; Dashboard!C9=0; Dashboard!C10=0; Tracker!G6=blank; Tracker!H6=0.95; Tracker!I6=OK; Dashboard!C12=1; Dashboard!D12=0.9620689655172414. Original input and validation restored; baseline checked again.
- **partial B204: PASS.** Dashboard!C6=0.8571428571428571; Dashboard!C7=0.9469387755102041; Dashboard!C8=26; Dashboard!C9=0; Dashboard!C10=1; Tracker!I204=Review missing identity; Tracker!I205=blank; Dashboard!C12=0.9375. Original input and validation restored; baseline checked again.

## packaging-fit-unit-cost-comparison

- Source SHA-256: `cdbbfc72931a842f06a93ac487f627d380d582dc1f08bb997c059863f59a15d3`
- Chart: Eligible Packaging Material Cost by Option; 21 Tracker conditional rules.
- Baseline KPI: 4, 3, 1, 0, 0 — PASS.

- **clear option identity: PASS.** Dashboard!C6=3; Dashboard!C7=2; Dashboard!C8=1.0999999999999999; Dashboard!C9=0; Dashboard!C10=1; Tracker!K6=Review missing identity; Tracker!M6=blank; Tracker!N6=Review missing identity; Dashboard!C12=blank. Original input and validation restored; baseline checked again.
- **clear fitting option cost: PASS.** Dashboard!C6=4; Dashboard!C7=3; Dashboard!C8=1.0999999999999999; Dashboard!C9=1; Dashboard!C10=0; Tracker!K6=Fits dimensionally; Tracker!M6=blank; Tracker!N6=Review costs; Dashboard!C12=blank. Original input and validation restored; baseline checked again.
- **true zero cost: PASS.** Dashboard!C6=4; Dashboard!C7=3; Dashboard!C8=0; Dashboard!C9=0; Dashboard!C10=0; Tracker!M6=0; Tracker!N6=Eligible cost; Dashboard!C12=0. Original input and validation restored; baseline checked again.
- **partial B204: PASS.** Dashboard!C6=4; Dashboard!C7=3; Dashboard!C8=1; Dashboard!C9=0; Dashboard!C10=1; Tracker!N204=Review missing identity; Tracker!N205=blank; Dashboard!C12=1. Original input and validation restored; baseline checked again.

## stock-ageing-inactive-inventory-review

- Source SHA-256: `b88981a74fce4e753a1ee4b7ca3d977c46919b6c21189b74c7f3d3d204aca071`
- Chart: Assessed Carrying Value by Receipt Age; 30 Tracker conditional rules.
- Baseline KPI: 218, 110, 60, 0, 0 — PASS.

- **clear lot identity: PASS.** Dashboard!C6=158; Dashboard!C7=50; Dashboard!C8=0; Dashboard!C9=0; Dashboard!C10=1; Tracker!I7=blank; Tracker!M7=Review missing identity; Dashboard!C15=50. Original input and validation restored; baseline checked again.
- **clear receipt date: PASS.** Dashboard!C6=158; Dashboard!C7=50; Dashboard!C8=0; Dashboard!C9=1; Dashboard!C10=0; Tracker!I7=blank; Tracker!M7=Review receipt date; Dashboard!C15=50. Original input and validation restored; baseline checked again.
- **unknown movement basis: PASS.** Dashboard!C6=158; Dashboard!C7=110; Dashboard!C8=60; Dashboard!C9=1; Dashboard!C10=0; Tracker!I8=blank; Tracker!M8=Review movement evidence; Dashboard!C12=blank. Original input and validation restored; baseline checked again.
- **clear cutoff: PASS.** Dashboard!C6=blank; Dashboard!C7=blank; Dashboard!C8=blank; Dashboard!C9=5; Dashboard!C10=0; Tracker!M6=Review reporting cutoff; Dashboard!C12=blank; Dashboard!C13=blank; Dashboard!C14=blank; Dashboard!C15=blank. Original input and validation restored; baseline checked again.
- **partial B204: PASS.** Dashboard!C6=218; Dashboard!C7=110; Dashboard!C8=60; Dashboard!C9=0; Dashboard!C10=1; Tracker!M204=Review missing identity; Tracker!M205=blank; Dashboard!C15=110. Original input and validation restored; baseline checked again.


## Dashboard design proof
Five revised exact source dashboards were directly rendered and visually checked against baseline KPIs and chart-source sample values. For Purchase Request Threshold Review, the local spreadsheet renderer left C7 blank despite exact native and original stored value 3 (baseline [570,3,2,0,0]). A disposable copy preserving all Dashboard stored values, source layout/chart/styles but removing only Dashboard formula elements was rendered; the labeled `purchase-request-threshold-review-verified-static.png` is an accurate source-layout snapshot of native-confirmed stored values. Original source workbook (all formulas) unchanged. [Local previews](previews/) are not native Sheets visual evidence.
