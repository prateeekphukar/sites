# Archive Accession Range Disposition Coverage

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs archive-accession-range-disposition-coverage archive-accession-range-disposition-coverage/sample.json
node --test test.mjs
```

Independent expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial held/unidentified. Invalid top-level input exits 1, held business result prints JSON and exits normally.

## Input contract
Register/version aliases and integer start/end 1–50 inclusive. Interval type interval id/record/evidence, same scope, start/end inclusive in range, state issued/reserved/voided.

## Evidence policy
Interval overlap held even identical state; valid interval union counts each number once. Explicit void/reserved are covered, not gaps. No allocation or actual archive action.

Review held and extra records; missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic aliases only; no real archive records, people, genealogy/DNA/identity inference, ownership, retention, conservation, legal status, access or external actions.
