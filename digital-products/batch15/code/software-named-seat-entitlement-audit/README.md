# Software Named Seat Entitlement Audit

![Workflow](diagram.svg)

## Run locally
Node.js 18+; no dependencies, credentials, network or account access. Run from this code directory:

```sh
node run.mjs software-named-seat-entitlement-audit software-named-seat-entitlement-audit/sample.json
node --test test.mjs
```

The independently specified full output is expected.json. Duplicate sample.json before editing. Input ≤1 MB, arrays ≤500; IDs are exact nonblank aliases. A wholly empty record is ignored, populated records missing ID are held, logical key remains under review. Input errors exit 1; held results print JSON and exit normally.

## Input contract
Version combines workspace/plan snapshot; cutoff ISO offset. Entitlement rows have product/pool, limit nonnegative integer, start/end timestamps defining half-open interval, evidence. Assignments have product/pool, seat/person, explicit active/inactive/pending state, time and evidence.

## Review policy
Active only consumes; inactive does not; pending held. Duplicate seat/active user, invalid entitlement and unknown plan held; no definitive remaining when unresolved. No account, billing, compliance or license change.

1. Freeze the scope and record only fictional/minimized aliases and explicit evidence.
2. Review all holds and unresolved keys; a missing record is not evidence of success.
3. Correct source records manually and rerun; preserve prior output separately.

No personal data, medical information, grading, actual account/license changes or external actions. Results are limited to provided evidence.
