# Shared Home Essentials Assignment Check

Product ID: B09-N03

Coordinate housemate commitments without double-buying or assuming every household member must contribute. Match shared obligations to explicit item owners and committed quantities, leave personal-only items out.

**Workflow:** Set targets → Group owners → Check totals → Review gaps

## Import and configure

1. Import this Markdown page, then separately import `data.csv` as a database. Link the database to this page. Use a fresh snapshot per move, home or set of loans rather than mixing periods.
2. Set the property types below; keep IDs and evidence aliases as Text. Exact ISO timestamps remain Text unless configured and tested. Keep original CSV as an untouched reference, and review import values before replacing the fictional rows.
3. Add the suggested manual views; status and review notes are human-reviewed annotations, not automation or calculated formulas. Use original records to re-evaluate every outcome after editing.
4. Optionally export `cover.svg` to PNG and use as cover. No external image assets.

| Property | Suggested type |
|---|---|
| Row ref | Title |
| Essential ID | Text |
| Scope | Select |
| Target units | Number |
| Owner alias | Text |
| Commitment units | Number |
| Commitment status | Select |
| Evidence ref | Text |
| Outcome | Select |
| Review note | Text |

## Workflow

1. Agree exact shared item aliases and one whole nonnegative target count per item. Personal-only items stay outside shared totals. Keep tentative suggestions and purchased records separate from explicit commitments; neither a suggestion nor absence is consent.
2. Group exact shared item ID, then inspect repeated row/evidence refs or multiple active commitments for the same owner and item (hold ambiguous; replace only with clear supersession). Hold conflicting scope/targets, invalid numbers, missing evidence/owner on purported confirmed commitment or unknown status. Use distinct owner aliases; a valid split among different owners is allowed.
3. Sum verified confirmed commitment quantities per item; compare against its target. Covered only when equal; Gap when below (including unassigned or tentative-only); Conflict when greater. For overcommitment list affected owners and quantities for manual clarification. Report commitments, never actual ownership or purchases.
4. Review distributed responsibilities manually. Preserve source refs; to resolve a conflict, collect explicit revised commitments and re-run. Report number of distinct shared essentials covered, gaps, conflicts and holds; personal count separate. Never assign a person or purchase on their behalf.

## Suggested views (manual)

- Shared coordination — filter Scope Shared, group Outcome; count distinct essential IDs manually.
- Needs discussion — filter Conflict, Gap or Hold, confirm responsibility with the household before changes.

## Example quality check

KETTLE covered; MOP conflict (2 > 1); CUPS gap (2/6); BIN and LAMP gaps (0/1 each); MAT held; MUG excluded. 6 shared IDs, 1 personal. If MOP target is 2 in both rows, two distinct owners may validly split and the outcome is Covered.

## Data and scope boundaries

Use invented household member aliases only. Do not store addresses, contacts, payment data or sensitive personal preferences. No purchasing, assignment, messaging or collection of money.

## Market context (reference only)

- [Public comparable reviewed in parent demand scan](https://ko-fi.com/s/fe15a74489): topic evidence only, not a source of copied artwork, layout or content. Original review workflow; no claim of verified sales.

Portable Markdown + CSV + original SVG; native Notion import, actual data and automation not verified.
