# Travel Booking Revision Field Reconcile

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs travel-booking-revision-field-reconcile travel-booking-revision-field-reconcile/sample.json
node --test test.mjs
```

An independently specified expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial record held or explicitly unidentified. JSON output printed; invalid top-level input exits 1, held business result exits normally.

## Input contract
Trip/revision aliases and explicit-offset cutoff. Expected type expected and observed type observed with id/booking/type/reference aliases, revision/trip, state confirmed/canceled/not-booked/pending, timed boolean, start/end ISO offset if timed, absent if untimed, observation time and evidence.

## Evidence policy
Equivalent offset instants compare equal. Stale/unknown/wrong revision and duplicate held. No booking search, real itinerary, passenger, payment or connection advice.

Review held and extra records; missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic metadata only. No personal data, protected content, credentials, external calls or account changes.
