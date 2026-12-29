# Gradebook Category Weight Allocation Audit

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs gradebook-category-weight-allocation-audit gradebook-category-weight-allocation-audit/sample.json
node --test test.mjs
```

Independent expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored; partial held/unidentified. Invalid top-level input exits 1; held business result prints JSON and exits normally.

## Input contract
Configuration/revision aliases; expected type expected id/category/scope, policy required/optional, numeric weight 0–100 with at most two decimals. Observed type observed same keys/scope, unique id/evidence, weight same numeric bounds.

## Evidence policy
Integer basis points sum only complete required evidence, gap = total minus 100.00. Complete but unequal individual weight remains mismatch. Optional excluded. No grading policy, advice, actual scores or people.

Review held and extra records; missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic metadata only, no personal data, copyrighted content, real school records, external calls or account changes.
