# In Kind Offer Receipt Quantity Reconcile

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs in-kind-offer-receipt-quantity-reconcile in-kind-offer-receipt-quantity-reconcile/sample.json
node --test test.mjs
```

An independently specified expected.json is provided. Work on a copy of sample.json, not original. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding spaces; empty record ignored, partial record held or explicitly unidentified. JSON output is printed; invalid top-level input exits 1, held business result exits normally.

## Input contract
Specify version and cutoff. Type offer records have id, offer/item/unit, state approved, positive integer quantity, time and evidence; type receipt matches exact offer/item/unit/version, accepted state, time and unique evidence.

## Evidence policy
Partial acceptance explicit. Pending, duplicates, wrong unit/version, before offer/after cutoff, and aggregate overage held. No value, tax or payment.

Review all held and extra records; missing evidence never establishes approval or completion. Preserve prior evidence, correct manually and rerun. Numeric results concern verified observed metadata only; no actual personal data, protected records, credentials, outbound calls, payments, purchasing, technical repair or safety claims.
