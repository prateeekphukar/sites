# Native Google Sheets synthetic QA — Batch 03 corrected sources

29 Dec 2026. Seven exact staged SHA-256 XLSX sources imported as separate private native Google Sheets QA copies. No external sharing, personal records or account transactions. Connector metadata confirmed three tabs, one native chart per workbook, preserved validation and conditional rules. Visual rendering not verified. All synthetic edits restored, baseline metrics/chart sources and tested input values re-read. No LibreOffice execution claimed.

## wholesale-quantity-tier-landed-cost

Exact source SHA-256 `9af9c87442a5555e9d4fc6484396793073976f0a839c2f4ad129ba145d6deda1`. Native chart metadata: one chart, title "At a glance"; 5 Tracker conditional format rules. Baseline Dashboard KPIs [4,7.383333333333334,440,0]; baseline chart cells [["Tier A",8.8],["Tier B",8.1],["Tier C",7.475],["Tier D",7.383333333333334]].

| Synthetic mutation | Actual recalculated KPIs | Verified row and chart evidence |
|---|---|---|
| wholesale-id | [3,7.383333333333334,810,1] | {"G6":null,"H6":null,"I6":"Held missing reference"} {"C12":null} |
| wholesale-missing-price | [3,7.383333333333334,810,1] | {"H6":null,"I6":"Held invalid quote inputs"} {"C12":null} |
| wholesale-zero-price | [4,0.8,40,0] | {"G6":40,"H6":0.8,"I6":"Eligible"} {"C12":0.8} |
| partial B204 | [3,7.383333333333334,810,2] | {"I204":"Held missing reference","I205":""}  |

Restoration: PASS; original tested inputs, all baseline KPI values and chart source values restored.

## returns-refunds-reconciliation

Exact source SHA-256 `64e11a9b5eb3403b5f25dd4d582508a5e467be41930b1b3a1a1c479131e4435e`. Native chart metadata: one chart, title "At a glance"; 10 Tracker conditional format rules. Baseline Dashboard KPIs [105,80,30,0,5,0,0]; baseline chart cells [["Website",55,60],["Marketplace",50,20],["Direct",0,0],["Other",0,0]].

| Synthetic mutation | Actual recalculated KPIs | Verified row and chart evidence |
|---|---|---|
| refund-id | [55,60,0,1,5,30,0] | {"F7":null,"G7":"Held missing reference","H7":"Held missing reference","I7":30} {"C15":0,"D15":0} |
| refund-excess-id | [80,50,30,1,0,0,5] | {"F8":null,"G8":"Held missing reference","I8":-5} {"C14":30,"D14":30} |
| refund-missing-paid | [55,60,0,1,5,0,0] | {"F7":null,"H7":"Held missing/invalid amount","I7":null} {"C15":0,"D15":0} |
| refund-zero-paid | [105,60,50,0,5,0,0] | {"F7":50,"G7":"Pending","H7":"Eligible"} {"C15":50,"D15":0} |
| partial B204 | [105,80,30,1,5,0,0] | {"H204":"Held missing reference","H205":""}  |

Restoration: PASS; original tested inputs, all baseline KPI values and chart source values restored.

## event-session-capacity-check-in

Exact source SHA-256 `4dd28cdb1e1be977923425da2c70eba5c4a98981f8cd436c33124cd51386874b`. Native chart metadata: one chart, title "At a glance"; 10 Tracker conditional format rules. Baseline Dashboard KPIs [120,1,27,0,0]; baseline chart cells [["Workshop",100,76],["Meetup",25,22],["Talk",20,22],["Other",0,0]].

| Synthetic mutation | Actual recalculated KPIs | Verified row and chart evidence |
|---|---|---|
| event-id | [98,0,27,1,1] | {"H9":null,"I9":null,"J9":null,"K9":"Held missing reference","L9":-2,"M9":null} {"C14":0,"D14":0} |
| event-missing-count | [98,0,27,1,0] | {"I9":null,"K9":"Held missing/invalid count","L9":null} {"C14":0,"D14":0} |
| event-zero-count | [115,0,30,0,0] | {"H9":18,"I9":17,"J9":3,"K9":"Eligible","L9":null} {"C14":20,"D14":17} |
| event-duplicate | [67,0,18,2,1] | {"K6":"Held duplicate session","K9":"Held duplicate session","L9":-2} {"C12":60,"D12":45,"C14":0,"D14":0} |
| partial B204 | [120,1,27,1,0] | {"K204":"Held missing reference","K205":""}  |

Restoration: PASS; original tested inputs, all baseline KPI values and chart source values restored.

## recurring-maintenance-interval-register

Exact source SHA-256 `9e367207978d4d03f3c8d920c78817d847d382bc7747ab096a6416ed873265d5`. Native chart metadata: one chart, title "At a glance"; 10 Tracker conditional format rules. Baseline Dashboard KPIs [1,2,3,0,0]; baseline chart cells [["Overdue",1],["Due within 7 days",2],["Later",1],["Held",0]].

