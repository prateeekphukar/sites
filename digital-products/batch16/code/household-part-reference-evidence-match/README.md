# Household Part Reference Evidence Match

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs household-part-reference-evidence-match household-part-reference-evidence-match/sample.json
node --test test.mjs
```

An independently specified expected.json is provided. Work on a copy of sample.json, not original. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding spaces; empty record ignored, partial record held or explicitly unidentified. JSON output is printed; invalid top-level input exits 1, held business result exits normally.

## Input contract
Specify revision alias. References type reference contain id, item/model/document/part, revision, evidence and allowed boolean. Proposals type proposal use exact same fields, except allowed is not needed.

## Evidence policy
Missing ID, duplicate tuple, conflicting/nonallowed reference or version mismatch held. Only benign desk organizer or stationery accessories, no repair or compatibility certification.

Review all held and extra records; missing evidence never establishes approval or completion. Preserve prior evidence, correct manually and rerun. Numeric results concern verified observed metadata only; no actual personal data, protected records, credentials, outbound calls, payments, purchasing, technical repair or safety claims.
