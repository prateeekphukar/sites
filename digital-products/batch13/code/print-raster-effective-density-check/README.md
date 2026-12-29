# Print raster effective density check

**Use case:** Calculate directional effective pixels per inch from supplied effective pixel counts and placed physical dimensions against a user-defined threshold.

## Run locally

Node.js 18+, no package dependencies. Keep kit with the shared common.mjs/run.mjs/test.mjs. From batch13/code:

```sh
node run.mjs print-raster-effective-density-check print-raster-effective-density-check/sample.json
node --test test.mjs
```

Copy sample JSON into your own private local file. Use non-sensitive aliases only. Pure module exports `run(input)`, JSON stdout; malformed shapes or invalid numeric types rejected with nonzero exit. Explicit input ≤1 MB, arrays ≤500, trimmed exact case-sensitive IDs ≤80 chars, evidence aliases ≤200. Explicit null means unknown where permitted. No file inspection or modification; tested actual CLI against independently authored full expected.json.

## Input contract

`assets[]`: assetId, version, pixelWidth/pixelHeight integer 0–1e9 or null, reference alias. Use distinct asset/version when effective crop differs. `placements[]`: placementId, assetId, version, width and height finite nonnegative numeric physical spans ≤1e9 or null, unit exact 'in' or 'mm', minPpi finite positive user threshold ≤1e9, reference alias.

## Decision logic

Require unique placement and exact asset/version with evidenced positive effective pixel counts, positive physical width/height and threshold, supported unit, distinct placement evidence. No transformations or inferred crop. Convert mm at 25.4 mm/in exactly; horizontal PPI = pixel width / width(in), vertical analogous. Display PPI to 12 significant digits. Compare thresholds with exact decimal integer cross-products from input number representations, avoiding binary division error at equality; threshold inclusive in both directions. Density below user threshold separate from held data, and unused asset versions separate. Finite display range ≤1e12. This is a user threshold review, not a recommendation.

## Worked sample

Asset 1200×600 placed 4×2in gives 300/300, meets supplied300. Same asset at 101.6×76.2mm (4×3in) gives300/200, only vertical below. Zero placement, old version, zero pixels and unsupported unit held.

## Limits and confidentiality

Only arithmetic/evidence review of supplied metadata, not actual inspection of artwork, media, audio, transcripts or documents. No guarantee of quality, rights, printer requirements, language accuracy, audio synchronization or compliance. No media conversion, transformation, download or external action. Use only fictional public examples and private authorized working records.

![Original workflow diagram](diagram.svg)
