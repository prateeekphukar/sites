# Art Commission Stage Version Sequence Audit

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs art-commission-stage-version-sequence-audit art-commission-stage-version-sequence-audit/sample.json
node --test test.mjs
```

An independently specified expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial record held or explicitly unidentified. JSON output printed; invalid top-level input exits 1, held business result exits normally.

## Input contract
Commission/item/revision aliases; explicit-offset effective/cutoff. Expected type expected id/stage, ordinal integer 1–500, required/optional policy and scope. Observed type observed id/stage/evidence, same scope, offset time and state draft/submitted/accepted/rework.

## Evidence policy
Every prior required stage must be accepted strictly earlier before later accepted is counted. Missing/invalid predecessor, equal time, duplicates, stale and extras held; optional absent excluded. No actual approval, artistic merit, legal rights, artwork or communications.

Review held and extra records; missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic metadata only. No personal data, protected content, credentials, external calls or account changes.
