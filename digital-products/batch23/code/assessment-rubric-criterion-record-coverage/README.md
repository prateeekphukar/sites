# Assessment Rubric Criterion Record Coverage

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs assessment-rubric-criterion-record-coverage assessment-rubric-criterion-record-coverage/sample.json
node --test test.mjs
```

Independent expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored; partial held/unidentified. Invalid top-level input exits 1; held business result prints JSON and exits normally.

## Input contract
Exercise/revision aliases (no actual student). Expected type expected id/criterion/scope, positive max (up to three decimals), allowExempt boolean. Observed type observed same keys/scope, unique id/evidence, state recorded/not-scored/exempt, points nonnegative ≤max only when recorded.

## Evidence policy
Explicit zero valid, missing not zero. Allowed exempt excluded from scored maximum but included in evidence coverage; no final grade, ranking, pass/fail, judgment or academic decision.

Review held and extra records; missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic metadata only, no personal data, copyrighted content, real school records, external calls or account changes.
