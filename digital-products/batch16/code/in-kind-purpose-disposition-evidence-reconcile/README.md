# In Kind Purpose Disposition Evidence Reconcile

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs in-kind-purpose-disposition-evidence-reconcile in-kind-purpose-disposition-evidence-reconcile/sample.json
node --test test.mjs
```

An independently specified expected.json is provided. Work on a copy of sample.json, not original. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding spaces; empty record ignored, partial record held or explicitly unidentified. JSON output is printed; invalid top-level input exits 1, held business result exits normally.

## Input contract
Version and cutoff. Type lot rows have id, lot/item/unit/purpose, destination alias list, state received, approved positive count, time/evidence. Type disposition rows same keys, destination, state received, evidence, positive integer count and time.

## Evidence policy
Assigned/sent not receipt. Duplicates, overdraw, wrong destination, purpose, version or window held. No actual actions or beneficiary decisions.

Review all held and extra records; missing evidence never establishes approval or completion. Preserve prior evidence, correct manually and rerun. Numeric results concern verified observed metadata only; no actual personal data, protected records, credentials, outbound calls, payments, purchasing, technical repair or safety claims.
