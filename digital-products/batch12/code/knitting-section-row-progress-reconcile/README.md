# Knitting section row progress reconcile

**Use case:** Reconcile completed inclusive row ranges with one supplied required section row interval/version without reconstructing a knitting pattern.

## Run locally

Node.js 18+, no packages required. Keep this kit beside shared common.mjs/run.mjs/test.mjs. From this batch's code directory:

```sh
node run.mjs knitting-section-row-progress-reconcile knitting-section-row-progress-reconcile/sample.json
node --test test.mjs
```

Copy sample.json to another file and replace the fictional aliases with your own private records. JSON stdout; invalid input exits nonzero. Module exports pure `run(input)`. Explicit input file ≤1 MB, arrays ≤500, trimmed exact case-sensitive identifiers ≤80 chars, evidence ≤200. Timestamp values require ISO date/time with Z or explicit offset; at cutoff included unless explicitly specified. Ordinary fractional measurements are JavaScript finite numbers, not arbitrary precision. Unknown quantities use null. All samples independently authored expected.json and tested through the real CLI.

## Input contract

`sections[]`: sectionId, revision, startRow/endRow integer 1–1,000,000,000 inclusive, recordStatus recorded/explicit-none/unknown, reference alias. `ranges[]`: recordId, sectionId, revision, startRow/endRow positive integers inclusive, reference alias.

## Decision logic

Require one versioned section interval start ≤ end with evidence. Completed ranges must be exact section revision, individually evidenced and unique record IDs/references, valid within interval, sorted ascending. Adjacent ranges allowed, overlap (including equal endpoints) held, not double counted or merged silently. Count each inclusive range length; list uncovered gaps without clipping invalid ranges. Explicit-none with no ranges = known zero, unknown or contradictory record-status holds with null completed/gaps. Required row count distinct from completed count; percent computed only from positive required interval and valid evidence. Unknown sections separately. No pattern or instructions generated.

## Worked example

A rows1–10 required, recorded1–3 and6–10 yields8/10, gap4–5. B overlapping ranges held, C known zero with whole interval gap, D unknown held, E wrong revision held, F all10 complete.

## Limits

Review findings are based only on supplied synthetic or privately maintained records, not external verification. No external account or action, cooking, food safety, proficiency grading, yarn/needle/fit or pattern instruction. Hold ambiguity for human review instead of inventing missing records. Cross-format schemas may differ; consult this guide before comparing results.

![Workflow diagram](diagram.svg)
