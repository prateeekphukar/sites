# Report required partition coverage

**Use case:** Check if each expected report data slice is represented by one distinct confirmed record within the exact designated period, without treating refresh activity as completeness.

## Setup and operation

Requires Node.js 18+; no packages, network, credentials or installation besides Node. Keep this folder and adjacent batch-level `common.mjs` and `run.mjs` together. From the Batch10 code directory:

```sh
node run.mjs report-required-partition-coverage report-required-partition-coverage/sample.json
node --test test.mjs
```

Copy `sample.json` to a different local file and replace the fictional aliases with private records. JSON results printed to stdout; malformed shape, types, timezone, dates or input limits reject with nonzero exit, no side effects. Module exports pure `run(input)`. IDs are trimmed, exact and case-sensitive; text IDs limited to 80 characters, evidence to 200, input file ≤1 MB, record arrays ≤500. Explicit missing/unknown states should be entered as described, never fabricated. Tests compare full sample CLI output to independently authored `expected.json`, with negative and boundary cases.

## Input record contract

`periodStart`, `periodEndExclusive`: ISO YYYY-MM-DD, start < end. `expected[]`: sourceId, partitionId, start, end (exclusive), required boolean. `received[]`: sourceId, partitionId, start, end, unique recordId, state confirmed/unknown/failed, evidence and checksum supplied alias or null.

Timestamp values accept ISO date and hours/minutes, optional seconds, and required Z/explicit offset; all compared as epoch instants. Calendar-date periods use exact ISO dates instead of inferred timestamps. Input fields required unless documented null. No external lookup or account changes.

## Review logic

Build exact tuple keys from source, partition and slice range; validate boundaries and match without substring, name or delimiter ambiguity. Hold duplicate expected keys, duplicate received slices or record IDs, duplicate evidence, conflicting checksums, records outside period, absent references, unconfirmed states and missing slices. Checksums are opaque supplied labels, not computed from source files. Denominator is distinct required expected keys including ambiguous expected duplicates conservatively; optional excluded. Unexpected exact keys and out-of-period observations are separate, hold gate. No required keys means null ratio and hold.

## Worked example

Expected required A/P1–P3 plus B/P5. P1 confirmed, P2 missing, P3 duplicated with conflicting checksum, B/P5 has mismatched period. Optional P4 missing. Coverage 1/4, 25%; unexpected and out-of-period records separate.

## Interpreting output and limits

Use row statuses and reasons to reconcile issues manually, not as authorization for automated consequences. Percentages are rounded to two decimals; null is undefined denominator, not zero coverage. The output covers only supplied records and cannot prove missing records do not exist. The strict ID/evidence model may hold ambiguous data that another format supports; consult this guide before comparing output to spreadsheets or other kits.

No customer data, payment credentials, external contacts, purchases, deletion, live data refresh or automated access enforcement. Keep real records local and private. All examples fictional; no financial or legal advice.

![Workflow diagram](diagram.svg)
