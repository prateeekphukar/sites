# Tabletop Round Score Total Evidence

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs tabletop-round-score-total-evidence tabletop-round-score-total-evidence/sample.json
node --test test.mjs
```

An independently specified expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial record held or explicitly unidentified. JSON output printed; invalid top-level input exits 1; held business result exits normally.

## Input contract
Session/game/version/participant aliases and manually reported signed integer total. Expected type expected rows and score type score rows same scope and round alias, unique ID; scores also evidence and signed integer points including zero.

## Evidence policy
Only full unique round set with exact evidence yields computed sum/difference. Missing, extra, duplicate, stale or mismatched scope held, not automatically zero. No game rules, winner or ranking, betting or payout.

Review all held and extra records. Missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic metadata only. No personal data, protected content, credentials, external calls or account changes.
