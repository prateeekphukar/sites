# Batch02 — private native spreadsheet repair QA (29 Dec 2026)

Seven exact staged XLSX revisions were imported as native Google Sheets QA copies containing only synthetic sample data. Owner-only permissions were confirmed; no sharing, external contact, customer information, or source file changes. Readback confirmed the three tabs, native chart titled "At a glance" on Dashboard, relevant data validation and calculated inputs/outputs. Chart-source cell values were verified, rather than claiming rendered chart or native visual inspection. Native visual fit remains unverified.

For all seven files, first read baseline Dashboard C6:C9, then clear Tracker A6 (existing synthetic administrative alias) and add a synthetic category in B204 with A204 still empty. B204 was Other except Promo for break-even (an allowed category). Confirmed both affected Input review cells read "Held missing alias", dependent numeric values were blank, row205 (wholly empty) remained blank and affected chart source cell(s) recalculated. For backlog and receiving, original textual status columns also showed the hold. Then restore A6, clear B204 and test an explicit zero in the specified numeric input. Finally restore the original input, re-read baseline Dashboard KPIs and affected chart source cells, and confirm row204/205 blank again. All restoration checks passed. The three priority workbooks also passed a missing-number case (zero distinct from missing). No calculation or error value was seen in the held numeric cells in the targeted readback ranges.

| Workbook | Source SHA-256 |
|---|---|
| break-even-units-scenario-lab.xlsx | 00d9dcc5720efbd6519686ace5efdf6095704f4d3d6f65175e4bc9ebfe32bad3 |
| campaign-utm-performance-log.xlsx | c7998806aa94cb46acb2d244d85ee98c5e5c9d13f714f49195b0c2ef3adf2007 |
| inventory-value-restock-planner.xlsx | dd41fd1cf7c725d0bc176a6e9bfbb3ec3b0f081d6805315e335dc74366ccd318 |
| order-fulfilment-backlog.xlsx | 42d89eeeacb2d8b6a933d8e430b8f4a10baf32437bc10e3aefc22428478f503c |
| payment-fee-scenario-estimator.xlsx | 22109782d6fb8311ecb1b5e83ee652e44fe5f87866b4fb8ba358b636ae7b9101 |
| purchase-order-receiving-reconciliation.xlsx | f0a21764e08f86a8de5422f82f2340cbf0741a6ed8b78ef97885f9376b11af8f |
| stocktake-variance-register.xlsx | 7e536bf1dcd99b7f32588cb30fc540347d0405e1cd6911545c40b5ae79cbd595 |

All SHA-256 values were rechecked after native tests and match the original staged imports. The last KPI in each tuple is Held input rows, including the preexisting deliberate PO excess hold. The baseline column is also the independently re-read restored value.

| Workbook | Baseline/restored C6:C9 | A6 clear + B204 partial C6:C9 | Explicit zero input and C6:C9 | Dashboard chart-source cell(s): baseline → held → zero → restored |
|---|---|---|---|---|
| Break-even | [4,3,10,0] | [3,2,10,2] | E6=0: [4,3,0,0] | C12: 10 → blank → 0 → 10; no-margin C14 blank throughout |
| Campaign UTM | [270/3700,20/270,4.5,0] | [170/2700,10/170,250/90,2] | H6=0: [270/3700,20/270,5,0]; row K6 blank (undefined) | C12:D12: [200,10] → [0,0] → [200,0] → [200,10] |
| Inventory | [146,2,16,0] | [76,1,9,2] | C6=0: [76,2,30,0] | C12: 16 → 9 → 30 → 16 |
| Order fulfilment | [13,5,4,0] | [10,2,3,2] | F6=0: [20,12,4,0] | C12: 10 → 7 → 17 → 10 |
| Payment fee | [1550,52.5,1497.5,0] | [750,22.5,727.5,2] | E6=0: [1550,28.5,1521.5,0] | C12: 30 → 0 → 6 → 30 |
| PO receiving | [22,7,164,1] | [20,5,110,3] | E6=0: [22,5,164,1] | C12:D12: [22,7] → [20,5] → [22,5] → [22,7] |
| Stocktake | [-20,40,3,0] | [-14,34,2,2] | D6=0: [-74,94,3,0] | C12: -6 → 0 → -60 → -6 |

Additional actual native missing-number proofs: payment E6 cleared → [750,22.5,727.5,1], Website chart C12=0; order F6 cleared → [10,2,3,1], Website chart C12=7; PO E6 cleared → [20,5,110,2], Supplier A chart C12:D12=[20,5]. All corresponding input review/status cells displayed "Held invalid/missing input"; derived numeric cells remained blank. After restoration each returned to its baseline.

Static verifier and independent expected mutation harness remain separate from this native result. Not all 56 prospective mutation cases were executed natively; duplicate, unknown category, missing logical field and negative-number cases are specified for future regression. This report describes actual tested synthetic scenarios only, and does not assert native visual equivalence, compliance, payment, purchasing, deployment, or production readiness.

## Dashboard design proof
All seven exact revised source dashboards directly rendered and visually checked against expected sample values, including true unavailable break-even blank, corrected PO receipt eligible subset and signed stocktake. [Source-local previews](previews/) are not native Sheets visual checks.
