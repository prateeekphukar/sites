# Subtitle cue interval conflict audit

**Use case:** Audit overlaps among recorded integer millisecond timing intervals within a declared track/version and media duration.

## Run locally

Node.js 18+, no package dependencies. Keep kit with the shared common.mjs/run.mjs/test.mjs. From batch13/code:

```sh
node run.mjs subtitle-cue-interval-conflict-audit subtitle-cue-interval-conflict-audit/sample.json
node --test test.mjs
```

Copy sample JSON into your own private local file. Use non-sensitive aliases only. Pure module exports `run(input)`, JSON stdout; malformed shapes or invalid numeric types rejected with nonzero exit. Explicit input ≤1 MB, arrays ≤500, trimmed exact case-sensitive IDs ≤80 chars, evidence aliases ≤200. Explicit null means unknown where permitted. No file inspection or modification; tested actual CLI against independently authored full expected.json.

## Input contract

`tracks[]`: trackId, version, mediaMaxMs integer 0–1e12 or null (must be positive), reference alias. `cues[]`: cueId, trackId, version, startMs/endMs integer ±1e12 or null, reference alias. No cue text, transcripts or media expected or accessed.

## Decision logic

Require one declared track, positive duration and reference, unique cue IDs and evidence; exact track version, known positions start ≥0, end >start, end ≤media max. Use half-open [start,end) intervals. Sort valid cues and enumerate every pair with positive overlap (including nested); overlap end is minimum of ends, start maximum of starts; exact touching adjacency not conflict. Invalid, missing, duplicate or out-of-bounds cues held and excluded from pair arithmetic; track overall held if invalid or overlaps, no cue rows held rather than false clear. Unmatched cues listed separately. No assertion about audio/dialogue timing or accessibility.

## Worked sample

T1 A[0,3000), B[500,1500), C[1000,2000), D[3000,4000) yields A/B1000ms, A/C1000ms, B/C500ms. D adjacency is not overlap. E negative, F beyond max, G wrong version held. T2 touching H/I no overlap.

## Limits and confidentiality

Only arithmetic/evidence review of supplied metadata, not actual inspection of artwork, media, audio, transcripts or documents. No guarantee of quality, rights, printer requirements, language accuracy, audio synchronization or compliance. No media conversion, transformation, download or external action. Use only fictional public examples and private authorized working records.

![Original workflow diagram](diagram.svg)
