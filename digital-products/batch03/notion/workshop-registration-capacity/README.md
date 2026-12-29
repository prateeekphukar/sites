# Workshop Registration Capacity Desk

Plan workshop seats around a verified capacity, confirmed registrations and a separate waitlist.

**Workflow:** Capacity → Reserve → Confirm → Reconcile

## Import & configure

1. Import this Markdown page into Notion, then import `data.csv` separately as a database.
2. Link the database from this page. CSV import does not create formulas, views or automation.
3. Convert fields to the property types listed below. First column is the title. Replace the two fictional example records.
4. Optionally export the provided original `cover.svg` as PNG and apply as a cover.

| Property | Suggested Notion type |
|---|---|
| Workshop slot | Title |
| Session date | Date |
| Session timezone | Text |
| Safe seat capacity | Number |
| Confirmed seats | Number |
| Held seats | Number |
| Remaining available | Number |
| Waitlisted people | Number |
| Review date | Date |
| State | Select |
| Next action | Text |

## Workflow

1. Set the actual safe session capacity using the organizer-approved limit; identify date, timezone and accountable owner.
2. Track confirmed and legitimately held seats separately. Remaining = safe capacity − confirmed − held. Negative remaining means overcapacity; stop new acceptance and investigate.
3. Keep waitlist counts separate; a waitlist entry is never a confirmation. Do not auto-reserve a new seat without verified availability.
4. Reconcile registration records against authorized source after changes and before the session. This template itself cannot register, contact or book participants.

## Suggested views

- Capacity board — group State and sort Session date.
- Review queue — sort Review date; filter State Open or Full.

## Example quality check

AM: 20 − 14 − 3 = 3 available, 2 waitlisted. PM: 12 − 12 − 0 = 0 available and 4 waitlisted.

## Data and workflow boundaries

Aggregate counts only; do not paste attendee names, email addresses, access needs, private payment information or registration records.

Portable Markdown + CSV + SVG package, not a live Notion database or external integration.
