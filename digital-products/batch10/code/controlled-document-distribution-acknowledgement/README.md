# Controlled document distribution acknowledgement

**Use case:** Check whether designated recipients have exact revision-specific acknowledgement evidence in chronological order, without interpreting acknowledgement as actual reading.

## Setup and operation

Requires Node.js 18+; no packages, network, credentials or installation besides Node. Keep this folder and adjacent batch-level `common.mjs` and `run.mjs` together. From the Batch10 code directory:

```sh
node run.mjs controlled-document-distribution-acknowledgement controlled-document-distribution-acknowledgement/sample.json
node --test test.mjs
```

Copy `sample.json` to a different local file and replace the fictional aliases with private records. JSON results printed to stdout; malformed shape, types, timezone, dates or input limits reject with nonzero exit, no side effects. Module exports pure `run(input)`. IDs are trimmed, exact and case-sensitive; text IDs limited to 80 characters, evidence to 200, input file ≤1 MB, record arrays ≤500. Explicit missing/unknown states should be entered as described, never fabricated. Tests compare full sample CLI output to independently authored `expected.json`, with negative and boundary cases.

## Input record contract

`cutoff`: ISO timestamp. `documents[]`: documentId, revision, issuedAt or null, issueEvidence or null. `recipients[]`: documentId, recipientId. `acknowledgements[]`: recordId, documentId, recipientId, revision, receivedAt or null, ackAt or null, state acknowledged/unknown/declined, evidence or null.

Timestamp values accept ISO date and hours/minutes, optional seconds, and required Z/explicit offset; all compared as epoch instants. Calendar-date periods use exact ISO dates instead of inferred timestamps. Input fields required unless documented null. No external lookup or account changes.

## Review logic

Require one authoritative current issue per document, issued at or before cutoff with evidence; exactly one designated recipient assignment per document-recipient tuple and one acknowledgement record. Check exact revision and chronology: issue ≤ received ≤ acknowledged ≤ cutoff. Missing, duplicated or ambiguous acknowledgement IDs/references, stale revision or state without evidence hold. Report unknown recipients and unassigned documents separately. Counts distinct designated recipient assignments; empty denominator null. No assertion that acknowledgement proves understanding, agreement, approval or regulatory compliance.

## Worked example

DOC v2 A has a valid acknowledgement. B acknowledged v1, C receipt predates issue, D missing evidence, E no acknowledgement. One exact out of five (20%); unmatched OTHER and unassigned DOC2 hold overall gate.

## Interpreting output and limits

Use row statuses and reasons to reconcile issues manually, not as authorization for automated consequences. Percentages are rounded to two decimals; null is undefined denominator, not zero coverage. The output covers only supplied records and cannot prove missing records do not exist. The strict ID/evidence model may hold ambiguous data that another format supports; consult this guide before comparing output to spreadsheets or other kits.

No customer data, payment credentials, external contacts, purchases, deletion, live data refresh or automated access enforcement. Keep real records local and private. All examples fictional; no financial or legal advice.

![Workflow diagram](diagram.svg)
