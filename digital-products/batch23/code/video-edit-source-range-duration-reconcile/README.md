# Video Edit Source Range Duration Reconcile

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs video-edit-source-range-duration-reconcile video-edit-source-range-duration-reconcile/sample.json
node --test test.mjs
```

Independent expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored; partial held/unidentified. Invalid top-level input exits 1; held business result prints JSON and exits normally.

## Input contract
Clip/revision and positive integer durationMs. Expected type expected id/segment, clip/revision, integer inMs/outMs defining half-open range. Observed type observed same exact scope/range and unique id/evidence, integer reportedMs.

## Evidence policy
Zero in valid; positive range within source only. Difference reported minus calculated. No actual audio/video, copyrighted timings or frame-rate conversion/editing.

Review held and extra records; missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic metadata only, no personal data, copyrighted content, real school records, external calls or account changes.
