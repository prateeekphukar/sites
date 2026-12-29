# Flour Class Including Starter Residual Evidence Review

Product ID: B35-N03

Compute fictional total flour class split and residual fresh amounts after supplied starter components; no recipe or ingredient advice.

**Workflow:** Declare total basis → Split class targets → Subtract starter → Compare residuals

## Import and configure
1. Import Markdown and data.csv separately into a fresh Notion page/database and link. Native import unverified.
2. Row Title, exact IDs/version/unit Text. Numeric mass/bp/ratio columns may be Number only after checking explicit zero and blank preserved. Outcome manual Select, no recipes or automatic process.
3. Combined fictional CSV illustrative. Keep authoritative expected keys and independently recorded masses/claims separate; re-review changes and unclassified diagnostics. No inferred missing values.
4. Optionally convert original cover.svg to PNG/upload cover.

| Property | Suggested type |
|---|---|
| Row | Title |
| Group | Text |
| Version | Text |
| Unit | Text |
| Total flour | Text |
| Class A bp | Text |
| Starter A | Text |
| Starter B | Text |
| Claim fresh A | Text |
| Claim fresh B | Text |
| Claim total fresh | Text |
| Record ID | Text |
| Evidence | Text |
| Outcome | Select |

## Procedure
1. Declare synthetic total flour T nonnegative whole grams, explicit total class A share bp integer0..10000 (B complement), starter A/B whole nonnegative grams and independently recorded fresh A/B and total fresh masses, exact version/unit. No actual flour class recommendation.
2. Validate one complete independent record per key with unique admin/evidence, exact version/unit, whole nonnegative values. Missing/duplicate/unknown/invalid held. Require target A=T×A_bps/10000 exact integer grams; B=T−A. No rounding.
3. Compute target classes from total including starter (not fresh-only). Fresh A=targetA−starterA, fresh B analog; negative residuals held and retained as signed diagnostic, no clamping; total fresh null on negative. Otherwise fresh total sum, compare all three independent claims (fresh A, fresh B, total fresh) and total conservation. No actual ingredient advice or recipe.

## Suggested manual views
- Group by exact fictional key/version/unit, original independent claims and expected scope retained separately.
- Held/mismatch, fractional/undefined/negative diagnostic and unclassified separate.

## Independent example proof
500×0.3=150 A, B350; fresh50 and300, total350. G2 claims105+245 total350 wrong classes. G3 signed A−10 negative, total withheld. G4 fresh A/B correct, independently claimed total349 differs from350; held.

- Fictional supplied mass and ratio metadata only. No actual recipe, preparation, ingredient choice, feeding/fermentation schedule, food safety, health, purchasing or external actions.
- Read-only arithmetic under user-supplied fictional assumptions. Exact version/unit (whole grams and integer basis points or explicit ratio parts), reject nonfinite/bool/fraction where whole inputs required. No inferred ingredient component or rounding where exact closure required. Explicit zero distinct from blank.
- True empty object excluded; populated unknown/unlinked separately unclassified held, known required key linked invalid/missing admin remains held. Duplicate/conflict/unknown/invalid evidence held, not dropped. Compare all independently claimed components, not total alone. Null unknown; no actual recipe, food suitability or verification claims.

Portable original Markdown/CSV kit only, no native integration or food process advice.
