# Music Practice Tempo Condition Evidence

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs music-practice-tempo-condition-evidence music-practice-tempo-condition-evidence/sample.json
node --test test.mjs
```

An independently specified expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial record held or explicitly unidentified. JSON output printed; invalid top-level input exits 1; held business result exits normally.

## Input contract
Version alias and explicit YYYY-MM-DD cutoff. Target type target with id, exercise/section/context/beatUnit aliases, version/evidence, integer BPM >0 and qualityThreshold 0–100. Attempt type attempt same exact key/version, id/evidence, positive integer BPM, quality 0–100, integer minutes 0–1440, date. Beat unit must be explicit alias, never inferred.

## Evidence policy
Zero recorded practice minutes distinct from missing. Only exact comparable context/beat unit/revision may be tested against numeric threshold. Not actual performance, health or instruction. No music, notation, rhythms, pitch, lyrics or audio.

Review all held and extra records. Missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic metadata only. No personal data, protected content, credentials, external calls or account changes.
