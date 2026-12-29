# Newsletter Issue Block Order Evidence

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs newsletter-issue-block-order-evidence newsletter-issue-block-order-evidence/sample.json
node --test test.mjs
```

An independently specified expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial record held or explicitly unidentified. JSON output printed; invalid top-level input exits 1, held business result exits normally.

## Input contract
Issue/version. Expected type expected has id/block/role, issue/version, policy required/optional/excluded; ordinal 1–500 for required/optional. Observed type observed same issue/version/block/role/ordinal, id/evidence.

## Evidence policy
Required distinct key retained even missing ID; absent optional and excluded separately; observed excluded or unexpected held. Ordinals exact and unique, not inferred or compacted when optional missing. No email content, sending, URLs, recipients, tracking or compliance claims.

Review held and extra records. Missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic metadata only. No personal data, protected content, credentials, external calls or account changes.
