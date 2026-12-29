# Tabletop Play Session Record Reconcile

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs tabletop-play-session-record-reconcile tabletop-play-session-record-reconcile/sample.json
node --test test.mjs
```

An independently specified expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial record held or explicitly unidentified. JSON output printed; invalid top-level input exits 1; held business result exits normally.

## Input contract
Session/game/edition/version aliases, YYYY-MM-DD date, integer durationMinutes 0–1440, completed/incomplete state. Expected type expected and observed type observed have unique id, participant alias and complete same scope; observed carries same date/duration/state and unique evidence.

## Evidence policy
Zero duration is explicit, missing unknown; expected/observed records must match. Duplicate/unexpected/missing hold. No actual games, rules, winners, identity, rankings or stakes.

Review all held and extra records. Missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic metadata only. No personal data, protected content, credentials, external calls or account changes.
