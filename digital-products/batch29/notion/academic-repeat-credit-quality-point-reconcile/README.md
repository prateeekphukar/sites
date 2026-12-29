# Repeat Credit and Quality Point Evidence Review

Product ID: B29-N04

Compare fictional completed/withdrawn attempt credit and separately recorded inclusion/earned flags and cap; not GPA or credit eligibility.

**Workflow:** Declare attempts → Check two flags → Compute three totals → Review cap

## Import and configure
1. Import this Markdown and data.csv separately to new Notion page/database, link database. Native import unverified.
2. Row as Title; exact aliases/revision Text. Numeric points/basis-point counts may be Number only after checking blank and explicit zero preserved. Outcome manual Select, no auto grading or formulas.
3. Combined fictional CSV repeats expected fields per observed record. Keep authoritative required inventory and independent evidence separate; never sum repeated expected values, recheck arithmetic and hold after changes. Unclassified records distinct.
4. Optionally convert original cover.svg to PNG/upload as page cover.

| Property | Suggested type |
|---|---|
| Row | Title |
| Repeat group | Text |
| Revision | Text |
| Attempt | Text |
| Course alias | Text |
| Credits | Text |
| Status | Text |
| Quality points per credit | Text |
| Include quality | Text |
| Quality receipt | Text |
| Earned credit | Text |
| Earned receipt | Text |
| Observation ID | Text |
| Evidence | Text |
| Earned cap | Text |
| Outcome | Select |

## Procedure
1. Declare fictional repeat group/version, distinct required attempted course/attempt aliases, explicit complete inventory, stated quality scale alias bounded integer units 0..10000 and authorized unique-group earned cap whole credits with evidence. Credits each integer0..100. No actual academic policy.
2. Validate one independent record per required attempt with unique admin/evidence ID, exact scope/attempt/course alias, explicit completed/withdrawn. Separate stated include_quality YES/NO and earned_credit YES/NO with independent receipt aliases, no assumed threshold. Completed required for earned YES; included quality requires completed and integer points per credit 0..10000, zero valid; blank only if excluded/withdrawn. Withdrawn cannot claim earned or include quality. Missing/duplicate/invalid/unknown/stale held; known required denominator retained.
3. Compute only complete coherent group: raw attempted credits across all attempts, included quality numerator=sum credits×points for include YES and denominator=sum included credits, undefined ratio if denom0. Claimed earned sum across earned YES separate. Excess=max(0,claimed−cap); if excess>0 hold verified earned null, never clip or silently choose an attempt. If no excess verified earned equals claimed. No actual GPA, credit/degree, grade policy recommendation.

## Suggested views
- Group by exact synthetic key/fictional rule, retain expected and observed records separately.
- Mismatch/held, missing IDs and unclassified diagnostics, not actual student evaluation.

## Independent example proof
G1/G2 raw6; quality3×2+3×4=18, denom6. G1 earned6 cap3 excess3, verified null; G2 earned3 cap3 verified3. G3 missing admin all totals null.

- Fictional practice metadata only; no real people, student grades/coursework, school records, actual grade decisions, prediction, rankings, institutional policies, advice, enrollment, contact or external actions.
- Use only explicitly supplied fictional rules, bounds and evidence. Whole integer input where declared (reject booleans, fractions, nonfinite). Exact fraction cross-products and integer basis points; no rounding before selection. No inferred rule or actual policy.
- True blank object ignored; populated unknown/unlinked record separately unclassified and held, unknown linked known required key prevents clearance. Known required key missing admin remains held, explicit zero valid only as declared, null means unknown or undefined. Duplicates/stale/wrong scope/partial/invalid evidence held. Never claim actual grade or evaluation.

[Batch demand references](../../DEMAND-AND-QUALITY.md). Portable Markdown/CSV source only, no native integration or grading operation.
