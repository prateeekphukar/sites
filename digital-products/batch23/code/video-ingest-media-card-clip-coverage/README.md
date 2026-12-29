# Video Ingest Media Card Clip Coverage

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs video-ingest-media-card-clip-coverage video-ingest-media-card-clip-coverage/sample.json
node --test test.mjs
```

Independent expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored; partial held/unidentified. Invalid top-level input exits 1; held business result prints JSON and exits normally.

## Input contract
Project/card/revision aliases. Expected type expected id/clip and matching scope, policy required or optional. Observed type observed same exact scope/key, unique id/evidence and state copied, not-copied, failed.

## Evidence policy
Missing record distinct from explicit failed or not copied. Optional absent excluded. No file paths, drive access, copied media, video/audio or recovery operation.

Review held and extra records; missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic metadata only, no personal data, copyrighted content, real school records, external calls or account changes.
