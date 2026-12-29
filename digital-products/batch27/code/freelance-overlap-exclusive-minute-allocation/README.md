# Freelance Overlap Exclusive Minute Allocation

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs freelance-overlap-exclusive-minute-allocation freelance-overlap-exclusive-minute-allocation/sample.json
node --test test.mjs
```

Independent expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial held/unidentified. Invalid top-level input exits 1, held business result prints JSON and exits normally.

## Input contract
Work alias, start/end [0..2880] half-open, completePair true. Session type session id/project/evidence, same work, positive nested start/end. Exactly two distinct projects required.

## Evidence policy
Unique = duration1+duration2−intersection; contested not allocated to either; exclusive each subtract intersection. Touching zero contested, duplicate/same project/outside held. No billing/time capture.

Review held and extra records; missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Fictional numbered minutes only; no real worker/client data, surveillance, payroll, labor law, tax, contracts, actual payment, calendar/communication, external actions or choosing policies.
