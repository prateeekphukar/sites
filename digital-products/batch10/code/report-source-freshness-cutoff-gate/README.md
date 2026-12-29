# Report source freshness at cutoff

**Use case:** Confirm required source refresh records were successful and not too old at the reporting cutoff, distinguishing optional sources from mandatory ones.

## Setup and operation

Requires Node.js 18+; no packages, network, credentials or installation besides Node. Keep this folder and adjacent batch-level `common.mjs` and `run.mjs` together. From the Batch10 code directory:

```sh
node run.mjs report-source-freshness-cutoff-gate report-source-freshness-cutoff-gate/sample.json
node --test test.mjs
```

Copy `sample.json` to a different local file and replace the fictional aliases with private records. JSON results printed to stdout; malformed shape, types, timezone, dates or input limits reject with nonzero exit, no side effects. Module exports pure `run(input)`. IDs are trimmed, exact and case-sensitive; text IDs limited to 80 characters, evidence to 200, input file ≤1 MB, record arrays ≤500. Explicit missing/unknown states should be entered as described, never fabricated. Tests compare full sample CLI output to independently authored `expected.json`, with negative and boundary cases.

## Input record contract

`cutoff`: explicit ISO timestamp (Z or offset). `sources[]`: sourceId, required boolean, maxAgeMinutes integer 0–525600. `refreshes[]`: eventId, sourceId, at timestamp or null, state success/failed/unknown, evidence unique text or null.

Timestamp values accept ISO date and hours/minutes, optional seconds, and required Z/explicit offset; all compared as epoch instants. Calendar-date periods use exact ISO dates instead of inferred timestamps. Input fields required unless documented null. No external lookup or account changes.

## Review logic

Group by source. Review only events at or before cutoff; future events are flagged and held rather than advancing cutoff. A source must have exactly one definition and one latest as-of event with success status, a nonblank unique evidence reference, and age not greater than threshold. Do not use an older successful event to mask latest failure. Unknown dates, ties, duplicate event IDs or evidence anywhere in the source group hold. Required coverage counts distinct sources; ambiguous required definitions are counted conservatively. Optional holds are separate and do not lower required coverage. Unexpected event IDs are separately reported and hold the overall gate. A zero required denominator remains null and holds.

## Worked example

Source A refreshed at 16:30 +05:30 = 11:00 UTC; cutoff 12:00 UTC; elapsed 60 minutes equals its limit, so A is fresh. B is stale by 1 minute. C latest failed. D optional future, E missing, F lacks evidence. 1/5 required (20%) and one unmatched event; gate held.

## Interpreting output and limits

Use row statuses and reasons to reconcile issues manually, not as authorization for automated consequences. Percentages are rounded to two decimals; null is undefined denominator, not zero coverage. The output covers only supplied records and cannot prove missing records do not exist. The strict ID/evidence model may hold ambiguous data that another format supports; consult this guide before comparing output to spreadsheets or other kits.

No customer data, payment credentials, external contacts, purchases, deletion, live data refresh or automated access enforcement. Keep real records local and private. All examples fictional; no financial or legal advice.

![Workflow diagram](diagram.svg)
