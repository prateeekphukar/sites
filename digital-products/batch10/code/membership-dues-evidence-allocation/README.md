# Membership dues evidence allocation

**Use case:** Reconcile supplied member-period-currency obligations with evidenced receipt allocations, allowing explicit multi-period split receipts and holding ambiguous or overallocated amounts.

## Setup and operation

Requires Node.js 18+; no packages, network, credentials or installation besides Node. Keep this folder and adjacent batch-level `common.mjs` and `run.mjs` together. From the Batch10 code directory:

```sh
node run.mjs membership-dues-evidence-allocation membership-dues-evidence-allocation/sample.json
node --test test.mjs
```

Copy `sample.json` to a different local file and replace the fictional aliases with private records. JSON results printed to stdout; malformed shape, types, timezone, dates or input limits reject with nonzero exit, no side effects. Module exports pure `run(input)`. IDs are trimmed, exact and case-sensitive; text IDs limited to 80 characters, evidence to 200, input file ≤1 MB, record arrays ≤500. Explicit missing/unknown states should be entered as described, never fabricated. Tests compare full sample CLI output to independently authored `expected.json`, with negative and boundary cases.

## Input record contract

`obligations[]`: memberId, period alias, currency three uppercase letters, state due/waived/exempt/unknown, dueMinor integer 0–10,000,000,000 or null, evidence or null. `receipts[]`: receiptId, memberId, currency, periods unique array of explicitly covered period aliases (nonempty for valid receipt), totalMinor integer or null, state confirmed/unknown/reversed, evidence or null. `allocations[]`: unique allocationId, receiptId, memberId, period, currency, amountMinor integer or null. Use integer minor units consistently; no exchange-rate conversion or cross-currency sum.

Timestamp values accept ISO date and hours/minutes, optional seconds, and required Z/explicit offset; all compared as epoch instants. Calendar-date periods use exact ISO dates instead of inferred timestamps. Input fields required unless documented null. No external lookup or account changes.

## Review logic

Require one explicit obligation per member-period-currency, evidence, and due amount >0 for due or 0 for waiver/exemption. First assess each receipt across all allocations: reject missing or ambiguous receipt, unknown/missing evidence, duplicate receipt evidence/alloc IDs, unregistered or ambiguous obligations, member/currency or receipt period mismatch, unknown amounts, and sum > total. A held receipt holds every linked obligation; no partial credit from that receipt. Valid receipt can split across explicit periods, and any unallocated valid receipt amount is reported. Classify valid obligations exact, partial, over, no allocation, waived or exempt; allocations to waived/exempt hold. Report unmatched allocations separately, count distinct obligations only; null ratio if none. All data are supplied records, not bank confirmation. Never charge, collect, contact or enforce access.

## Worked example

A R1 total 1500 INR minor units allocated 1000 Jan + 500 Feb: exact Jan, partial Feb. B receipt 800 allocated 900 holds. C waiver 0 evidenced. D allocation wrong MAR absent from obligations and receipt periods; receipt held/unmatched; Jan no allocation. E USD separately exact. 3/6 obligations documented reconciled.

## Interpreting output and limits

Use row statuses and reasons to reconcile issues manually, not as authorization for automated consequences. Percentages are rounded to two decimals; null is undefined denominator, not zero coverage. The output covers only supplied records and cannot prove missing records do not exist. The strict ID/evidence model may hold ambiguous data that another format supports; consult this guide before comparing output to spreadsheets or other kits.

No customer data, payment credentials, external contacts, purchases, deletion, live data refresh or automated access enforcement. Keep real records local and private. All examples fictional; no financial or legal advice.

![Workflow diagram](diagram.svg)
