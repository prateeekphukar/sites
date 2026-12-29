# Language scenario intent evidence

**Use case:** Organize explicitly assessed intent evidence for a particular versioned scenario and attempt, not general proficiency.

## Run locally

Node.js 18+, no packages required. Keep this kit beside shared common.mjs/run.mjs/test.mjs. From this batch's code directory:

```sh
node run.mjs language-scenario-intent-evidence language-scenario-intent-evidence/sample.json
node --test test.mjs
```

Copy sample.json to another file and replace the fictional aliases with your own private records. JSON stdout; invalid input exits nonzero. Module exports pure `run(input)`. Explicit input file ≤1 MB, arrays ≤500, trimmed exact case-sensitive identifiers ≤80 chars, evidence ≤200. Timestamp values require ISO date/time with Z or explicit offset; at cutoff included unless explicitly specified. Ordinary fractional measurements are JavaScript finite numbers, not arbitrary precision. Unknown quantities use null. All samples independently authored expected.json and tested through the real CLI.

## Input contract

`requirements[]`: scenarioId, revision, intentId, rubric reference alias. `attempts[]`: attemptId, scenarioId, revision, reference alias. `evidence[]`: recordId, attemptId, scenarioId, revision, intentId, outcome demonstrated/not-demonstrated/unassessed, evaluator reference alias.

## Decision logic

Match exact scenario revision, attempt ID and required intent ID. One unique required intent per version and one attempt definition; one explicit evaluator outcome per intent, unique record/reference. Missing, ambiguous, wrong version, unassessed or unevidenced outcomes held. Unknown intent records and unknown attempts reported separately. Distinct required intent denominator even duplicate definitions; assessed count includes documented not-demonstrated, demonstrated count separate. Each divided by required intents (nonzero denominator), null if absent rubric. Held rows are unknown, not proof of absence. Hold entire attempt review if any held/unexpected evidence. No automated assessment from text.

## Worked example

A requires GREETING, REQUEST and CLARIFY. Greeting demonstrated, request assessed not demonstrated, clarification unassessed hold. 2/3 assessed coverage, 1/3 recorded demonstration (66.67%,33.33%); B duplicate conflicting outcome, wrong version, missing intent; C missing rubric yields null rates.

## Limits

Review findings are based only on supplied synthetic or privately maintained records, not external verification. No external account or action, cooking, food safety, proficiency grading, yarn/needle/fit or pattern instruction. Hold ambiguity for human review instead of inventing missing records. Cross-format schemas may differ; consult this guide before comparing results.

![Workflow diagram](diagram.svg)
