# Knitting Swatch Gauge Comparison

Product ID: B12-N04

Normalize directional stitch and row measurements to explicitly supplied target spans, preserving units and excluding fit advice.

**Workflow:** Set target spans → Match measured → Normalize axes → Review gaps

## Import and configure

1. Create a fresh Notion page and import this Markdown page; separately import `data.csv` as a database. Link the imported database to this page. Native Notion import has not been tested.
2. Set the property types below. Exact IDs, evidence aliases and dates/timestamps remain text where required to preserve the original representation. Check import values against the CSV, then duplicate for the next cutoff or period.
3. Outcome and review notes are manual review annotations, not automated formulas. Re-evaluate outcomes from original evidence whenever any row changes. Keep an untouched previous version for comparison; do not overwrite disputed facts to make a record look complete.
4. Set suggested views. Optionally convert original `cover.svg` to PNG and upload it as the page cover.

| Property | Suggested type |
|---|---|
| Swatch ID | Title |
| Project alias | Text |
| Target revision | Text |
| Measured revision | Text |
| Target stitches | Number |
| Target stitch span | Number |
| Target stitch unit | Text |
| Observed stitch count | Number |
| Measured stitch span | Number |
| Measured stitch unit | Text |
| Target rows | Number |
| Target row span | Number |
| Target row unit | Text |
| Observed row count | Number |
| Measured row span | Number |
| Measured row unit | Text |
| Stitch evidence | Text |
| Row evidence | Text |
| Normalized stitch manual | Number |
| Stitch deviation manual | Number |
| Normalized row manual | Number |
| Row deviation manual | Number |
| Outcome | Select |
| Review note | Text |

## Review workflow

1. Validate target record: require exact project alias and revision, explicitly supplied target stitch and row counts over positive target reference spans in declared units, with evidence ref. Directional targets separate; no swapping stitch/row measures or guessing reference dimensions. This kit does not reproduce patterns or garment measurements.
2. Validate swatch measurements: each unique swatch ID and measurement ID with same project/revision and matching unit for each directional target, positive finite measured span, explicit finite nonnegative integer counts and evidence reference. Require distinct directional measurements; hold duplicate/conflicting refs or missing/zero span. No body data. Record zero count if explicitly supplied, do not infer fit or practical usability.
3. Normalize directional counts: measured stitch count / measured stitch span × supplied target stitch reference span; independently row count / row span × supplied target row reference span. Use same declared unit for observed and target; no conversion. Compute deviation normalized−target separately signed, report exact computed numeric result (display precision explicit: three decimals for nonterminating, compare unrounded where possible). Hold ambiguous facts; no fit/needle/yarn recommendations.
4. Return each swatch with directional observed normalized counts/deviations and explicit comparison status, count assessed and held by distinct swatch ID. Both axes required for whole swatch assessed, separate unresolved axes do not fabricate results. No pattern instructions, timing estimates, actual project or outcome guarantee.

## Suggested views (manual)

- Group project and revision, sort outcome. Use separate directional manual normalized/deviation numbers, not a combined gauge.
- Hold view: invalid spans or unit/revision mismatch; resolve supplied evidence, do not suggest needles or fit.

## Synthetic example check

Six distinct swatches: S1 both exact, S2 assessed different (+1 stitches, -2 rows per10cm), S3–S6 held. S1 18/9×10=20 and 27/9×10=30. Compare against a separately supplied target reference (TR1), repeated target columns are a manual combined CSV; validate target consistency and preserve duplicate records for hold.

## Limits and privacy

- Use fictional aliases or privately authorized records. No real customer, learner, identity, transcript, credentials, or body measurements. Input references are supplied facts, not independently verified evidence.
- Read-only calculation or record review, no actual external action. Do not reproduce protected recipe text, knitting patterns, illustrations, or transcripts. Do not claim performance, quality, safety, health or financial outcomes.
- Do not provide copyrighted knitting pattern instructions, body/garment fit, needle/yarn suggestions, project advice or safety conclusion. Only arithmetic on supplied craft measurement aliases.
- Stitch vs row direction separate; same unit only, reference span positive; no imperial conversion or assumed measurements. Measurement uncertainty may affect results.

[Public comparator](https://www.knitpicks.com/learning-center/gauge-guide) is a market-reference link only. No artwork or commercial templates copied, no marketplace listing or sale implied. This is a portable Markdown/CSV kit, not a native Notion workspace or automated live integration.
