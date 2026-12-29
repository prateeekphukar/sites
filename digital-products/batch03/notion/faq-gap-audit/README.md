# Support FAQ Gap Audit

Identify repeated unanswered questions and improve documentation coverage without tracking individual support tickets.

**Workflow:** Observe → Gap → Draft → Verify

## Import & configure

1. Import this Markdown page into Notion, then import `data.csv` separately as a database.
2. Link the database from this page. CSV import does not create formulas, views or automation.
3. Convert fields to the property types listed below. First column is the title. Replace the two fictional example records.
4. Optionally export the provided original `cover.svg` as PNG and apply as a cover.

| Property | Suggested Notion type |
|---|---|
| Question theme | Title |
| Product area | Select |
| Observation window | Text |
| Observed instances | Number |
| Existing article ref | Text |
| Coverage | Select |
| Answer risk | Select |
| Proposed documentation action | Text |
| Reviewer role | Select |
| Review date | Date |
| State | Select |

## Workflow

1. Aggregate recurring question themes only from authorized support evidence; do not copy message text or personal data.
2. Choose a defined observation window and count verified instances per theme. Check the current help article before marking Missing, Partial or Covered.
3. Draft a safe update and prioritize recurring high-impact gaps; route sensitive financial, legal or safety questions to a qualified reviewer.
4. Publish only according to authorization. After updating, observe the same theme in a new comparison window to check whether frequency actually changes.

## Suggested views

- Gap backlog — filter Coverage Missing or Partial; sort Observed instances descending.
- Review gate — filter Answer risk Higher and State not Verified.

## Example quality check

Sample export guidance has 7 fictional instances and partial coverage; payment recovery has 3 fictional instances but needs a policy review.

## Data and workflow boundaries

Themes are aggregate and fictional. Do not include identifiable customer messages, live support credentials or unsupported policy claims.

Portable Markdown + CSV + SVG package, not a live Notion database or external integration.
