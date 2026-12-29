# Collectible Card Set Variant Copy Coverage

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs collectible-card-set-variant-copy-coverage collectible-card-set-variant-copy-coverage/sample.json
node --test test.mjs
```

Independent expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored; partial held/unidentified. Invalid top-level input exits 1; held business result prints JSON and exits normally.

## Input contract
Set/revision aliases. Expected type expected id/card/variant, policy required/optional, positive target and zeroCopies boolean. Observed type observed same exact keys/scope, id/evidence/copy alias, state owned/not-owned/unknown.

## Evidence policy
Known owned copy counted once; duplicate copy across pairs held, zero copies explicitly affirmed only when no records. Optional absent separate. No cards, appraisal, condition or trading decisions.

Review held and extra records; missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic metadata only, no personal data, copyrighted content, real school records, external calls or account changes.
