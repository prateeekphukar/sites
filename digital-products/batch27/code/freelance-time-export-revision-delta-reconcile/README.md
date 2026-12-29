# Freelance Time Export Revision Delta Reconcile

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs freelance-time-export-revision-delta-reconcile freelance-time-export-revision-delta-reconcile/sample.json
node --test test.mjs
```

Independent expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial held/unidentified. Invalid top-level input exits 1, held business result prints JSON and exits normally.

## Input contract
Record/project aliases and distinct old/new revisions, completeInventory and voided booleans. Original type original id/evidence/scope, old revision, minutes. Segment type segment id/segment/evidence/scope,new revision, integer nonnegative minutes; sum ≤2880. Explicit void no segments and separate voidEvidence. Adjustment type adjustment id/evidence/scope, exact old/new revisions, signed minutes −2880..2880.

## Evidence policy
Original never added to replacement, explicit no-change adjustment 0 valid; zero replacement only affirmative void. Missing/duplicate/stale/incorrect sign held. No actual export/invoice/adjustment or payments.

Review held and extra records; missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Fictional numbered minutes only; no real worker/client data, surveillance, payroll, labor law, tax, contracts, actual payment, calendar/communication, external actions or choosing policies.
