# Trip settlement record balance reconcile

**Local metadata-only evidence reconciliation.** Synthetic aliases only.

![Workflow](diagram.svg)

## Run
From the code directory, Node.js 18+ (no installation or keys):

```sh
node run.mjs trip-settlement-record-balance-reconcile trip-settlement-record-balance-reconcile/sample.json
node --test test.mjs
```

The independent hand-calculated full result is `expected.json`. Copy `sample.json` separately and edit that copy; no files modified by the utility. JSON result is printed to stdout, input failure to stderr with exit 1. Held rows are data results, not process failures.

## Input and policy
Set currency, version, approval reference and cutoff ISO date-time with offset; opening rows contain unique member and signed integer net with sum zero; transfers carry unique ID/evidence, payer, payee, positive integer amount, time and currency/version.

A recorded payer increases net and payee decreases it. Held transfers do not alter balances. Reject self transfer, unknown member, duplicate ID/evidence, future cutoff, wrong version/currency. No payment instructions or payment execution.

## Operating checklist
1. Freeze the declared scope/version and collect the evidence references offline; do not substitute guessed values.
2. Run with a synthetic sample first, then a minimized alias-only local input.
3. Review all holds and coverage; held records do not certify completion. Resolve in original records, keep prior evidence, rerun.
4. Save output separately if needed, and compare versions manually. Never enter actual personal data, credentials, or protected content.

Limits: input ≤1 MB, arrays ≤500 entries. This is not a compliance or completeness guarantee beyond the supplied data. No network, external actions, or account access.
