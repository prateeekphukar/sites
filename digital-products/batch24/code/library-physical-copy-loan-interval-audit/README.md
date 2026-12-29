# Library Physical Copy Loan Interval Audit

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs library-physical-copy-loan-interval-audit library-physical-copy-loan-interval-audit/sample.json
node --test test.mjs
```

Independent expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial held/unidentified. Invalid top-level input exits 1; held business result prints JSON and exits normally.

## Input contract
Library/copy/revision aliases, cutoff YYYY-MM-DD (local calendar). Loan type loan id/loan/evidence and exact scope, state active/returned, checkout local date, returnDate if returned only. Active interval ends cutoff+1 day; returned half-open actual dates, same-day return empty interval.

## Evidence policy
Adjacency allowed; overlap across distinct loans held even if a competing known span has missing admin or duplicate alias. Future/reversed/contradictory held. No actual books/patron data, legal ownership, fines or lending operations.

Review held and extra records; missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic metadata only; no actual names, addresses, patrons, content, personal data, account changes, construction/financial advice, or external action.
