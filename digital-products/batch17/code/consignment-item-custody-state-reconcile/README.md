# Consignment Item Custody State Reconcile

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs consignment-item-custody-state-reconcile consignment-item-custody-state-reconcile/sample.json
node --test test.mjs
```

An independently specified expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial record held or explicitly unidentified. JSON output printed; invalid top-level input exits 1, held business result exits normally.

## Input contract
Set version and explicit-offset cutoff. Item authority type authority has id/item/owner/venue, allowed venues list including initial venue, evidence and timestamp. Event type event has id, item, owner, version, action intake/transfer/sold/returned, from/to aliases, timestamp/evidence. SOLD is a reserved synthetic terminal alias.

## Evidence policy
Chronological chain begins with declared owner. Only initial intake, authorized venue transfer, terminal sold or returned are allowed. Duplicate or conflicting timestamps, stale version, mismatched from or invalid transition holds and blocks subsequent events; last verified state not certified current. No legal disposition, contact or real custody action.

Review all held and extra records. Missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic metadata only. No personal data, protected artwork or content, credentials, external calls or account changes.
