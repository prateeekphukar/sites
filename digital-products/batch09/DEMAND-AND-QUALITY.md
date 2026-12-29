# Batch 09 — move handoff, shared gear and utility readings

Market observations were checked on 29 Dec 2026 (IST), independently of development. These public links establish practical problems and pricing signals, not paid sales for Peedeefff or predictable conversion. The products here are independent implementations, not adaptations of third-party artwork, workflow source, or protected templates.

| Public reference | Observed demand/competition signal |
| --- | --- |
| [Etsy moving planner](https://www.etsy.com/listing/1718587608/moving-planner-google-sheets-home-moving) | $5.99 displayed, 48 item reviews. [Tool checkout](https://www.etsy.com/listing/4512507473/tool-checkout-tracker-excel-template) $9.99, no item reviews. [Utility usage](https://www.etsy.com/listing/4340646123/home-utility-usage-tracker-google-sheets) one item review; no reliable individual price in open snapshot. |
| [Notion moving planner](https://www.notion.com/en-gb/templates/moving-planner-checklist-box-tracker-budget) | Indexed $12; direct snapshot didn't render full price, so price unverified. Free alternatives exist. |
| [Gumroad moving command center](https://scrooge4.gumroad.com/l/moving-home-command-center) | $13 Excel planner and printables. No sales count visible. |
| [Payhip searchable box app](https://payhip.com/b/q5Dtb) | CA$9.40 discounted from CA$20; no reviews. |
| [Creative Market moving kit](https://creativemarket.com/GenesisPrintables/1781510-Moving-Kit-Ultimate-Guide) | $18 displayed, distinct license options, no reviews. Not a reusable asset. |
| [Ko-fi roommate essentials](https://ko-fi.com/s/fe15a74489) | Public listing displays 277 sold; price did not render, possibly free/pay-what-you-want, availability unverified. No paid revenue inferred. |
| [Template.net sign-out sheet](https://www.template.net/editable/375907/weekly-sign-out-sheet) | Subscription-gated tracker; plans from $12/month, not individual purchase price. |
| [Vertex42 inventory](https://www.vertex42.com/ExcelTemplates/inventory-spreadsheet.html) | Free household inventory with photos. |
| [n8n gear-loan listing](https://n8n.io/workflows/21972-track-equipment-loans-waitlists-and-late-returns-with-google-sheets-gmail-telegram-and-deepseek/) | Relevant public workflow; no visible installs or payments. No copied nodes/source. |
| [Upwork event-hire request](https://www.upwork.com/freelance-jobs/apply/Excel-Google-Sheets-Developer-Custom-Inventory-Event-Hire-Management-System_~022121789626994031565/) | Actual indexed buyer brief seeks 300–500-item inventory, concurrent availability and return tracking. Prior-month posting, last viewed three weeks ago and 20–50 proposals in snapshot. Demand signal only, no application or outcome. |
| [BlueTally gear sign-out](https://bluetally.com/resources/equipment-sign-out-sheet) | Free equipment log; paid products require meaningful exception checks rather than merely a list. |

## Workflow scope

- **move-box-arrival-manifest-reconcile** — reconcile dispatched IDs/target rooms with observed arrivals; missing, unexpected, wrong room and duplicate holds. Packing is not arrival.
- **move-item-condition-evidence-pair** — inspect recorded before/after condition evidence references and dates; hold missing, conflicting, repeated evidence; no liability or insurance determination.
- **shared-home-essentials-assignment-conflict** — find overlapping commitments, ownership gaps and quantity conflicts for shared setup supplies. Personal items excluded; no purchasing.
- **shared-gear-loan-capacity-check** — compare simultaneous confirmed quantity requests against usable quantity; half-open intervals, bounded scope and data validation. No real reservations.
- **gear-return-inspection-clearance** — compare component counts and recorded return/inspection evidence. Missing, damaged and uninspected items held; not equipment safety certification.
- **utility-meter-reading-discrepancy** — compare same meter/unit/period observed deltas with reported usage using explicit tolerance; no inference of reset/rollover or costs. Tracking only, no billing/financial/legal advice.

Each workflow family is a distinct practical decision process, not a cosmetic variant. Platform-specific formats count separately in the category view, not as extra unique template workflows. Use your own private workspace for real customer/household data. This repo contains only synthetic data and public reference links. Native Notion/Obsidian rendering, live n8n execution and agent/model inference are not assumed; see each kit's proof level.

Pricing hypotheses (not listing/transaction): moving evidence $2.49–3.49, gear $3.99–5.99 for combined review utility, meter $2.49. Free substitutes exist and may be the better choice for basic logs.
