# Utility Bill Period Coverage Audit

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs utility-bill-period-coverage-audit utility-bill-period-coverage-audit/sample.json
node --test test.mjs
```

An independently specified expected.json is provided. Work on a copy of sample.json, not original. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding spaces; empty record ignored, partial record held or explicitly unidentified. JSON output is printed; invalid top-level input exits 1, held business result exits normally.

## Input contract
Version; expected and bill records type expected/bill with id, service/cycle/unit, evidence, version, start/end YYYY-MM-DD. Each date interval is half-open [start,end).

## Evidence policy
No consumption, physical readings or payments. Wrong revision, duplicate, reversed/outside interval held; union coverage excludes invalid bills and overlaps counted once. Gap/overlap ranges explicit.

Review all held and extra records; missing evidence never establishes approval or completion. Preserve prior evidence, correct manually and rerun. Numeric results concern verified observed metadata only; no actual personal data, protected records, credentials, outbound calls, payments, purchasing, technical repair or safety claims.
