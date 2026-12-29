# Event Seating Pair Constraint Audit

![Workflow](diagram.svg)

## Run locally
Node.js 18+; no dependencies, credentials, network or account access. Run from this code directory:

```sh
node run.mjs event-seating-pair-constraint-audit event-seating-pair-constraint-audit/sample.json
node --test test.mjs
```

The independently specified full output is expected.json. Duplicate sample.json before editing. Input ≤1 MB, arrays ≤500; IDs are exact nonblank aliases. A wholly empty record is ignored, populated records missing ID are held, logical key remains under review. Input errors exit 1; held results print JSON and exit normally.

## Input contract
Set version (combined event and revision alias), unique people and tables. Assign one person per record with table, evidence and state attending. Each constraint has two distinct guest aliases, rule together/apart, unique ID/evidence and same version.

## Review policy
Unordered pair conflicts, nonattending/unseated guests, duplicates, unknown table and absent evidence hold. No seat assignment, inferred relationship or capacity/safety claim.

1. Freeze the scope and record only fictional/minimized aliases and explicit evidence.
2. Review all holds and unresolved keys; a missing record is not evidence of success.
3. Correct source records manually and rerun; preserve prior output separately.

No personal data, medical information, grading, actual account/license changes or external actions. Results are limited to provided evidence.
