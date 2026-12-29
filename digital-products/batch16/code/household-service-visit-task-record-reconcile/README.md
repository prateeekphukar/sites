# Household Service Visit Task Record Reconcile

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs household-service-visit-task-record-reconcile household-service-visit-task-record-reconcile/sample.json
node --test test.mjs
```

An independently specified expected.json is provided. Work on a copy of sample.json, not original. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding spaces; empty record ignored, partial record held or explicitly unidentified. JSON output is printed; invalid top-level input exits 1, held business result exits normally.

## Input contract
Version combines visit-plan revision. Required rows type required have id, visit, task, item, version; observation type observation has these plus evidence, state completed and ISO timestamp with timezone.

## Evidence policy
Known task retains denominator if admin ID missing; unidentified logical keys separate. Duplicate, contrary state, mismatch, late or unknown held. No real service, repair or contact.

Review all held and extra records; missing evidence never establishes approval or completion. Preserve prior evidence, correct manually and rerun. Numeric results concern verified observed metadata only; no actual personal data, protected records, credentials, outbound calls, payments, purchasing, technical repair or safety claims.
