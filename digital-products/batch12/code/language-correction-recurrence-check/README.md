# Language correction recurrence check

**Use case:** Review independently assessed later context outcomes for a verified baseline correction and error key.

## Run locally

Node.js 18+, no packages required. Keep this kit beside shared common.mjs/run.mjs/test.mjs. From this batch's code directory:

```sh
node run.mjs language-correction-recurrence-check language-correction-recurrence-check/sample.json
node --test test.mjs
```

Copy sample.json to another file and replace the fictional aliases with your own private records. JSON stdout; invalid input exits nonzero. Module exports pure `run(input)`. Explicit input file ≤1 MB, arrays ≤500, trimmed exact case-sensitive identifiers ≤80 chars, evidence ≤200. Timestamp values require ISO date/time with Z or explicit offset; at cutoff included unless explicitly specified. Ordinary fractional measurements are JavaScript finite numbers, not arbitrary precision. Unknown quantities use null. All samples independently authored expected.json and tested through the real CLI.

## Input contract

`cutoff`: explicit ISO timestamp. `corrections[]`: correctionId, learnerId alias, errorKey, baselineContextId, at timestamp or null, state verified/unverified, reference alias. `evaluations[]`: recordId, correctionId, learnerId, errorKey, contextId, at timestamp or null, outcome recurrence/corrected/unassessed, reference alias.

## Decision logic

Baseline must be unique, verified with evidence timestamp ≤ cutoff. Group later records by correction and distinct context; require exact learner+error key, strictly later than baseline (same timestamp not later), context distinct from baseline, single explicit evidenced outcome and unique record/reference (references unique across baseline and later data). Future records separate; dates unknown hold review; duplicate/conflicting contexts held. No reference reuse as proof of independent evaluation. Assessed denominator is valid later context outcomes (recurrence/corrected), held/unassessed separate. Percentage null when no assessed contexts. Explicit correction label is not earned by algorithm, and observed recurrence does not diagnose proficiency.

## Worked example

A verified baseline, two valid distinct later contexts: recurrence and corrected, ratio1/2 =50%; third future separate. B replay, prior timestamp and conflicted context held; C unverified baseline held; D no evaluation.

## Limits

Review findings are based only on supplied synthetic or privately maintained records, not external verification. No external account or action, cooking, food safety, proficiency grading, yarn/needle/fit or pattern instruction. Hold ambiguity for human review instead of inventing missing records. Cross-format schemas may differ; consult this guide before comparing results.

![Workflow diagram](diagram.svg)
