# Handoff Exception Remediation

Product ID: B06-N02

Track a specific failed handoff acceptance check, corrective work and a fresh retest before treating the item as ready.

**Workflow:** Detect → Correct → Retest → Accept

## Import & configure

1. Import this Markdown page and import `data.csv` separately as a database.
2. Link the database to this page; the CSV does not create views, formulas or automation.
3. Set the property types below; replace the two fictional example rows.
4. Optionally convert `cover.svg` to PNG for use as a cover.

| Property | Suggested Notion type |
|---|---|
| Exception reference | Title |
| Handoff version | Text |
| Deliverable reference | Text |
| Expected acceptance check | Text |
| Observed mismatch | Text |
| Failure evidence ref | Text |
| Blocking handoff | Select |
| Remediation owner role | Text |
| Correction proposal | Text |
| Retest version | Text |
| Retest result | Select |
| Retest evidence ref | Text |
| Recipient acceptance evidence | Text |
| Review date | Date |
| Disposition | Select |

## Workflow

1. Record the failed criterion, exact delivered version and observed mismatch with evidence. Distinguish actual failure from a missing check or unverified expectation.
2. Classify whether it blocks the handoff under provided criteria. Assign a responsible role and concrete correction proposal, not a finished-work claim.
3. Retest the precise criterion on the corrected version; record result and evidence. A revised version alone is not a pass.
4. Close only with successful retest and any required recipient acceptance evidence. Closing one defect does not confirm full delivery.

## Suggested views (manual)

- Filter Blocking handoff Yes and Disposition not Verified closed.
- Filter Retest result Not tested/Failed, group by Remediation owner role.

## Example quality check

HAND-DEMO-01 is open and blocking; HAND-DEMO-02 illustrates versioned corrective work, successful retest and fictional acceptance.

## Data and workflow boundaries

Keep real artifacts and recipient data in the authorized project system; store no secrets. Not a production release, onboarding checklist or acceptance authorization.

## Background source

- [Public background reading](https://asana.com/resources/project-closure): Background on deliverable verification and unfinished work; exception-specific schema is original.

Portable Markdown + CSV + SVG. No live Notion database or external integration.
