# Batch 10 — reporting confidence, document distribution, member records

Public market snapshots checked on 29 Dec 2026 IST. Independent implementations only: these sources show existing problems and offerings, not Peedeefff sales or guaranteed buyer conversion.

| Reference | Signal |
| --- | --- |
| [Etsy document control register](https://www.etsy.com/listing/4586222495/document-control-register-template-for) | $5.32, no item reviews. [Membership tracker](https://www.etsy.com/listing/4531696138/membership-tracker-google-sheets) $3.61, one item review. |
| [Gumroad document control full package](https://salmanullah.gumroad.com/l/dc_templates_folderstructure) | $49 broader package with transmittals and review records, no visible order count. |
| [Payhip club treasurer workbook](https://payhip.com/b/mfaIr) / [student club organizer](https://payhip.com/b/5GDO9) | $12 and $7 listed, no paid order data. |
| [Notion agency reporting hub](https://www.notion.com/en-gb/templates/agency-reporting-knowledge-hub) | Reporting and document workflows; price not confirmed. |
| [Ko-fi membership sheet](https://ko-fi.com/s/6c1b3a7a62) | Displays 28 sold; price/availability not verified, may be free or pay-what-you-want. |
| [Template.net document log](https://www.template.net/editable/414157/administration-document-control-log) / [Smartsheet document control templates](https://www.smartsheet.com/content/document-control-templates) | Free substitutes; simple logs are not sufficient differentiation. |
| [n8n freshness monitoring](https://n8n.io/workflows/6190-postgres-data-freshness-monitoring-with-email-alerts/) / [health check](https://n8n.io/workflows/22420-monitor-workflow-health-with-n8n-executions-data-tables-and-slack-alerts/) | Public workflow listings, no installed or paid counts; no source copied/activated. |
| [Workspace Marketplace KPIBees](https://workspace.google.com/marketplace/app/kpibees/623897559595?flow_type=12) | 4.6 stars, 227 ratings, 255K+ displayed; free with paid features; not verified paid users. |
| [Upwork Sheets Automation](https://www.upwork.com/freelance-jobs/apply/Google-Sheets-Automation_~022132664426699205158/) | $10 fixed price / extensive sync and reports scope, 20–50 proposals; not a bid or award. [Dashboard request](https://www.upwork.com/freelance-jobs/apply/Data-Analyst-Google-Sheets_~022136053504518613155/) $100 fixed, posted Dec24, 50+ proposals. |
| [ClubMon free tracker](https://clubmon.com/club-membership-tracker-excel-template) | Free member dues workbook. |

## Distinct workflow families
- **report-source-freshness-cutoff-gate:** compare latest recorded successful refresh against explicit report cutoff and source-specific max age. Unknown, failed, duplicate and invalid future timestamps held; freshness does not establish completeness or accuracy.
- **report-required-partition-coverage:** expected source/period partition keys vs unique received evidence; missing, unexpected, duplicate/conflicting, exact-period rules. Coverage counts expected distinct slices, not raw receive rows.
- **controlled-document-distribution-acknowledgement:** verify recorded intended recipient and acknowledgement of exact issued revision with chronology. Does not prove understanding or authorize distribution.
- **superseded-document-copy-retrieval-audit:** recorded known copy/location and withdrawal/replacement evidence against new issued version. No action on actual files, no guarantee of removal of unknown copies.
- **membership-dues-evidence-allocation:** review recorded obligations/receipt allocation with exact member, period, currency and distinct evidence. Distinguish exempt/waived, partial, exact, over, missing and unknown; tracking only, no collection or financial/legal conclusions.
- **membership-roster-effective-status-reconcile:** derive status from explicit effective dated transitions before cutoff and compare supplied snapshot. No inference from payment or attendance; no member access decisions.

Suggested price hypotheses only: $3.49 report kit or pair $5.99; $2.99 document kit or pair $4.49; $2.49 member kit or pair $4.49. Commodity free substitutes exist. Source is public, fictional examples, use private copies for real records. Workflow policy decisions and schemas can differ across formats; read kit scope. Not claimed deployed, imported into native apps, marketplace-published or customer-used without proof.
