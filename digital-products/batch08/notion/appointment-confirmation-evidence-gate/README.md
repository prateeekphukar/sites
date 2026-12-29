# Appointment Confirmation Gate

Product ID: B08-N04

Compare confirmation record and approved communication channel against the exact current appointment version/slot to expose stale or missing proof, without any sending.

**Workflow:** Find version → Match slot → Check channel → Record proof

## Import & configure

1. Import this Markdown page and separately import `data.csv` as a database.
2. Link the database to this page. CSV import does not create views, formulas or automation.
3. Set the suggested types below; replace the fictional records after reviewing the example. ISO timestamps remain Text unless explicitly configured and tested.
4. Optionally export `cover.svg` to PNG and use as a cover.

| Property | Suggested Notion type |
|---|---|
| Confirmation review reference | Title |
| Appointment alias | Text |
| Current version | Text |
| Current slot ID | Text |
| Current slot start/timezone | Text |
| Confirmation version | Text |
| Confirmation slot ID | Text |
| Confirmation time/source reference | Text |
| Recorded confirmation status | Select |
| Allowed communication channel evidence | Text |
| Recorded confirmation channel | Select |
| Evidence comparison state | Select |
| Next manual check | Text |

## Workflow

1. Verify the appointment alias/current version, slot ID and timestamp/timezone from the authorized record. A copied prior message does not establish current slot or version.
2. Compare the observed confirmation record with exact current appointment version and slot, recorded status, time evidence and channel. Hold stale, missing, conflicting or mismatched proof.
3. Check the supplied channel/permission basis for any communication; an existing confirmation does not authorize a new message or reminder.
4. Mark Evidence matches supplied fields when supported, not booked, delivered or sent by this template. Do not modify schedules, contact people or infer attendance.

## Suggested views (manual)

- Evidence gaps — filter Hold stale proof, Unknown, or missing confirmation ref.
- Channel checks — review matching channel only against actual supplied permission evidence.

## Example quality check

Appointment A v1/SLOT-A1 confirmation does not establish v2/SLOT-A2; hold. B has matching version/slot/channel proof in fictional records only. No messages sent or changes made.

## Data and workflow boundaries

Aliases and source refs only, no actual booking/customer records or messages. Non-medical examples. No sends, scheduling or booking execution.

## Market context (reference only)

- [Parent-supplied market example](https://creatortree.gumroad.com/l/gmfdd): Parent-supplied market reference only, not reopened or copied. Independent evidence gate instead of booking or messaging automation.

Portable Markdown + CSV + SVG. No live Notion database or integrations.
