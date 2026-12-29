# Craft Market Booth Session Assignment Audit

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs craft-market-booth-session-assignment-audit craft-market-booth-session-assignment-audit/sample.json
node --test test.mjs
```

Independent expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial held/unidentified. Invalid top-level input exits 1; held business result prints JSON and exits normally.

## Input contract
Market event and layout revision aliases. Expected type expected id/session/slot/vendor, capacity exactly one and same scope. Observed type observed exact scope/session/slot, id/evidence, assigned/unassigned/withdrawn and vendor alias when assigned.

## Evidence policy
One vendor per session; slot and vendor uniqueness checked by session. Reuse in another session allowed. Unknown/duplicate/conflict/stale/missing held. No physical layout, actual vendor choices, crowd safety or payments.

Review held and extra records; missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic metadata only; no actual names, addresses, patrons, content, personal data, account changes, construction/financial advice, or external action.
