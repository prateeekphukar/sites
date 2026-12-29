# Knitting swatch gauge comparison

**Use case:** Normalize separately recorded horizontal stitch and vertical row counts to the supplied target reference spans without fit or material recommendation.

## Run locally

Node.js 18+, no packages required. Keep this kit beside shared common.mjs/run.mjs/test.mjs. From this batch's code directory:

```sh
node run.mjs knitting-swatch-gauge-comparison knitting-swatch-gauge-comparison/sample.json
node --test test.mjs
```

Copy sample.json to another file and replace the fictional aliases with your own private records. JSON stdout; invalid input exits nonzero. Module exports pure `run(input)`. Explicit input file ≤1 MB, arrays ≤500, trimmed exact case-sensitive identifiers ≤80 chars, evidence ≤200. Timestamp values require ISO date/time with Z or explicit offset; at cutoff included unless explicitly specified. Ordinary fractional measurements are JavaScript finite numbers, not arbitrary precision. Unknown quantities use null. All samples independently authored expected.json and tested through the real CLI.

## Input contract

`targets[]`: targetId, revision, unit, stitchSpan and rowSpan positive finite quantities, stitchTarget and rowTarget finite nonnegative quantities, reference alias. `swatches[]`: swatchId, targetId, revision, stitchUnit, rowUnit, stitchSpan and rowSpan positive finite numbers, stitchCount and rowCount nonnegative integers ≤1,000,000 or null, reference alias. Amount inputs ≤1e9.

## Decision logic

One uniquely evidenced target and swatch; exact target revision and unit match for both axes, positive measured and reference spans, known counts and unique evidence. Normalize each axis independently: counted / measured span × reference span. Deviation = normalized count − corresponding target count, sign retained. Absolute counts normalized to reference span (12 significant digits), deviations six decimals. Explicit zero counts valid as recorded arithmetic; zero spans held. No unit conversion. Supported normalized count ≤1e12. Unknown target, duplicate records or incompatible units/versions held. Does not validate whether measurements represent a real swatch.

## Worked example

Target stitch reference10cm count20; row reference5cm count12. A count9 over5cm→18, count7 over2.5cm→14; deviations −2/+2. B wrong revision, C mixed unit, D zero span, E unknown target all held. F explicit zero counts compare arithmetically.

## Limits

Review findings are based only on supplied synthetic or privately maintained records, not external verification. No external account or action, cooking, food safety, proficiency grading, yarn/needle/fit or pattern instruction. Hold ambiguity for human review instead of inventing missing records. Cross-format schemas may differ; consult this guide before comparing results.

![Workflow diagram](diagram.svg)
