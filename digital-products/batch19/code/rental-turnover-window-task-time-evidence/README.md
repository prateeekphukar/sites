# Rental Turnover Window Task Time Evidence

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs rental-turnover-window-task-time-evidence rental-turnover-window-task-time-evidence/sample.json
node --test test.mjs
```

An independently specified expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial record held or explicitly unidentified. JSON output printed; invalid top-level input exits 1, held business result exits normally.

## Input contract
Version/property/turnover, explicit-offset checkout/end. Expected type expected has id/task/version/property/turnover, optional resource alias. Observed type observed exact same keys, id/evidence, matching optional resource and offset start/end timestamps.

## Evidence policy
Half-open task intervals, boundary end allowed, zero/reversed/outside held. Overlap holds only same explicitly declared resource; unassigned resource remains unchecked for overlap. Total task seconds only if complete, not elapsed schedule. No readiness/safety inspection, addresses, access codes, booking or contact.

Review held and extra records. Missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic metadata only. No personal data, protected content, credentials, external calls or account changes.
