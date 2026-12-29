# Sewing Fabric Piece Reservation Check

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs sewing-fabric-piece-reservation-check sewing-fabric-piece-reservation-check/sample.json
node --test test.mjs
```

An independently specified expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial record held or explicitly unidentified. JSON output printed; invalid top-level input exits 1, held business result exits normally.

## Input contract
Version, unit mm or cm. Piece type piece has id/piece/evidence, version/unit, positive integer length and width. Reservation type reservation includes unique reservation alias and id/evidence, same piece/version/unit, positive integer length/width.

## Evidence policy
One-dimensional dedicated length reservations; width separately compared without rotating or nesting. Missing/duplicate/conflicting/overage held; remaining null when unresolved. No cutting instructions, garment fit, material or safety advice.

Review all held and extra records. Missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic metadata only. No personal data, protected artwork or content, credentials, external calls or account changes.
