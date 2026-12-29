# Asset Usage Scope Review

Product ID: B07-N04

Compare a proposed creator asset use against supplied permission evidence, exact version, channel, duration and other stated boundaries.

**Workflow:** Reference → Compare → Flag → Review

## Import & configure

1. Import this Markdown page and import `data.csv` separately as a database.
2. Link the database to the page. CSV import does not create views, formulas or automation.
3. Set the property types below; replace the two fictional records.
4. Optionally export `cover.svg` to PNG and use as a cover.

| Property | Suggested Notion type |
|---|---|
| Usage reference | Title |
| Asset alias | Text |
| Asset version | Text |
| Permission evidence reference | Text |
| Permission version scope | Text |
| Permitted channel stated | Text |
| Requested channel | Text |
| Permitted territory stated | Text |
| Requested territory | Text |
| Permission start date stated | Date |
| Permission end date stated | Date |
| Planned use date | Date |
| Scope comparison state | Select |
| Missing or conflicting evidence | Text |
| Authorized reviewer role | Text |
| Decision evidence ref | Text |

## Workflow

1. Record the asset and exact version; reference supplied permission wording and stated scope. Do not infer ownership or legal rights.
2. Compare proposed channel, geography and planned date against stated restrictions separately. Distinguish explicit match, mismatch and missing dimensions; do not assume permission for paid use, modifications, sublicensing or unmentioned use.
3. Flag mismatch or missing evidence; route manual review to the verified rights owner/authorized role. A match across recorded fields is not a legal clearance.
4. Record only actual decisions from authorized review; a pending comparison does not permit publication, use, modification, sale or transfer.

## Suggested views (manual)

- Mismatch queue — filter Scope comparison state Outside/Unclear; group by Authorized reviewer role.
- Permission evidence check — filter missing evidence reference, date or decision evidence; recheck before planned dates.

## Example quality check

DEMO-01 plans paid social outside the fictional organic blog channel. DEMO-02 matches stated version/channel/territory/date but still needs any other restrictions checked; neither authorizes publication.

## Data and workflow boundaries

Use asset aliases and references rather than private contracts, raw customer assets or credential data. No legal interpretation or automatic licensing, publication or external messages.

## Market context (reference only)

- [Parent-supplied market example](https://www.etsy.com/listing/4566845064/creator-usage-rights-tracker-excel-ugc): Parent-supplied market example only, not reopened or copied. Original evidence comparison workflow.

Portable Markdown + CSV + SVG. No live Notion database, integrations or model tests.
