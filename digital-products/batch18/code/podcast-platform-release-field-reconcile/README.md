# Podcast Platform Release Field Reconcile

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs podcast-platform-release-field-reconcile podcast-platform-release-field-reconcile/sample.json
node --test test.mjs
```

An independently specified expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial record held or explicitly unidentified. JSON output printed; invalid top-level input exits 1; held business result exits normally.

## Input contract
Episode/version aliases. Expected type expected and observed type observed with id/platform/episode/version, literal title alias, durationMs and episodeNumber nonnegative integers, artwork alias, scheduled/published/not-published state. Observed unique evidence required.

## Evidence policy
Exact field comparison; explicit not published different from missing. Duplicate/conflicting, stale and missing IDs held; known platform retained. No actual show content, account or publication.

Review all held and extra records. Missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic metadata only. No personal data, protected content, credentials, external calls or account changes.
