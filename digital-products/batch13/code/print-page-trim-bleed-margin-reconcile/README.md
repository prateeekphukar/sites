# Print page trim bleed margin reconcile

**Use case:** Compare supplied signed trim/bleed page-box coordinates against required dimensions, explicit tolerance and four individual minimum bleed values.

## Run locally

Node.js 18+, no package dependencies. Keep kit with the shared common.mjs/run.mjs/test.mjs. From batch13/code:

```sh
node run.mjs print-page-trim-bleed-margin-reconcile print-page-trim-bleed-margin-reconcile/sample.json
node --test test.mjs
```

Copy sample JSON into your own private local file. Use non-sensitive aliases only. Pure module exports `run(input)`, JSON stdout; malformed shapes or invalid numeric types rejected with nonzero exit. Explicit input ≤1 MB, arrays ≤500, trimmed exact case-sensitive IDs ≤80 chars, evidence aliases ≤200. Explicit null means unknown where permitted. No file inspection or modification; tested actual CLI against independently authored full expected.json.

## Input contract

`requirements[]`: pageId, version, unit exact common label, positive width/height, minimumBleed object with left/right/top/bottom nonnegative values, tolerance nonnegative trim-size tolerance (0 exact), reference alias. `observations[]`: recordId, pageId, version, unit, trim and bleed objects each left/right/top/bottom signed values (or null), reference alias. All numeric box/spans/tolerance/minimums ≤1e9 magnitude, maximum 6 decimal places.

## Decision logic

Use signed coordinates x rightward, y downward, each box requires left<right and top<bottom. Require unique evidenced metadata and exact version/unit (no conversions). Convert decimals to integer millionths of common unit for exact bounded arithmetic: width=right−left, height=bottom−top; compare absolute dimension deviations to explicit tolerance inclusively. Containment left/ top trim ≥ bleed, right/bottom trim ≤ bleed; never waive containment or bleed deficit via trim tolerance. Side bleed differences: left=trim.left−bleed.left, right=bleed.right−trim.right, top=trim.top−bleed.top, bottom=bleed.bottom−trim.bottom. deficits=max(0,min−observed) per side; negative observed indicates lack of containment. Reject malformed/excess precision, hold invalid geometry, duplicates, unknown or stale metadata. Return signed side values and exact deficit in supplied units; no compliance promise.

## Worked sample

A trim (0,100,0,50), bleed(−3,103,−3,53) → all sides3. B bleed −2,104,−3,52 → left2, right4, top3,bottom2; deficits left1,bottom1. C bleed left+1 not contained, left−1 deficit4. D width100.1 vs100 tolerance0.1 exact accepted; E wrong revision, F missing held.

## Limits and confidentiality

Only arithmetic/evidence review of supplied metadata, not actual inspection of artwork, media, audio, transcripts or documents. No guarantee of quality, rights, printer requirements, language accuracy, audio synchronization or compliance. No media conversion, transformation, download or external action. Use only fictional public examples and private authorized working records.

![Original workflow diagram](diagram.svg)
