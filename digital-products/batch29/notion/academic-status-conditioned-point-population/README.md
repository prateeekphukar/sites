# Status Conditioned Point Population Evidence Review

Product ID: B29-N03

Reconcile explicitly supplied practice status and point denominator participation, no actual grading.

**Workflow:** Declare items → Classify statuses → Build denominator → Review range

## Import and configure
1. Import this Markdown and data.csv separately to new Notion page/database, link database. Native import unverified.
2. Row as Title; exact aliases/revision Text. Numeric points/basis-point counts may be Number only after checking blank and explicit zero preserved. Outcome manual Select, no auto grading or formulas.
3. Combined fictional CSV repeats expected fields per observed record. Keep authoritative required inventory and independent evidence separate; never sum repeated expected values, recheck arithmetic and hold after changes. Unclassified records distinct.
4. Optionally convert original cover.svg to PNG/upload as page cover.

| Property | Suggested type |
|---|---|
| Row | Title |
| Group | Text |
| Revision | Text |
| Assessment | Text |
| Max | Text |
| Record ID | Text |
| Evidence | Text |
| Recorded status | Text |
| Earned | Text |
| Outcome | Select |

## Procedure
1. Declare complete synthetic assessment inventory/group/revision, distinct IDs and positive integer max ≤100000. No real people or grade decisions.
2. Validate exactly one independent status record per item, unique admin/evidence ID, exact group/revision/item/max. GRADED integer earned 0..max (explicit zero valid), MISSING_ZERO explicit earned0, EXCUSED null earned, NOT_GRADED null earned. Unknown/missing cannot infer any status; duplicate/stale/extra/malformed hold group. Known required key retained, count valid statuses separately.
3. Compute complete inventory only: current earned=sum graded+missing zero earned, current possible=sum their max; excused excludes both; pending max=sum NOT_GRADED max. Current fraction if denominator>0, else undefined; final possible=current possible+pending, hypothetical final min=current earned, max=current earned+pending; fraction only positive denominator. No prediction, actual grading or policy advice. If invalid record, full totals null, valid status counts remain diagnostic.

## Suggested views
- Group by exact synthetic key/fictional rule, retain expected and observed records separately.
- Mismatch/held, missing IDs and unclassified diagnostics, not actual student evaluation.

## Independent example proof
G1 current8/20, pending10, final8..18/30. G2 current8/10, pending10, final8..18/20. G3 missing admin gives null population totals, one valid graded status.

- Fictional practice metadata only; no real people, student grades/coursework, school records, actual grade decisions, prediction, rankings, institutional policies, advice, enrollment, contact or external actions.
- Use only explicitly supplied fictional rules, bounds and evidence. Whole integer input where declared (reject booleans, fractions, nonfinite). Exact fraction cross-products and integer basis points; no rounding before selection. No inferred rule or actual policy.
- True blank object ignored; populated unknown/unlinked record separately unclassified and held, unknown linked known required key prevents clearance. Known required key missing admin remains held, explicit zero valid only as declared, null means unknown or undefined. Duplicates/stale/wrong scope/partial/invalid evidence held. Never claim actual grade or evaluation.

[Batch demand references](../../DEMAND-AND-QUALITY.md). Portable Markdown/CSV source only, no native integration or grading operation.
