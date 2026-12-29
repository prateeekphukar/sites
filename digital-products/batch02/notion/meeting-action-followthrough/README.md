# Meeting Action Follow-Through

Convert agreed meeting actions into individually owned tasks and verify execution before closure.

**Workflow:** Agree → Assign → Do → Verify

## Import & configure

1. Import this Markdown page into Notion. Import `data.csv` separately as a database.
2. Link or move that database under the page; the CSV does not create views, formulas or automation.
3. Edit property types to match the table below. First column is the title. Delete or replace the fictional examples.
4. Optionally convert the provided original `cover.svg` to PNG and set it as the page cover.

| Property | Suggested Notion type |
|---|---|
| Action item | Title |
| Meeting reference | Text |
| Agreed outcome | Text |
| Owner alias | Text |
| Acceptance evidence | Text |
| Due date | Date |
| Status | Select |
| Dependency | Text |
| Check-in date | Date |
| Completion reference | Text |

## Workflow

1. Record only an action that was actually agreed, separate from the meeting discussion or decision rationale.
2. Name one accountable owner alias, a due date and an observable acceptance criterion. Record dependencies explicitly.
3. At check-in, verify current state and dependency; update or escalate only through an agreed process.
4. Mark Done only when the completion reference supports the acceptance evidence. Reassign or change dates by agreement, not silently.

## Suggested views

- Action board — group Status.
- Next check-in — filter Status not Done, sort Check-in date.
- Evidence check — filter Status Done and empty Completion reference.

## Example quality check

Role A remains in progress; Role B’s sample completion reference represents fictional evidence.

## Data and workflow boundaries

This is an execution tracker, not a meeting transcript or automatic message sender. Keep confidential meeting notes elsewhere.

This kit is a portable Markdown + CSV + SVG source package. It is not a live Notion database or an integration.
