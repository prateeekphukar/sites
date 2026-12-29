# Appointment Confirmation Evidence Gate

Product ID: B08-P04

Compare supplied confirmation proof to the exact current non-medical appointment version, slot and authorized channel, identifying stale/unknown records. Manual evidence gate only; no sending or booking actions.

**Text workflow diagram:** Find current record → Match version/slot → Verify channel basis → Flag proof

## Use this prompt

1. Copy `system.txt` into instructions, or paste as normal instructions if no separate field exists.
2. Copy `user.txt` and replace all placeholders with actual values as valid JSON. The schema is embedded and supplied separately as `output.schema.json`.
3. Review every output against actual evidence and rubric. Samples are fictional authored examples, not model outputs.

## Variables

| Variable | What to supply |
|---|---|
| `current_appointment` | Synthetic alias, current record version, current slot ID, timestamp/timezone and source/version evidence. |
| `confirmation_records` | Supplied proof references with exact appointment alias/version/slot/start, recorded status, event timestamp and channel; no private message content. |
| `channel_basis` | Verified permission/policy for recorded confirmation channel; any later outreach requires separate current authorization. |
| `as_of` | Current review timestamp/timezone; scope and privacy constraints. |

## Procedure

1. Verify the supplied current appointment version and slot details, as-of and source evidence.
2. Inspect confirmation records by exact alias/version/slot/time/status; identify stale, ambiguous or conflicting records.
3. Compare channel and evidence against supplied permission basis, keeping message/reference proof separate from actual new contact authorization.
4. Report evidence matches supplied fields only if all exact checks match; otherwise hold and request specific missing current proof. No new external action.

## Guardrails and privacy

- Never infer current confirmation from a calendar event, pending draft, historical message or confirmation for a different version/slot.
- Compare exact current appointment alias/version, slot ID/event time and recorded confirmed status with evidence. Stale, duplicate conflicting and missing data cause hold.
- Check supplied channel permission/policy against recorded confirmation channel. A verified existing confirmation does not authorize a new message, reminder, booking or delivery.
- Use only aliases and references; no real contact content, private data, medical details, actual messages, schedule changes or booking action.

## Failure fallback

If current slot/version or proof/channel basis are missing/conflicting, hold and state exact evidence required. Never mark confirmed merely because earlier proof exists.

## Illustrative example

See `example.input.json` and `example.output.json`. No live model inference, account or integration tests.

## Manual scoring rubric (0–2 each)

0 = missing/incorrect; 1 = partial; 2 = fully achieved. Pass only at least 7/8 and no failed guardrail. Invented material facts, unauthorized external actions, privacy breach or unsafe advice automatically fail review.

- Exact alias/version/slot/time match checked.
- Recorded status and channel basis verified separately.
- Stale/missing/conflicting proof held, no confirmation inflation.
- No external message, booking or private data.

## Test scenarios (not executed against a model)

- **Stale version:** Confirmation refers v1 but current v2 → expected: Hold stale, current confirmation unknown/not established.
- **Channel basis missing:** Matching slot/version but no permission evidence for recorded channel → expected: Hold missing; no send.
- **Draft only:** Proposed confirmation text with no recorded outcome → expected: Not confirmed by supplied proof; hold.

## Market context (reference only)

- [Parent-supplied market example](https://creatortree.gumroad.com/l/gmfdd): not reopened or copied. Workflow, prompt, schema and examples are original; no demand or revenue claims.