| Synthetic mutation | Actual recalculated KPIs | Verified row and chart evidence |
|---|---|---|
| maintenance-id | [0,2,2,1,1] | {"E7":null,"F7":null,"G7":"Held missing reference","H7":"Held missing reference","I7":-11} {"C12":0,"C15":1} |
| maintenance-missing-interval | [0,2,2,1,0] | {"E7":null,"H7":"Held invalid interval","I7":null} {"C12":0,"C15":1} |
| maintenance-zero-interval | [0,2,2,1,0] | {"E7":null,"H7":"Held invalid interval","I7":null} {"C12":0,"C15":1} |
| partial B204 | [1,2,3,1,0] | {"H204":"Held missing reference","H205":""}  |

Restoration: PASS; original tested inputs, all baseline KPI values and chart source values restored.

## volunteer-shift-coverage-planner

Exact source SHA-256 `302af27677f700b348ec9589a0c36bf61015cbf893a366c1ff65bd5f3a5ebf04`. Native chart metadata: one chart, title "At a glance"; 10 Tracker conditional format rules. Baseline Dashboard KPIs [15,12,4,0,0]; baseline chart cells [["Welcome",10,9],["Support",3,3],["Setup",2,0],["Other",0,0]].

| Synthetic mutation | Actual recalculated KPIs | Verified row and chart evidence |
|---|---|---|
| volunteer-id | [9,8,2,1,2] | {"G6":null,"H6":"Held missing reference","I6":"Held missing reference","J6":2} {"C12":4,"D12":5} |
| volunteer-missing-confirmed | [9,8,2,1,0] | {"G6":null,"I6":"Held missing/invalid count","J6":null} {"C12":4,"D12":5} |
| volunteer-zero-confirmed | [15,8,8,0,0] | {"G6":6,"H6":"Short","I6":"Eligible"} {"C12":10,"D12":5} |
| partial B204 | [15,12,4,1,0] | {"I204":"Held missing reference","I205":""}  |

Restoration: PASS; original tested inputs, all baseline KPI values and chart source values restored.

## digital-product-bundle-discount-scenarios

Exact source SHA-256 `8cd2d4419dbe98827c5138468a05bf66f9db97eb103ce1ffd97a704d398dec1e`. Native chart metadata: one chart, title "At a glance"; 5 Tracker conditional format rules. Baseline Dashboard KPIs [4,180,0.28,0]; baseline chart cells [["Starter",160],["Pro",180],["Complete",140],["Premium",60]].

| Synthetic mutation | Actual recalculated KPIs | Verified row and chart evidence |
|---|---|---|
| bundle-id | [3,160,0.25,1] | {"G7":null,"H7":null,"I7":null,"J7":"Held missing reference"} {"C13":null} |
| bundle-missing-units | [3,160,0.25,1] | {"I7":null,"J7":"Held invalid scenario inputs"} {"C13":null} |
| bundle-zero-units | [4,160,0.28,0] | {"I7":0,"J7":"Eligible"} {"C13":0} |
| partial B204 | [3,180,0.28,2] | {"J204":"Held missing reference","J205":""}  |

Restoration: PASS; original tested inputs, all baseline KPI values and chart source values restored.

## monthly-project-resource-capacity-forecast

Exact source SHA-256 `5104a1bf75843b30cc2c319d71c83c4c025ea4459a7884acfb6788d96e9293ed`. Native chart metadata: one chart, title "At a glance"; 10 Tracker conditional format rules. Baseline Dashboard KPIs [738,745,50,0,0]; baseline chart cells [["Design",192,180],["Development",450,500],["QA",96,65],["Operations",0,0],["Other",0,0]].

| Synthetic mutation | Actual recalculated KPIs | Verified row and chart evidence |
|---|---|---|
| resource-id | [468,445,20,1,300] | {"H7":null,"I7":null,"J7":"Held missing reference","K7":"Held missing reference","L7":300} {"C13":180,"D13":200} |
| resource-missing-fte | [468,445,20,1,300] | {"K7":"Held missing/invalid hours or focus","L7":300} {"C13":180,"D13":200} |
| resource-zero-fte | [468,745,320,0,0] | {"H7":0,"I7":-300,"J7":"Short","K7":"Eligible"} {"C13":180,"D13":500} |
| partial B204 | [738,745,50,1,0] | {"K204":"Held missing reference","K205":""}  |

Restoration: PASS; original tested inputs, all baseline KPI values and chart source values restored.

For the partial Tier A and Starter cases, the otherwise identified existing logical tier/offer also held for duplicate category while the partial row was held for missing reference; actual chart source became blank. This is conservative duplicate handling, not an improved or silently discarded scenario. All row 205 formula values remained blank. The first wholesale partial check used an incorrect unchanged-baseline expectation; the independently corrected duplicate-case expectation was verified on retest. No worksheet source edits were needed. Native private file IDs deliberately excluded here.


## Dashboard design
All seven exact revised workbook dashboards rendered directly with a local spreadsheet renderer and visually checked against baseline KPI and chart-source sample values. [Local previews](previews/) are not native visual rendering proof. Signed refund excess and gaps, held recorded demand/staffing/capacity exceptions, and explicit blank scenario outcomes are visible in source values and design.
