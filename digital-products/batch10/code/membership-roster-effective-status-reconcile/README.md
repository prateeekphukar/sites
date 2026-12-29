# Membership roster effective status reconcile

**Use case:** Compare an exact as-of roster with explicit chronological membership events and separate future events from effective status.

## Setup and operation

Requires Node.js 18+; no packages, network, credentials or installation besides Node. Keep this folder and adjacent batch-level `common.mjs` and `run.mjs` together. From the Batch10 code directory:

```sh
node run.mjs membership-roster-effective-status-reconcile membership-roster-effective-status-reconcile/sample.json
node --test test.mjs
```

Copy `sample.json` to a different local file and replace the fictional aliases with private records. JSON results printed to stdout; malformed shape, types, timezone, dates or input limits reject with nonzero exit, no side effects. Module exports pure `run(input)`. IDs are trimmed, exact and case-sensitive; text IDs limited to 80 characters, evidence to 200, input file ≤1 MB, record arrays ≤500. Explicit missing/unknown states should be entered as described, never fabricated. Tests compare full sample CLI output to independently authored `expected.json`, with negative and boundary cases.

## Input record contract

`cutoff`: ISO timestamp. `roster[]`: memberId, status active/paused/left/unknown, asOf timestamp or null, evidence or null. `events[]`: eventId, memberId, at timestamp or null, event join/active/pause/resume/leave/unknown, evidence or null.

Timestamp values accept ISO date and hours/minutes, optional seconds, and required Z/explicit offset; all compared as epoch instants. Calendar-date periods use exact ISO dates instead of inferred timestamps. Input fields required unless documented null. No external lookup or account changes.

## Review logic

One roster record per member, asOf exactly cutoff with evidence. Start with no membership and require join; active confirmation allowed from active, pause from active, resume from paused, leave from active/paused. Other transitions and rejoin unsupported in this scoped format and held. Sort events up to cutoff by normalized instant; future events listed separately; unknown date or reused event ID/evidence holds member. Same-time effective events ambiguous and held rather than assuming source order. Unknown or missing effective event evidence holds. Compare resulting state to snapshot, no inference from dues/payment or attendance. Union of known member IDs from roster and events counted; empty denominator null.

## Worked example

A join+pause then future resume; effective paused matches roster. B left vs roster active, C resumes without join, D simultaneous join/pause ambiguous, E missing event history, F missing roster record. 1/6 exact match, 16.67%; future resume listed separately.

## Interpreting output and limits

Use row statuses and reasons to reconcile issues manually, not as authorization for automated consequences. Percentages are rounded to two decimals; null is undefined denominator, not zero coverage. The output covers only supplied records and cannot prove missing records do not exist. The strict ID/evidence model may hold ambiguous data that another format supports; consult this guide before comparing output to spreadsheets or other kits.

No customer data, payment credentials, external contacts, purchases, deletion, live data refresh or automated access enforcement. Keep real records local and private. All examples fictional; no financial or legal advice.

![Workflow diagram](diagram.svg)
