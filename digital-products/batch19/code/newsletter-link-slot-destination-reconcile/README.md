# Newsletter Link Slot Destination Reconcile

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs newsletter-link-slot-destination-reconcile newsletter-link-slot-destination-reconcile/sample.json
node --test test.mjs
```

An independently specified expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial record held or explicitly unidentified. JSON output printed; invalid top-level input exits 1, held business result exits normally.

## Input contract
Issue/version. Expected type expected has id/slot, issue/version, policy link/no-link and purpose alias; target alias for link, absent for no-link. Observed type observed same key/scope/policy/purpose/target and unique id/evidence.

## Evidence policy
Exact case-sensitive target alias, no fuzzy match, no URL fetching. Explicit no-link excluded; unexpected target on no-link held. Known link retained denominator if missing admin. No actual emails, sending, recipients, tracking, outreach or compliance claims.

Review held and extra records. Missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic metadata only. No personal data, protected content, credentials, external calls or account changes.
