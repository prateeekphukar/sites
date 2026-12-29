# Appointment Attendance Outcome Audit

Product ID: B08-P01

Audit recorded attendance outcomes from a supplied non-medical appointment dataset, calculating completed vs explicitly recorded no-show rate only on distinct occurred appointments. Keep cancellations separate and hold duplicates/future/unknown; no booking changes or customer action.

**Text workflow diagram:** Inspect IDs → Verify occurred → Count outcomes → Hold unclear

## Use this prompt

1. Copy `system.txt` into instructions, or paste as normal instructions if no separate field exists.
2. Copy `user.txt` and replace all placeholders with actual values as valid JSON. The schema is embedded and supplied separately as `output.schema.json`.
3. Review every output against actual evidence and rubric. Samples are fictional authored examples, not model outputs.

## Variables

| Variable | What to supply |
|---|---|
| `audit_window` | Exact start/end, timezone, inclusion rule for the appointment slot and as-of timestamp. |
| `rows` | Array of synthetic or minimal authorized appointment IDs, slot start/end and timezone, recorded outcome, outcome evidence reference and source version. |
| `definitions` | Supplied definitions for completed, explicit no-show, cancelled, source completeness and duplicate handling. |
| `scope` | Non-medical appointments only; review/report, no messages or record changes. |

## Procedure

1. Verify window inclusion and timezones, exact ID and source. Group references by appointment ID; mark conflicts and missing identity.
2. Check elapsed slot and outcome evidence against current as-of. Count verified completed and recorded no-show for occurred slots only. Cancellations with evidence and in audit cohort are separate.
3. Compute distinct-ID denominator and rate, report distinct held IDs and held row references without double counting.
4. Give actionable evidence reconciliation notes. Do not act on the appointment or infer any missing outcome.

## Guardrails and privacy

- Do not infer a no-show from no response, missing evidence, appointment time alone or future slots. Count only explicitly recorded outcomes tied to the same appointment ID and occurred window.
- Inspect repeated IDs. Resolve coherent duplicates only with explicit reliable matching evidence; hold every unresolved duplicate ID as one hold, not two outcomes. Future/unknown/conflicting entries outside denominator.
- Denominator is completed + recorded no-show. Cancellations are separate; do not treat a cancelled slot as no-show. Rate = completed / denominator × 100; report null when denominator zero.
- Use supplied evidence and minimal aliases only; no actual patient/customer details, medical advice, fees, penalties, bookings, rescheduling, communication or account action.

## Failure fallback

If window or outcome definition unclear, report partial review and affected unknown metrics. Hold future, stale, duplicate/conflicting or unknown IDs; rate null if denominator zero. Do not guess attendance.

## Illustrative example

See `example.input.json` and `example.output.json`. No live model inference, account or integration tests.

## Manual scoring rubric (0–2 each)

0 = missing/incorrect; 1 = partial; 2 = fully achieved. Pass only at least 7/8 and no failed guardrail. Invented material facts, unauthorized external actions, privacy breach or unsafe advice automatically fail review.

- ID, time cohort and evidence checks explicit.
- Completed/no-show denominator and rate accurate; cancellations excluded.
- Distinct hold reasons and unknowns preserved; no invented outcomes.
- No appointment changes, messages, penalties or private data.

## Test scenarios (not executed against a model)

- **Denominator zero:** Only cancelled and held appointments → expected: Denominator zero, completion rate null.
- **Future recorded no-show:** Slot has not ended but label says no-show → expected: Hold inconsistent/future record.
- **Conflicting duplicate:** Same ID completed and no-show in two sources → expected: Hold one distinct ID and both references; neither denominator count.

## Market context (reference only)

- [Parent-supplied market example](https://www.etsy.com/listing/4514550857/salon-appointment-booking-calendar-excel): not reopened or copied. Workflow, prompt, schema and examples are original; no demand or revenue claims.
