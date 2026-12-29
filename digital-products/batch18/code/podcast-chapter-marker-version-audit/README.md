# Podcast Chapter Marker Version Audit

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs podcast-chapter-marker-version-audit podcast-chapter-marker-version-audit/sample.json
node --test test.mjs
```

An independently specified expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial record held or explicitly unidentified. JSON output printed; invalid top-level input exits 1; held business result exits normally.

## Input contract
Episode and revision aliases, positive integer durationMs, boolean startZero, optional minimumSpacingMs ≥0. Expected type expected rows have id, chapter, episode/version, 1-based position. Marker type marker has id/evidence, same chapter/episode/version, integer startMs ≥0 and <duration.

## Evidence policy
Strictly increasing markers; equal/reversed or too-close according to explicit spacing held, including pair conflicts. Unknown/missing keys and stale version held. No actual audio, text, transcripts, playback or platform compliance.

Review all held and extra records. Missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic metadata only. No personal data, protected content, credentials, external calls or account changes.
