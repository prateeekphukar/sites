# Travel Accommodation Night Coverage Audit

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs travel-accommodation-night-coverage-audit travel-accommodation-night-coverage-audit/sample.json
node --test test.mjs
```

An independently specified expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial record held or explicitly unidentified. JSON output printed; invalid top-level input exits 1, held business result exits normally.

## Input contract
Trip/revision/group aliases, local YYYY-MM-DD start/end half-open, zeroNight boolean true only for explicit zero-night interval. Booking type booking has id/booking/reference, scope, local start/end; observation type observed same plus id/evidence and state confirmed.

## Evidence policy
Exact local dates only, no time-zone guessing; conflicting/duplicate/unconfirmed/outside intervals held. Union excludes invalid evidence and counts overlap once; zero-night distinct and coverage percentage null. No lodging recommendation, booking or safety claim.

Review held and extra records; missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic metadata only. No personal data, protected content, credentials, external calls or account changes.
