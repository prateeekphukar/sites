# Cancelled Slot Candidate Match

Product ID: B08-N02

Identify eligible, explicitly opted-in waitlist candidates matching the exact cancelled appointment slot, without sending invitations or creating bookings.

**Workflow:** Verify opening → Check opt-in → Compare fit → Hold or review

## Import & configure

1. Import this Markdown page and separately import `data.csv` as a database.
2. Link the database to this page. CSV import does not create views, formulas or automation.
3. Set the suggested types below; replace the fictional records after reviewing the example. ISO timestamps remain Text unless explicitly configured and tested.
4. Optionally export `cover.svg` to PNG and use as a cover.

| Property | Suggested Notion type |
|---|---|
| Match reference | Title |
| Cancelled slot ID | Text |
| Slot start/timezone | Text |
| Slot duration minutes | Number |
| Slot service | Text |
| Slot provider alias | Text |
| Slot-open evidence ref | Text |
| Candidate alias | Text |
| Candidate opt-in evidence ref | Text |
| Candidate service | Text |
| Candidate provider preference | Text |
| Candidate availability evidence | Text |
| Required duration minutes | Number |
| Match state | Select |
| Reason | Text |
| Review next step | Text |

## Workflow

1. Verify the original cancellation and current open slot evidence, exact service/provider requirement, timestamp/timezone and usable duration. An old cancellation alone does not prove the slot is available.
2. Verify current candidate opt-in and no opt-out/suppression for this specific waitlist use; record reference only. Never infer consent from a previous appointment or mere presence on a list.
3. Compare service, provider, availability interval and required duration. Hold unknown or mismatched preferences or duration exceeding slot. Multiple eligible candidates are review options, not bookings; apply supplied ordering policy only.
4. Mark Eligible for manual review only as descriptive match. Reverify live availability and authorized contact scope separately before actual outreach or booking; this template never sends, books, changes or charges.

## Suggested views (manual)

- Candidate review — filter Match state Eligible for manual review; group Cancelled slot ID.
- Consent/fit holds — filter Match state Hold or missing opt-in evidence.

## Example quality check

Both fictional candidates fit service/provider/time/duration; only Candidate A has current opt-in reference. Candidate B must remain held. Neither candidate is booked or contacted.

## Data and workflow boundaries

Use aliases, no private contact data, real calendar accounts or customer messages. Non-medical appointment examples only. No invitations, bookings, slot reservations, or changes.

## Market context (reference only)

- [Parent-supplied market example](https://n8n.io/workflows/21340-fill-cancelled-appointment-slots-from-a-google-sheets-waitlist-via-gmail/): Parent-supplied market example only, not reopened/copied. Original manual matching gate; not an imitation or automation.

Portable Markdown + CSV + SVG. No live Notion database or integrations.
