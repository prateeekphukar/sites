# Kitchen batch observed yield variance

**Use case:** Compare one recorded planned yield to one uniquely evidenced as-of actual yield without inferring the cause of the difference.

## Run locally

Node.js 18+, no packages required. Keep this kit beside shared common.mjs/run.mjs/test.mjs. From this batch's code directory:

```sh
node run.mjs kitchen-batch-observed-yield-variance kitchen-batch-observed-yield-variance/sample.json
node --test test.mjs
```

Copy sample.json to another file and replace the fictional aliases with your own private records. JSON stdout; invalid input exits nonzero. Module exports pure `run(input)`. Explicit input file ≤1 MB, arrays ≤500, trimmed exact case-sensitive identifiers ≤80 chars, evidence ≤200. Timestamp values require ISO date/time with Z or explicit offset; at cutoff included unless explicitly specified. Ordinary fractional measurements are JavaScript finite numbers, not arbitrary precision. Unknown quantities use null. All samples independently authored expected.json and tested through the real CLI.

## Input contract

`cutoff`: explicit ISO timestamp. `plans[]`: batchId, revision, unit, planned finite nonnegative quantity or null (must be positive to calculate ratio), evidence alias. `observations[]`: recordId, batchId, revision, unit, actual finite nonnegative quantity or null, at timestamp or null, evidence alias.

## Decision logic

One unique planned batch definition and one actual observation up to and including cutoff, same revision and unit as plan. Future observations separate, null dates hold. Hold duplicates, conflicting actual entries, missing evidence or quantities, wrong unit/version, plan zero. Actual zero valid. Signed variance = actual − planned rounded to six decimals; actual/planned ratio separately rounded to 12 significant digits; not percent. Supported finite ratio ≤1e12. Do not aggregate across incompatible units or infer causes.

## Worked example

A planned100 actual85 → signed variance −15, ratio .85. B actual0 → −100, ratio0 valid. C unit mismatch, D plan0, E future-only held; F actual120 gives +20 and ratio1.2.

## Limits

Review findings are based only on supplied synthetic or privately maintained records, not external verification. No external account or action, cooking, food safety, proficiency grading, yarn/needle/fit or pattern instruction. Hold ambiguity for human review instead of inventing missing records. Cross-format schemas may differ; consult this guide before comparing results.

![Workflow diagram](diagram.svg)
