# Purchase Request Authorization Log

Track purchase requests, verified approval requirements and evidence before any authorized buying workflow.

**Workflow:** Request → Check → Review → Record

## Import & configure

1. Import this Markdown page into Notion, then import `data.csv` separately as a database.
2. Link the database to this page. CSV import does not create formulas, views or automation.
3. Convert fields to the suggested types below; the first field is the title. Replace or remove the two fictional sample records.
4. Optionally export the original `cover.svg` as PNG and apply it as the page cover.

| Property | Suggested Notion type |
|---|---|
| Request reference | Title |
| Request purpose | Text |
| Requesting role | Select |
| Currency | Select |
| Estimated total | Number |
| Budget reference | Text |
| Budget availability | Select |
| Required approver role | Text |
| Approval status | Select |
| Approval evidence reference | Text |
| Approval date | Date |
| Order status | Select |
| Review date | Date |

## Workflow

1. Record one justified request, estimated total currency, requested purpose and any budget/evidence reference. Do not assume funds exist or the request has authority.
2. Check the actual purchasing policy and required approver role(s), comparable options and any restricted supplier/item or conflict requirements. Keep policy uncertainty visible.
3. Keep Approval status Pending until an authorized approver has independently granted it. Record the exact approval reference/date and scope. The person maintaining this log must never self-approve unless an explicit authorized policy permits it.
4. Approved does not mean ordered: only the authorized purchasing process may issue orders or payments. Never mark Ordered or delivered based only on an approval.

## Suggested views (manual configuration)

- Awaiting authorization — filter Approval status Pending or Budget availability Unverified.
- Missing evidence gate — filter Approval status Approved and empty Approval evidence reference; correct manually before procurement.

## Example quality check

DEMO-01 is pending and must not be ordered; DEMO-02 has fictional approval but remains Not ordered.

## Data and workflow boundaries

Do not include payment instruments, credentials, private contracts or sensitive supplier terms. This manual tracker cannot authorize, purchase, pay or communicate.

Portable Markdown + CSV + SVG package; not a live Notion database or external integration.
