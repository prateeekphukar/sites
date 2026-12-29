# Event Confirmed Meal Count Reconcile

![Workflow](diagram.svg)

## Run locally
Node.js 18+; no dependencies, credentials, network or account access. Run from this code directory:

```sh
node run.mjs event-confirmed-meal-count-reconcile event-confirmed-meal-count-reconcile/sample.json
node --test test.mjs
```

The independently specified full output is expected.json. Duplicate sample.json before editing. Input ≤1 MB, arrays ≤500; IDs are exact nonblank aliases. A wholly empty record is ignored, populated records missing ID are held, logical key remains under review. Input errors exit 1; held results print JSON and exit normally.

## Input contract
Specify version, cutoff ISO with offset, unique guests/options. Each response has guest, confirmed or declined state and option if confirmed, time and evidence. Each order has option, integer count including zero, version and evidence.

## Review policy
Pending/unknown guests and duplicates hold; declined excluded, order count zero distinct from missing. No dietary or health assumptions and no vendor interaction.

1. Freeze the scope and record only fictional/minimized aliases and explicit evidence.
2. Review all holds and unresolved keys; a missing record is not evidence of success.
3. Correct source records manually and rerun; preserve prior output separately.

No personal data, medical information, grading, actual account/license changes or external actions. Results are limited to provided evidence.
