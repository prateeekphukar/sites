# Recipe yield proportion scale

**Use case:** Recalculate explicit ingredient quantities by a ratio of comparable base and target yields, preserving ingredient units.

## Run locally

Node.js 18+, no packages required. Keep this kit beside shared common.mjs/run.mjs/test.mjs. From this batch's code directory:

```sh
node run.mjs recipe-yield-proportion-scale recipe-yield-proportion-scale/sample.json
node --test test.mjs
```

Copy sample.json to another file and replace the fictional aliases with your own private records. JSON stdout; invalid input exits nonzero. Module exports pure `run(input)`. Explicit input file ≤1 MB, arrays ≤500, trimmed exact case-sensitive identifiers ≤80 chars, evidence ≤200. Timestamp values require ISO date/time with Z or explicit offset; at cutoff included unless explicitly specified. Ordinary fractional measurements are JavaScript finite numbers, not arbitrary precision. Unknown quantities use null. All samples independently authored expected.json and tested through the real CLI.

## Input contract

`recipes[]`: recipeId, revision, baseYield and targetYield finite nonnegative number or null (strictly positive required), baseUnit, targetUnit, baseBasis, targetBasis exact labels, evidence nonblank alias. `ingredients[]`: lineId, recipeId, revision, ingredientId, quantity finite nonnegative number or null, unit exact label, evidence alias.

## Decision logic

Require one recipe definition, positive comparable yields with identical supplied unit and portion-basis labels; match each ingredient by exact recipe ID and revision, unique line ID and unique ingredient ID per recipe. Quantity zero is real zero; null is unknown. On a valid record compute target/base and multiply each quantity, keeping its unit unchanged. Whole recipe held for missing, duplicate, wrong revision, basis/unit or invalid quantities. Factor and output rounded to 12 significant digits; no conversion or density inference. Formula supports finite factor ≤1e9 and scaled quantities ≤1e12; out-of-range holds.

## Worked example

A base 4 and target 6 on same portion basis, factor1.5; 120g→180g, zero stays zero. B base0 held; C target unit mismatch; D wrong revision; E factor 0.5 → 4 from 8. Unmatched line reported.

## Limits

Review findings are based only on supplied synthetic or privately maintained records, not external verification. No external account or action, cooking, food safety, proficiency grading, yarn/needle/fit or pattern instruction. Hold ambiguity for human review instead of inventing missing records. Cross-format schemas may differ; consult this guide before comparing results.

![Workflow diagram](diagram.svg)
