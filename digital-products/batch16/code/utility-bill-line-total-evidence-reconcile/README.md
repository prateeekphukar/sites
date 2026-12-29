# Utility Bill Line Total Evidence Reconcile

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs utility-bill-line-total-evidence-reconcile utility-bill-line-total-evidence-reconcile/sample.json
node --test test.mjs
```

An independently specified expected.json is provided. Work on a copy of sample.json, not original. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding spaces; empty record ignored, partial record held or explicitly unidentified. JSON output is printed; invalid top-level input exits 1, held business result exits normally.

## Input contract
Version, manually declared currency list. Statement type statement with id, statement alias, currency, version, evidence, signed integer total and requiredLines of type required each with id/key. Line type line with id, statement/key/currency/version, evidence and signed integer amount including explicit zero.

## Evidence policy
Known key remains denominator even missing administrative ID. Unknown currency, duplicate/conflict, missing key/value or extra line held; no difference if incomplete set. No tariff, tax, actual payment or financial advice.

Review all held and extra records; missing evidence never establishes approval or completion. Preserve prior evidence, correct manually and rerun. Numeric results concern verified observed metadata only; no actual personal data, protected records, credentials, outbound calls, payments, purchasing, technical repair or safety claims.
