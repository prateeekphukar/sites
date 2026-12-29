# Scope Baseline Delta Desk

Product ID: B06-N01

Compare a proposed deliverable change to its last verified baseline, record measured effort/schedule impact and hold implementation until the designated owner decides.

**Workflow:** Baseline → Compare → Impact → Decide

## Import & configure

1. Import this Markdown page and import `data.csv` separately as a database.
2. Link the database to this page; the CSV does not create views, formulas or automation.
3. Set the property types below; replace the two fictional example rows.
4. Optionally convert `cover.svg` to PNG for use as a cover.

| Property | Suggested Notion type |
|---|---|
| Delta reference | Title |
| Baseline version | Text |
| Baseline evidence | Text |
| Deliverable key | Text |
| Baseline acceptance criterion | Text |
| Proposed revised criterion | Text |
| Delta category | Select |
| Current estimated hours | Number |
| Revised estimated hours | Number |
| Effort delta hours | Number |
| Schedule impact evidence | Text |
| Decision owner role | Text |
| Decision state | Select |
| Decision evidence ref | Text |
| Review date | Date |

## Workflow

1. Capture the last agreed baseline version, evidence and criterion for the affected deliverable. Do not substitute a new draft for the baseline.
2. Write a side-by-side proposal and classify it as new, removed, changed, within baseline or unclear. Compare like-for-like estimates: effort delta = revised estimated hours − current estimated hours. Unknown estimates stay blank, not zero.
3. Record dependencies; separate effort hours from elapsed schedule impact. Neither automatically establishes cost or date changes.
4. Route the proposed delta for owner review. Approval requires evidence and scope/version match. Do not implement, charge or silently revise the baseline.

## Suggested views (manual)

- Group by Delta category and Decision state.
- Filter approval state Recorded approval with missing decision evidence, or missing baseline evidence.

## Example quality check

DEMO-01: 7 − 4 = +3 estimated hours, not a verified schedule change; pending so no implementation. DEMO-02: 2 − 2 = 0 hour difference, and fictional approval applies only to that label change.

## Data and workflow boundaries

Use artifact refs and version labels, not private contracts or credentials. Not a binding amendment, price quote, or authorizing workflow.

## Background source

- [Public background reading](https://asana.com/resources/project-baseline): Background on baselines and change impact; the data model is original.

Portable Markdown + CSV + SVG. No live Notion database or external integration.
