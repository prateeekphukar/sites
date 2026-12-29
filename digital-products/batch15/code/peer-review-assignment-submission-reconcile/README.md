# Peer Review Assignment Submission Reconcile

![Workflow](diagram.svg)

## Run locally
Node.js 18+; no dependencies, credentials, network or account access. Run from this code directory:

```sh
node run.mjs peer-review-assignment-submission-reconcile peer-review-assignment-submission-reconcile/sample.json
node --test test.mjs
```

The independently specified full output is expected.json. Duplicate sample.json before editing. Input ≤1 MB, arrays ≤500; IDs are exact nonblank aliases. A wholly empty record is ignored, populated records missing ID are held, logical key remains under review. Input errors exit 1; held results print JSON and exit normally.

## Input contract
Version combines project/round/revision. Assignments have reviewer, author, work and draft aliases, due timestamp and admin ID; submission has same keys/version, exact assignment ID, timestamp and evidence. Set cutoff ISO offset.

## Review policy
Missing, duplicate, wrong version, late or after cutoff held. Missing admin ID retains key. No reading feedback, grading or contact.

1. Freeze the scope and record only fictional/minimized aliases and explicit evidence.
2. Review all holds and unresolved keys; a missing record is not evidence of success.
3. Correct source records manually and rerun; preserve prior output separately.

No personal data, medical information, grading, actual account/license changes or external actions. Results are limited to provided evidence.
