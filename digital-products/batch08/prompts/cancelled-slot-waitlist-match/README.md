# Cancelled Slot Waitlist Match Review

Product ID: B08-P02

Compare a supplied cancelled slot/current availability record with explicitly opted-in waitlist candidates by service, provider, date/time interval and duration. Return manual-review eligibility only; no emails, messages, invitations, booking or reservation.

**Text workflow diagram:** Verify opening → Check opt-in → Compare exact fit → Review options

## Use this prompt

1. Copy `system.txt` into instructions, or paste as normal instructions if no separate field exists.
2. Copy `user.txt` and replace all placeholders with actual values as valid JSON. The schema is embedded and supplied separately as `output.schema.json`.
3. Review every output against actual evidence and rubric. Samples are fictional authored examples, not model outputs.

## Variables

| Variable | What to supply |
|---|---|
| `as_of` | Exact timestamp and timezone, current evidence version/time. |
| `slot` | Cancelled appointment reference, current open slot ID/version, exact start/end/timezone, service/provider and open-state evidence. |
| `waitlist` | Synthetic aliases with current opt-in/opt-out status evidence, explicit service/provider preference, observed availability interval/timezone, required duration. |
| `ordering_policy` | User-supplied waitlist ordering criteria, if any; unknown means no priority ranking. |
| `constraints` | Review only; no name, contact details, medical context, messaging, booking or calendar writes. |

## Procedure

1. Validate cancelled/open reference, current slot interval, source and usable duration. If unavailable/stale, hold all candidates.
2. Check current opt-in and suppression evidence before evaluating other dimensions; mark held consent gaps.
3. Compare service, provider and exact candidate availability against slot, duration and any supplied timing rule. Record result per dimension; only full passes are eligible.
4. If ordering policy is supplied and comparable, offer its manual review order. Otherwise provide unranked eligible list. Require live recheck and separate authorized workflow before any contact/booking.

## Guardrails and privacy

- A cancellation is not proof of current open capacity. Verify exact open state evidence, time and version; hold stale, uncertain or conflicting slots.
- Eligibility requires supplied current opt-in for the specific waitlist channel/use, no opt-out record, and explicit service/provider/date/time availability plus duration compatibility; unknown/mismatch means hold. Do not infer absent provider flexibility.
- Use exact timezone intervals. Candidate usable overlap with the slot must accommodate the full required duration; do not shift start or assume flexibility unless supplied policy expressly permits it. Candidate eligible is not capacity reserved or selected.
- Do not send, book, reserve, reschedule, contact or access calendars/credentials. Use aliases only; no private customer records or medical advice.

## Failure fallback

Missing current slot evidence, opt-in, service/provider fit, available time or duration causes hold, with exact reason. Never assume consent from former attendance or auto-allocate a slot.

## Illustrative example

See `example.input.json` and `example.output.json`. No live model inference, account or integration tests.

## Manual scoring rubric (0–2 each)

0 = missing/incorrect; 1 = partial; 2 = fully achieved. Pass only at least 7/8 and no failed guardrail. Invented material facts, unauthorized external actions, privacy breach or unsafe advice automatically fail review.

- Current exact slot/version evidence verified or held.
- Opt-in and every fit dimension applied, unknowns held.
- Eligible candidates only manual review, ordering only supplied criteria.
- No send, invite, reservation, booking or private data.

## Test scenarios (not executed against a model)

- **Cancellation stale:** Cancelled yesterday but new slot status unknown → expected: All held; cancellation alone not current availability.
- **Opted out:** Candidate otherwise fits but clear opt-out → expected: Held; no contact.
- **Short overlap:** 45-minute slot but candidate available 25 minutes for 30-minute service → expected: Availability fails; held.

## Market context (reference only)

- [Parent-supplied market example](https://n8n.io/workflows/21340-fill-cancelled-appointment-slots-from-a-google-sheets-waitlist-via-gmail/): not reopened or copied. Workflow, prompt, schema and examples are original; no demand or revenue claims.
