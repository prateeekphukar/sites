# Warranty Evidence Readiness

Product ID: B07-N01

Organize supplied receipts, product references and warranty dates so you can find required evidence before requesting help; no entitlement decision.

**Workflow:** Collect → Verify → Prepare → Review

## Import & configure

1. Import this Markdown page and import `data.csv` separately as a database.
2. Link the database to the page. CSV import does not create views, formulas or automation.
3. Set the property types below; replace the two fictional records.
4. Optionally export `cover.svg` to PNG and use as a cover.

| Property | Suggested Notion type |
|---|---|
| Item reference | Title |
| Purchase date from receipt | Date |
| Receipt reference | Text |
| Product or model alias | Text |
| Warranty document reference | Text |
| Recorded start date | Date |
| Recorded end date | Date |
| Date evidence status | Select |
| Coverage wording reference | Text |
| Missing evidence | Text |
| Review date | Date |
| Readiness | Select |

## Workflow

1. Use product aliases and receipt/document references. Record purchase, start and end dates exactly as supported by the corresponding supplied record; do not infer a warranty from purchase alone.
2. Check date consistency and whether the document applies to the exact product/version and purchase channel. Unknown dates stay blank and conflicting dates remain flagged.
3. List missing evidence and set a personal review date; this is a reminder to inspect records, not a legal deadline or claim instruction.
4. Evidence ready means documents can be reviewed. It never means the item is covered, a claim is valid, or a company owes anything.

## Suggested views (manual)

- Review queue — filter Readiness Needs evidence; sort Review date.
- Evidence index — group Date evidence status and sort Recorded end date; verify source references.

## Example quality check

WARR-DEMO-01 has fictional receipt and terms with dates; evidence-ready is not coverage. WARR-DEMO-02 lacks term dates and must stay Needs evidence.

## Data and workflow boundaries

Avoid full serial numbers, card data, personal purchase addresses and private receipt images in this shared workspace. No legal interpretation, claims or service contact.

## Market context (reference only)

- [Parent-supplied market example](https://www.etsy.com/listing/4584429761/appliance-warranty-tracker-spreadsheet): Parent-supplied market-example link only, not independently reopened or copied. This original tracker uses evidence readiness rather than spreadsheet warranty entitlement.

Portable Markdown + CSV + SVG. No live Notion database, integrations or model tests.
