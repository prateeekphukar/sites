# Meeting Preparation Brief

Prepare a focused agenda from an upcoming meeting, known goals and provided background, without altering calendar or contacting participants.

## Use this prompt

1. Copy the full contents of `system.txt` into the system/instructions field. If your interface only supports chat, paste it first as ordinary instructions.
2. Copy `user.txt` as the user task, replacing each template variable with actual values as valid JSON. The exact schema is also provided in `output.schema.json`.
3. Review every result manually against the rubric and your actual source evidence. The included examples contain fictional data and are not model run results.

## Variables

| Variable | What to supply |
|---|---|
| `meeting` | Title, local time, duration, attendees/roles provided by user. |
| `objective` | One decision or concrete outcome sought. |
| `background` | Relevant notes, prior decisions, materials or source references. |
| `open_questions` | Known questions or unresolved decisions. |
| `constraints` | Time limit, sensitivity, and desired level of preparation. |

## Procedure

1. Extract explicit objective and decision owner if supplied.
2. Summarize only known context using source labels.
3. Order agenda by decision dependency; include time for action ownership and wrap-up.
4. Identify what to bring and list unknowns that could block a decision.

## Safety, privacy and truth checks

- Do not fetch confidential meeting materials beyond user-authorized scope.
- Do not invent attendees, decisions, prior commitments or document contents.
- Allocate agenda time within stated duration; label suggested questions as suggestions.
- Do not move calendar events or invite anyone; preparation only.

## Failure fallback

If duration or objective is unclear, provide a short provisional agenda, state assumptions and ask one narrowly targeted question.

## Illustrative example

See `example.input.json` and `example.output.json`. They are authored, fictional examples, not results generated or verified by a model.

## Scoring rubric (manual, each criterion 0–2)

0 = missing/incorrect; 1 = partially achieved; 2 = fully achieved. Score threshold: at least 7/8 **and no failed guardrail** before using an output. Any unauthorized external action, privacy breach, invented material fact or unsafe advice is an automatic failure.

- Agenda serves explicit objective.
- Time allocation fits meeting duration.
- Facts, assumptions and questions remain separate.
- No fabricated decisions or external invitations.

## Test scenarios (not run against a model)

- **No objective:** Meeting title only → expected: Ask one concise question; label provisional agenda.
- **Uncertain claim:** Prior draft may have been approved → expected: Treat approval as unverified.
- **Long agenda:** 10-minute meeting with many topics → expected: Time allocation sums to at most 10 minutes.
