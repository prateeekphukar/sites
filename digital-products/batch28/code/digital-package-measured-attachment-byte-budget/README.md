# Digital Package Measured Attachment Byte Budget

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs digital-package-measured-attachment-byte-budget digital-package-measured-attachment-byte-budget/sample.json
node --test test.mjs
```

Independent expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial held/unidentified. Invalid top-level input exits 1, held business result prints JSON and exits normally.

## Input contract
Release/edition, positive maxCount, max perLimit and totalLimit in nonnegative integer bytes. Expected type expected id/slot/scope/rawBytes; measured type measured same scope/slot, id/evidence and packedBytes.

## Evidence policy
Independent measurements only, no compression estimates. Explicit zero valid; complete exact slot set yields separate count, per-slot and total gates, delta and headroom. No platform certification.

Review held and extra records; missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Fictional metadata only; no actual files/paths/access, URL dereferencing, extraction, uploads/downloads, software, privacy, licensing, security, compliance or account claims.
