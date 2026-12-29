# Superseded copy retrieval audit

**Use case:** Review the known register of old document copies against dated withdrawal or replacement records, without changing files or assuming the register is complete.

## Setup and operation

Requires Node.js 18+; no packages, network, credentials or installation besides Node. Keep this folder and adjacent batch-level `common.mjs` and `run.mjs` together. From the Batch10 code directory:

```sh
node run.mjs superseded-document-copy-retrieval-audit superseded-document-copy-retrieval-audit/sample.json
node --test test.mjs
```

Copy `sample.json` to a different local file and replace the fictional aliases with private records. JSON results printed to stdout; malformed shape, types, timezone, dates or input limits reject with nonzero exit, no side effects. Module exports pure `run(input)`. IDs are trimmed, exact and case-sensitive; text IDs limited to 80 characters, evidence to 200, input file ≤1 MB, record arrays ≤500. Explicit missing/unknown states should be entered as described, never fabricated. Tests compare full sample CLI output to independently authored `expected.json`, with negative and boundary cases.

## Input record contract

`cutoff`: ISO timestamp. `documents[]`: documentId, currentRevision, issuedAt or null, issueEvidence or null. `copies[]`: copyId, documentId, oldRevision, location alias. `retrievals[]`: unique recordId, copyId, documentId, oldRevision, state withdrawn/replaced/unknown/reported-missing, replacementRevision or null, at or null, evidence or null.

Timestamp values accept ISO date and hours/minutes, optional seconds, and required Z/explicit offset; all compared as epoch instants. Calendar-date periods use exact ISO dates instead of inferred timestamps. Input fields required unless documented null. No external lookup or account changes.

## Review logic

Require unique copy ID, current issue evidence and old revision different from current. One exact retrieval record per copy, same document and old revision, valid chronology (issue ≤ retrieval ≤ cutoff), explicit withdrawn or replaced with evidence. Replaced must record exact current revision; withdrawn must have no replacement revision. Duplicate IDs/evidence and unmatched retrievals hold; a missing or unknown copy is not recorded retrieved. Ratio uses known distinct copy IDs only, null if no copies. This is not a guarantee all physical or digital copies are gone; no deletion, access change or certification.

## Worked example

A withdrew, B replaced v1 with v2. C claims replacement v1, D no record, E is itself current v2. 2/5 known records matched (40%), unmatched retrieval reported separately.

## Interpreting output and limits

Use row statuses and reasons to reconcile issues manually, not as authorization for automated consequences. Percentages are rounded to two decimals; null is undefined denominator, not zero coverage. The output covers only supplied records and cannot prove missing records do not exist. The strict ID/evidence model may hold ambiguous data that another format supports; consult this guide before comparing output to spreadsheets or other kits.

No customer data, payment credentials, external contacts, purchases, deletion, live data refresh or automated access enforcement. Keep real records local and private. All examples fictional; no financial or legal advice.

![Workflow diagram](diagram.svg)
