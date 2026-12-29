# Print Page Trim Bleed Margin Reconciliation

Product ID: B13-N04

Compare recorded page boxes to supplied provider trim geometry and each individual bleed minimum; no actual file inspection or print-ready claim.

**Workflow:** Set trim minima → Match boxes → Check four sides → Review deficits

## Import and configure

1. Create a fresh Notion page and import this Markdown page; separately import `data.csv` as a database. Link the imported database to this page. Native Notion import has not been tested.
2. Set the property types below. Exact IDs, evidence aliases and dates/timestamps remain text where required to preserve the original representation. Check import values against the CSV, then duplicate for the next cutoff or period.
3. Outcome and review notes are manual review annotations, not automated formulas. Re-evaluate outcomes from original evidence whenever any row changes. Keep an untouched previous version for comparison; do not overwrite disputed facts to make a record look complete.
4. Set suggested views. Optionally convert original `cover.svg` to PNG and upload it as the page cover.

| Property | Suggested type |
|---|---|
| Page ID | Title |
| Required version | Text |
| Observed version | Text |
| Unit | Text |
| Coordinate convention | Text |
| Required trim W | Number |
| Required trim H | Number |
| Tolerance | Number |
| Min L | Number |
| Min R | Number |
| Min B | Number |
| Min T | Number |
| Trim L | Number |
| Trim B | Number |
| Trim R | Number |
| Trim T | Number |
| Bleed L | Number |
| Bleed B | Number |
| Bleed R | Number |
| Bleed T | Number |
| Evidence ref | Text |
| Manual margin L | Number |
| Manual margin R | Number |
| Manual margin B | Number |
| Manual margin T | Number |
| Outcome | Select |
| Review note | Text |

## Review workflow

1. Validate exact page definition: unique page ID and required version, same declared length unit, provider-supplied positive trim width/height, nonnegative independent minimum bleed per side and nonnegative trim dimension tolerance (explicit zero default prohibited). Coordinate origin/page orientation explicit for both observed bounding boxes; v1 x increases right, y increases up, origin same signed coordinate space. No conversion or orientation inference.
2. Validate observed metadata: exact page/version and unique record/evidence, ordered signed coordinates [left,bottom,right,top] for trim and bleed with right>left, top>bottom. Bleed must contain trim independently (bleed.left≤trim.left, bleed.right≥trim.right, bleed.bottom≤trim.bottom, bleed.top≥trim.top). Reversed/missing/uncontained boxes, duplicates or conflicting versions hold, not silently clamp.
3. Compute trim width=right-left, height=top-bottom. Compare both absolute dimension deviations to explicit tolerance inclusive. Compute actual side margins left=trim.left−bleed.left, right=bleed.right−trim.right, bottom=trim.bottom−bleed.bottom, top=bleed.top−trim.top. Deficits each max(minimum−actual,0); never average four directions or infer universal bleed.
4. Report per-page actual trim size, signed dimension deltas, actual side margins and deficits; within_recorded_requirements iff valid dimensions within tolerance and every side meets supplied minimum, discrepancy_recorded otherwise. Hold all metrics if geometry not valid/version uncertain, review reason. No actual print readiness, file edits, font/color or compliance claim.

## Suggested views (manual)

- Group Page ID and version, count distinct pages after confirming separate provider requirement refs. Check signed coordinates/containment before manually computing margins.
- Discrepancy/hold view: list each independent side deficit and trim dimension deviation; no generic print-ready label.

## Synthetic example check

Five scoped pages: PG1 exact, PG2 assessed discrepancy (+1mm width >0.5 tolerance, left/right/bottom/top deficits 2/1/0/2mm), PG3/PG4/PG5 held. Combined CSV uses expected-only row when no observed metadata, manually verify required provider settings and preserve duplicate observations for hold. Signed x-right/y-up coordinate orientation explicitly fixed.

## Limits and privacy

- Use only fictional or authorized metadata aliases. No actual photographs, images, audio, video, subtitle text, copyrighted artwork, transcripts, identifying metadata, personal details or access links. No external retrieval or credentials.
- Read-only metadata review; never change files, resize/retime media, send, post, translate, or certify quality/compliance. Supplied references are unverified metadata facts, not proof physical files exist.

[Public comparator](https://helpx.adobe.com/indesign/desktop/print/page-set-up-and-printer-marks/print-bleed-and-slug-areas.html) is a market-reference link only. No artwork or commercial templates copied, no marketplace listing or sale implied. This is a portable Markdown/CSV kit, not a native Notion workspace or automated live integration.
