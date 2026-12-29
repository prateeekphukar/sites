# Kitchen Batch Observed Yield Variance

Product ID: B12-N02

Review planned vs observed batch output by exact revision/unit and cutoff. No cooking or quality conclusions.

**Workflow:** Set planned → Match observed → Compare yield → Review gaps

## Import and configure

1. Create a fresh Notion page and import this Markdown page; separately import `data.csv` as a database. Link the imported database to this page. Native Notion import has not been tested.
2. Set the property types below. Exact IDs, evidence aliases and dates/timestamps remain text where required to preserve the original representation. Check import values against the CSV, then duplicate for the next cutoff or period.
3. Outcome and review notes are manual review annotations, not automated formulas. Re-evaluate outcomes from original evidence whenever any row changes. Keep an untouched previous version for comparison; do not overwrite disputed facts to make a record look complete.
4. Set suggested views. Optionally convert original `cover.svg` to PNG and upload it as the page cover.

| Property | Suggested type |
|---|---|
| Batch ID | Title |
| Recipe ID | Text |
| Planned revision | Text |
| Planned yield | Number |
| Planned unit | Text |
| Plan ref | Text |
| Observed revision | Text |
| Observed quantity | Number |
| Observed unit | Text |
| Observation UTC | Text |
| Observation ref | Text |
| Variance manual | Number |
| Ratio manual | Number |
| Outcome | Select |
| Review note | Text |

## Review workflow

1. Validate batch plan: unique batch ID and exact fictional recipe revision, explicit positive finite planned yield and unit, evidence and cutoff with timezone. Invalid/zero planned denominator holds. No assumed planned yield.
2. Match observations: exact batch ID/revision/unit and unique observation evidence timestamp at/before cutoff. One measured final actual-output observation in supplied scope, not accumulated intermediate snapshots. Explicit nonnegative measured count including zero; missing, wrong unit/version, duplicate/conflicting or undocumented actual holds. Future observations recorded separately. Do not infer edible output or quality.
3. Calculate observed variance: actual − planned signed in same unit; ratio actual/planned only if assessable and positive planned. For explicit actual zero, valid variance −planned and ratio 0. Unknown actual remains null, not zero. Define threshold only when supplied; this review reports exact lower/equal/higher without tolerance, no quality inference.
4. Report distinct known batches and observed classifications and count held. Per-unit totals optional only if within one same unit and comparable scope; never sum different yield units, infer reasons, or claim food safety/efficiency.

## Suggested views (manual)

- Group Outcome, compare exact version and unit. Distinct batch count rather than raw record count.
- Hold view: reconcile missing or future measurements and revision/unit mismatches. Use manually computed signed variance and ratio, never sum across units.

## Synthetic example check

At 5 Jun 12:00Z, six distinct batches: B1 lower (-1, .9), B2 lower (-8, 0 true observation), B5 higher (+1, 1.2), B3/B4/B6 held. Single combined record per batch; preserve additional conflicting observation rows separately and hold duplicate IDs. Manual review only.

## Limits and privacy

- Use fictional aliases or privately authorized records. No real customer, learner, identity, transcript, credentials, or body measurements. Input references are supplied facts, not independently verified evidence.
- Read-only calculation or record review, no actual external action. Do not reproduce protected recipe text, knitting patterns, illustrations, or transcripts. Do not claim performance, quality, safety, health or financial outcomes.
- No actual food formulation, substitutions, cooking times, temperature or methods, allergen, dietary, nutrition or food safety advice. Only proportional arithmetic on provided quantities.
- Report exact same input units and portion basis; no density conversion. Reject NaN, infinity and negative values, preserve explicit zero. Use explicit decimal half-up rounding policy; do not pretend rounded quantity is exact.

[Public comparator](https://www.etsy.com/ca/listing/1863092738/recipe-cost-calculator-google-sheets) is a market-reference link only. No artwork or commercial templates copied, no marketplace listing or sale implied. This is a portable Markdown/CSV kit, not a native Notion workspace or automated live integration.
