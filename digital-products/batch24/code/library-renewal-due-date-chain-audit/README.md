# Library Renewal Due Date Chain Audit

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs library-renewal-due-date-chain-audit library-renewal-due-date-chain-audit/sample.json
node --test test.mjs
```

Independent expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial held/unidentified. Invalid top-level input exits 1; held business result prints JSON and exits normally.

## Input contract
Library/copy/loan/revision, openingDue and reportedFinalDue YYYY-MM-DD, completeChain/zeroRenewals booleans. Expected type expected id/attempt/ordinal and exact scope. Observed type observed matching key/ordinal/scope, id/evidence, state approved/denied/pending, priorDue, newDue if approved only.

## Evidence policy
Strictly later date for approved; denied/pending leave unchanged; unresolved predecessor blocks later. Zero affirmation for empty records. No real patrons, renewals, lending policy, fines, reminders or external actions.

Review held and extra records; missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic metadata only; no actual names, addresses, patrons, content, personal data, account changes, construction/financial advice, or external action.
