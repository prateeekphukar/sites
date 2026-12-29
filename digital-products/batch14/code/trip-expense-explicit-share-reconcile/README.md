# Trip expense explicit-share reconcile

**Local metadata-only evidence reconciliation.** Synthetic aliases only.

![Workflow](diagram.svg)

## Run
From the code directory, Node.js 18+ (no installation or keys):

```sh
node run.mjs trip-expense-explicit-share-reconcile trip-expense-explicit-share-reconcile/sample.json
node --test test.mjs
```

The independent hand-calculated full result is `expected.json`. Copy `sample.json` separately and edit that copy; no files modified by the utility. JSON result is printed to stdout, input failure to stderr with exit 1. Held rows are data results, not process failures.

## Input and policy
Set currency (three uppercase letters), version, unique roster aliases. Record each expense ID, payer, evidence, positive minor-unit paid amount; list each roster member once with explicit nonnegative integer share, including zero.

Hold all conflicting duplicate expense IDs, currency/version mismatches, unknown payers, missing participants and unequal totals. Net is recorded-only, not a payment recommendation; no FX, fairness judgment or bank connection.

## Operating checklist
1. Freeze the declared scope/version and collect the evidence references offline; do not substitute guessed values.
2. Run with a synthetic sample first, then a minimized alias-only local input.
3. Review all holds and coverage; held records do not certify completion. Resolve in original records, keep prior evidence, rerun.
4. Save output separately if needed, and compare versions manually. Never enter actual personal data, credentials, or protected content.

Limits: input ≤1 MB, arrays ≤500 entries. This is not a compliance or completeness guarantee beyond the supplied data. No network, external actions, or account access.
