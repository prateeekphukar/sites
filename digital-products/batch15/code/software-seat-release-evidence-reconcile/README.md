# Software Seat Release Evidence Reconcile

![Workflow](diagram.svg)

## Run locally
Node.js 18+; no dependencies, credentials, network or account access. Run from this code directory:

```sh
node run.mjs software-seat-release-evidence-reconcile software-seat-release-evidence-reconcile/sample.json
node --test test.mjs
```

The independently specified full output is expected.json. Duplicate sample.json before editing. Input ≤1 MB, arrays ≤500; IDs are exact nonblank aliases. A wholly empty record is ignored, populated records missing ID are held, logical key remains under review. Input errors exit 1; held results print JSON and exit normally.

## Input contract
Version combines workspace/plan snapshot; cutoff ISO offset. Expected release rows specify product/pool/person/seat, requested time and evidence. Recorded release rows carry same keys and version, exact expected ID, positive explicit released state, time and evidence.

## Review policy
Early/late, pending/active, duplicate or mismatched evidence held. No action on accounts, employment, or credentials.

1. Freeze the scope and record only fictional/minimized aliases and explicit evidence.
2. Review all holds and unresolved keys; a missing record is not evidence of success.
3. Correct source records manually and rerun; preserve prior output separately.

No personal data, medical information, grading, actual account/license changes or external actions. Results are limited to provided evidence.
