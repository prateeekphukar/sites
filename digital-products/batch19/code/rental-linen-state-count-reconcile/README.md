# Rental Linen State Count Reconcile

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs rental-linen-state-count-reconcile rental-linen-state-count-reconcile/sample.json
node --test test.mjs
```

An independently specified expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial record held or explicitly unidentified. JSON output printed; invalid top-level input exits 1, held business result exits normally.

## Input contract
Version. Expected type expected has id/property/snapshot/kind/unit, version/evidence and nonnegative integer total. Observed type bucket has same exact keys plus id/evidence/state/count. Four required bucket aliases: available-clean (recorded available), in-use (recorded in use), away-laundry (recorded away), withdrawn (recorded excluded from circulation).

## Evidence policy
Each item represented in exactly one manually recorded bucket; no inferred assignment. Explicit zero required rather than absent. Unknown, repeated, stale, missing and mismatched total held; no laundering, readiness, safety or procurement advice, stock actions.

Review held and extra records. Missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic metadata only. No personal data, protected content, credentials, external calls or account changes.
