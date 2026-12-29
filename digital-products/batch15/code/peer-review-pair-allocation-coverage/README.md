# Peer Review Pair Allocation Coverage

![Workflow](diagram.svg)

## Run locally
Node.js 18+; no dependencies, credentials, network or account access. Run from this code directory:

```sh
node run.mjs peer-review-pair-allocation-coverage peer-review-pair-allocation-coverage/sample.json
node --test test.mjs
```

The independently specified full output is expected.json. Duplicate sample.json before editing. Input ≤1 MB, arrays ≤500; IDs are exact nonblank aliases. A wholly empty record is ignored, populated records missing ID are held, logical key remains under review. Input errors exit 1; held results print JSON and exit normally.

## Input contract
Version combines project/round/revision. Roster each with unique ID/person, group alias, eligibility and explicit integer incoming/outgoing quota. Set excludeSameGroup boolean. Allocation rows have reviewer/author aliases and evidence.

## Review policy
No self, unknown, ineligible, excluded same group or duplicate pairs. Only verified edges count; over/under quota held, missing ID not silently removed. No assignment, grade or ranking.

1. Freeze the scope and record only fictional/minimized aliases and explicit evidence.
2. Review all holds and unresolved keys; a missing record is not evidence of success.
3. Correct source records manually and rerun; preserve prior output separately.

No personal data, medical information, grading, actual account/license changes or external actions. Results are limited to provided evidence.
