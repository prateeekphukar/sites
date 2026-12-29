# Recipe Yield Proportion Scale

Product ID: B12-N01

Manually calculate proportional ingredient quantities, preserving supplied units and exact portion basis.

**Workflow:** Match basis → Find factor → Scale units → Review holds

## Import and configure

1. Create a fresh Notion page and import this Markdown page; separately import `data.csv` as a database. Link the imported database to this page. Native Notion import has not been tested.
2. Set the property types below. Exact IDs, evidence aliases and dates/timestamps remain text where required to preserve the original representation. Check import values against the CSV, then duplicate for the next cutoff or period.
3. Outcome and review notes are manual review annotations, not automated formulas. Re-evaluate outcomes from original evidence whenever any row changes. Keep an untouched previous version for comparison; do not overwrite disputed facts to make a record look complete.
4. Set suggested views. Optionally convert original `cover.svg` to PNG and upload it as the page cover.

| Property | Suggested type |
|---|---|
| Row ref | Title |
| Recipe ID | Text |
| Revision | Text |
| Base yield | Number |
| Target yield | Number |
| Base unit | Text |
| Target unit | Text |
| Base portion basis | Text |
| Target portion basis | Text |
| Ingredient line ID | Text |
| Ingredient alias | Text |
| Original qty | Number |
| Ingredient unit | Text |
| Evidence alias | Text |
| Scaled qty manual | Number |
| Outcome | Select |
| Review note | Text |

## Review workflow

1. Validate recipe yield: Require unique fictional recipe ID and revision, explicit positive finite base and target yield in exact same unit and declared portion basis, matching reference evidence. Different unit or portion basis, absent or nonpositive yield, ambiguous revision or incomplete line inventory holds whole scale. No conversion between mass, volume, density, counts or portion definitions.
2. Validate ingredient records: For each distinct line ID require explicitly recorded quantity ≥0 finite, unit, exact recipe/revision and source ref. Quantity zero is explicit and legitimate; blank, negative, invalid unit, duplicate/conflicting IDs or unsupported facts hold affected line. If source completeness unknown, report review incomplete and do not infer missing ingredients.
3. Calculate only proportional figures: factor=target/base, scaled unrounded=source quantity × factor preserving original line unit. Apply only explicit rounding policy, here decimal half-up to two decimal places after multiplication; retain original and rounded result, avoid silently rounding intermediate factor. Do not combine different ingredient units or infer substitution, density, packing/taste, timings or temperatures.
4. Return row-level reviewed figures and exceptions; indicate arithmetic-only review status when all lines and yield valid. Count distinct line IDs, not duplicate records. Never guarantee cooking result, edible yield, nutrition or safety; no actual preparation or purchase.

## Suggested views (manual)

- Group recipe/revision and line ID. Verify base/target facts against a separate referenced source; hold inconsistent values rather than silently accepting repeated columns.
- Hold view: blank or duplicate quantity and unit/basis conflicts. No invented ingredients.

## Synthetic example check

Recipe REC-A V2 yield 8→12 portions on same SIZE-A basis, factor1.5. 5 distinct ingredient lines, 3 scaled and 2 held. Half-up two decimal places after multiplication (explicit policy). R5a/R5b count once. This Notion CSV is a combined manual record, not a formula calculator; update calculated quantities manually after source review.

## Limits and privacy

- Use fictional aliases or privately authorized records. No real customer, learner, identity, transcript, credentials, or body measurements. Input references are supplied facts, not independently verified evidence.
- Read-only calculation or record review, no actual external action. Do not reproduce protected recipe text, knitting patterns, illustrations, or transcripts. Do not claim performance, quality, safety, health or financial outcomes.
- No actual food formulation, substitutions, cooking times, temperature or methods, allergen, dietary, nutrition or food safety advice. Only proportional arithmetic on provided quantities.
- Report exact same input units and portion basis; no density conversion. Reject NaN, infinity and negative values, preserve explicit zero. Use explicit decimal half-up rounding policy; do not pretend rounded quantity is exact.

[Public comparator](https://www.etsy.com/listing/4581304289/recipe-yield-scaling-calculator-excel) is a market-reference link only. No artwork or commercial templates copied, no marketplace listing or sale implied. This is a portable Markdown/CSV kit, not a native Notion workspace or automated live integration.
