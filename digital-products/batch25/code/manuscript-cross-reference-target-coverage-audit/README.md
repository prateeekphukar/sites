# Manuscript Cross Reference Target Coverage Audit

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs manuscript-cross-reference-target-coverage-audit manuscript-cross-reference-target-coverage-audit/sample.json
node --test test.mjs
```

Independent expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial held/unidentified. Invalid top-level input exits 1; held business result prints JSON and exits normally.

## Input contract
Project/revision aliases. Target type target id/target/scope and targetType figure/table/section. Expected type expected id/occurrence/scope with target and targetType. Observed type observed same occurrence/scope, target/type/targetRevision and unique id/evidence.

## Evidence policy
Many occurrences may reference one valid target; duplicate ambiguous target or occurrence held. No text, bibliographic advice, numbering inference, media or actual document access.

Review held and extra records; missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic metadata only; no manuscript text, real identities, proprietary rubrics, actual external submissions, judgments, coffee preparation, health/safety claims, account changes or external actions.
