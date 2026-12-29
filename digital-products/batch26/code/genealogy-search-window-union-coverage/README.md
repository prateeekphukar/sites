# Genealogy Search Window Union Coverage

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs genealogy-search-window-union-coverage genealogy-search-window-union-coverage/sample.json
node --test test.mjs
```

Independent expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial held/unidentified. Invalid top-level input exits 1, held business result prints JSON and exits normally.

## Input contract
Question/collection/query aliases and start/end inclusive 1800–2100, span ≤50. Attempt type attempt id/attempt/receipt and same scope, bounded inclusive start/end, outcome FOUND/NO_RESULT/INACCESSIBLE.

## Evidence policy
Found and no-result complete the searched interval; inaccessible does not. Overlap counted once. Out-of-window, duplicate, malformed held without clipping. No identity or absence inference, actual searching or private records.

Review held and extra records; missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic aliases only; no real archive records, people, genealogy/DNA/identity inference, ownership, retention, conservation, legal status, access or external actions.
