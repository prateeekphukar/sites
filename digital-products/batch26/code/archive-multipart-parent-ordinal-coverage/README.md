# Archive Multipart Parent Ordinal Coverage

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs archive-multipart-parent-ordinal-coverage archive-multipart-parent-ordinal-coverage/sample.json
node --test test.mjs
```

Independent expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial held/unidentified. Invalid top-level input exits 1, held business result prints JSON and exits normally.

## Input contract
Accession/version aliases. Parent type parent id/parent, same scope, count 1–50. Observed type observed id/evidence, parent/ordinal 1..N, unique part alias and exact scope.

## Evidence policy
Correct quantity alone insufficient: each required ordinal exactly one valid physical part; duplicate alias across parents held. Missing admin retains known required count, orphan separate. No actual objects, ownership or handling.

Review held and extra records; missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic aliases only; no real archive records, people, genealogy/DNA/identity inference, ownership, retention, conservation, legal status, access or external actions.
