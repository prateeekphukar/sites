# Appointment Attendance Audit

Product ID: B08-N01

Audit recorded completed/no-show outcomes from supplied occurred appointment records, keeping cancellations, future and unresolved entries outside the attendance-rate denominator.

**Workflow:** Inspect IDs → Verify occurred → Count outcomes → Hold unclear

## Import & configure

1. Import this Markdown page and separately import `data.csv` as a database.
2. Link the database to this page. CSV import does not create views, formulas or automation.
3. Set the suggested types below; replace the fictional records after reviewing the example. ISO timestamps remain Text unless explicitly configured and tested.
4. Optionally export `cover.svg` to PNG and use as a cover.

| Property | Suggested Notion type |
|---|---|
| Audit row reference | Title |
| Appointment ID | Text |
| Slot start/timezone | Text |
| Slot end/timezone | Text |
| Audit as-of/timezone | Text |
| Reported outcome | Select |
| Outcome evidence ref | Text |
| ID validation | Select |
| Date validation | Select |
| Count bucket | Select |
| Review note | Text |

## Workflow

1. Define one audit window and as-of timestamp/timezone from supplied source. Use unique appointment IDs and inspect duplicate/conflicting references before classification; hold unresolved duplicate IDs.
2. Verify occurred slots have ended by the audit timestamp and the recorded outcome evidence is for that exact appointment. Future or unknown does not equal a no-show.
3. Count distinct completed and explicitly recorded no-show only. Denominator = completed + recorded no-show; rate = completed ÷ denominator × 100; if denominator is zero, leave rate unknown. Cancellations separate; hold unresolved duplicates/unknown/future and explain.
4. Reconcile count buckets before review. Do not penalize, contact, cancel, reschedule or modify bookings through this kit.

## Suggested views (manual)

- Count buckets — group by Count bucket; count distinct appointment IDs manually, not rows.
- Review holds — filter Count bucket Hold; check duplicates and future/unknown data.

## Example quality check

Synthetic sample: completed 1, recorded no-show 1, denominator 2, attendance rate 50%; cancellation 1; two distinct unresolved IDs for future/unknown plus one conflicting duplicate ID (2 rows). Hold 3 IDs, 4 rows. No real attendance.

## Data and workflow boundaries

Appointment aliases only; never store names, phones, medical details or private customer records. No booking changes, penalties, reminders or financial advice.

## Market context (reference only)

- [Parent-supplied market example](https://www.etsy.com/listing/4514550857/salon-appointment-booking-calendar-excel): Parent-supplied market reference; not reopened/copied. Original audit model rather than a booking calendar.

Portable Markdown + CSV + SVG. No live Notion database or integrations.
