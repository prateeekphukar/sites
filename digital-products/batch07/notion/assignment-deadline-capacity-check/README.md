# Assignment Deadline Capacity

Product ID: B07-N03

Compare remaining assignment effort with real, non-overlapping work slots available before verified deadlines. This coordinates work, not grades.

**Workflow:** Check date → Estimate → Allocate → Review

## Import & configure

1. Import this Markdown page and import `data.csv` separately as a database.
2. Link the database to the page. CSV import does not create views, formulas or automation.
3. Set the property types below; replace the two fictional records.
4. Optionally export `cover.svg` to PNG and use as a cover.

| Property | Suggested Notion type |
|---|---|
| Assignment reference | Title |
| Subject alias | Text |
| Exact due date/time and timezone | Text |
| Deadline evidence reference | Text |
| Required work summary | Text |
| Remaining estimated hours | Number |
| Allocated usable hours before deadline | Number |
| Capacity gap hours | Number |
| Slot evidence reference | Text |
| Deadline verification | Select |
| Capacity state | Select |
| Next check date | Date |
| Next planning step | Text |

## Workflow

1. Record exact deadline/timezone from actual course instructions; if not verified, flag the deadline and avoid claiming it.
2. Estimate remaining effort in hours, not original total. Allocate only available distinct slots that end before the deadline; never count the same slot for two assignments or count breaks.
3. Capacity gap = allocated usable hours − remaining estimated hours. Negative means schedule gap, positive is an estimated buffer. Blank if deadline, remaining effort or slot evidence is unknown.
4. Adjust planning or seek clarification through authorized course workflow. This estimates time feasibility; it cannot complete homework, guarantee submission, grade or extension.

## Suggested views (manual)

- Deadline check — sort exact verified deadline; Text date is not an automatic calendar property.
- Capacity gaps — filter Capacity state Gap/Unknown; reconcile slot references globally.

## Example quality check

DEMO-01: 2 − 3 = −1 hour gap. DEMO-02: 3 − 2 = +1 hour estimated buffer. The two slot sources are described as distinct fictional evidence.

## Data and workflow boundaries

Keep coursework records in the authorized student workspace. No homework answers, grade estimates, deadline extensions or actual submissions.

## Market context (reference only)

- [Parent-supplied market example](https://www.etsy.com/listing/4532012108/assignment-tracker-google-sheets-student): Parent-supplied market example only, not reopened/copied; original capacity-gap workflow differs from a date-only assignment tracker.

Portable Markdown + CSV + SVG. No live Notion database, integrations or model tests.
