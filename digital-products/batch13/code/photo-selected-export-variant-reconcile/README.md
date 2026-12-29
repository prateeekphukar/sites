# Photo selected export variant reconcile

**Use case:** Review approved source alias/version and required rendition specifications against supplied observed export metadata.

## Run locally

Node.js 18+, no package dependencies. Keep kit with the shared common.mjs/run.mjs/test.mjs. From batch13/code:

```sh
node run.mjs photo-selected-export-variant-reconcile photo-selected-export-variant-reconcile/sample.json
node --test test.mjs
```

Copy sample JSON into your own private local file. Use non-sensitive aliases only. Pure module exports `run(input)`, JSON stdout; malformed shapes or invalid numeric types rejected with nonzero exit. Explicit input ≤1 MB, arrays ≤500, trimmed exact case-sensitive IDs ≤80 chars, evidence aliases ≤200. Explicit null means unknown where permitted. No file inspection or modification; tested actual CLI against independently authored full expected.json.

## Input contract

`required[]`: sourceAssetId, sourceVersion, renditionId, format exact label, width/height integer pixel counts 0–1,000,000 or null, approvedRef alias. `observed[]`: same five metadata fields plus recordId, exportAssetId alias, reference alias.

## Decision logic

Match exact source asset and rendition ID; require unique required row with recorded approved-reference and positive pixel dimensions, then exactly one observed matching source revision and exact format/width/height with explicit alias/evidence. Wrong version, duplicate/reused export alias or reference, missing evidence or one-pixel size mismatch held. Unexpected rendition IDs reported; any held required or unexpected rendition on source holds that source review. Row ratio uses required distinct source/rendition keys, not source assets, and undefined denominator null. Supplied approvedRef is a record, not tool approval.

## Worked sample

A square1000×1000 matches, wide stale V1 held. B square observed 1000×999 held. C thumb exact but extra rendition holds C whole source review. D missing; 2/5 required rendition records matched.

## Limits and confidentiality

Only arithmetic/evidence review of supplied metadata, not actual inspection of artwork, media, audio, transcripts or documents. No guarantee of quality, rights, printer requirements, language accuracy, audio synchronization or compliance. No media conversion, transformation, download or external action. Use only fictional public examples and private authorized working records.

![Original workflow diagram](diagram.svg)
