# Product photo shot variant coverage

**Use case:** Review distinct required product shot keys against evidenced capture aliases, separately from optional shots.

## Run locally

Node.js 18+, no package dependencies. Keep kit with the shared common.mjs/run.mjs/test.mjs. From batch13/code:

```sh
node run.mjs product-photo-shot-variant-coverage product-photo-shot-variant-coverage/sample.json
node --test test.mjs
```

Copy sample JSON into your own private local file. Use non-sensitive aliases only. Pure module exports `run(input)`, JSON stdout; malformed shapes or invalid numeric types rejected with nonzero exit. Explicit input ≤1 MB, arrays ≤500, trimmed exact case-sensitive IDs ≤80 chars, evidence aliases ≤200. Explicit null means unknown where permitted. No file inspection or modification; tested actual CLI against independently authored full expected.json.

## Input contract

`required[]`: sku, variant, angle, role, version, required boolean, reference (requirement alias or null). `captures[]`: those exact five key labels, recordId, assetId alias or null, state captured/unknown/missing, reference (capture evidence alias or null).

## Decision logic

Match exact tuple SKU/variant/angle/role/version. One unique requirement and explicit capture row, state captured, nonblank asset/reference. Reused asset aliases, repeated evidence references, duplicate capture IDs, ambiguous capture rows, unknown states, wrong revision capture under an otherwise known key all hold. Extra keys reported separately. Optional required=false excluded from required denominator; duplicate conflicting requirement counted conservatively as one required distinct key, held. One capture counted, not number of files or photos. No visual verification of underlying asset.

## Worked sample

RED front AS1 matched; RED back missing; BLUE front only OLD version held; BLUE side optional missing; GREEN front duplicate captures held. 1/4 required =25%, optional separate; stale and unknown captures listed.

## Limits and confidentiality

Only arithmetic/evidence review of supplied metadata, not actual inspection of artwork, media, audio, transcripts or documents. No guarantee of quality, rights, printer requirements, language accuracy, audio synchronization or compliance. No media conversion, transformation, download or external action. Use only fictional public examples and private authorized working records.

![Original workflow diagram](diagram.svg)
