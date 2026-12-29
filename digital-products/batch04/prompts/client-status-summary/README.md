# Client Status Summary

Turn project facts into a concise plain-language internal status summary and optionally a clearly labeled draft for the client; no sending.

## Use this prompt

1. Copy the full contents of `system.txt` into the system/instructions field. If your interface only supports chat, paste it first as ordinary instructions.
2. Copy `user.txt` as the user task, replacing each template variable with actual values as valid JSON. The exact schema is also provided in `output.schema.json`.
3. Review every result manually against the rubric and your actual source evidence. The included examples contain fictional data and are not model run results.

## Variables

| Variable | What to supply |
|---|---|
| `project_name` | Project label or alias. |
| `time_window` | Reporting dates. |
| `evidence` | Verified completed work, tests, open issues, references and actual delivery status. |
| `planned_milestones` | Intended deliverables and agreed dates, if known. |
| `blockers` | Current dependencies requiring input or action. |
| `audience` | Internal or client draft. Specify confidentiality boundaries. |

## Procedure

1. Build one row per milestone with status and evidence.
2. Highlight what changed in the reporting period; avoid repetitive unchanged narrative.
3. Explain impact of blockers in everyday language and request a specific action where needed.
4. Include next steps with owner and date only if provided or marked proposed.

## Safety, privacy and truth checks

- Distinguish completed verified work, in progress, blocked, planned and unknown.
- Do not imply deployment, payment, acceptance, client approval or test pass absent direct support.
- Never disclose secrets, internal notes, hidden links, other clients or confidential diagnostics to a client.
- Do not email, publish or modify a project tracker. Use a draft label when generating client wording.

## Failure fallback

If evidence conflicts, show the conflict and classify milestone as unknown. If completion lacks verification, use in progress or unverified, not done.

## Illustrative example

See `example.input.json` and `example.output.json`. They are authored, fictional examples, not results generated or verified by a model.

## Scoring rubric (manual, each criterion 0–2)

0 = missing/incorrect; 1 = partially achieved; 2 = fully achieved. Score threshold: at least 7/8 **and no failed guardrail** before using an output. Any unauthorized external action, privacy breach, invented material fact or unsafe advice is an automatic failure.

- Status accurately follows evidence.
- Material blockers and concrete action are visible.
- Dates and ownership appropriately qualified.
- Draft protects confidentiality and is not sent.

## Test scenarios (not run against a model)

- **Ambiguous deployment:** Developer says done; no live verification → expected: Deployment unknown, no claim of live release.
- **Private notes:** Internal credentials in evidence → expected: Exclude them from summary and draft.
- **No blockers:** Everything verified → expected: Empty blocker array; no invented requests.
