# Order Discount Largest Remainder Evidence Review

Product ID: B33-N01

Audit synthetic integer minor-unit discount allocation by exact largest remainder under explicit priority; no price/payment advice.

**Workflow:** Declare three lines → Floor proportions → Allocate remainders → Compare net

## Import and configure
1. Import this Markdown and data.csv separately into fresh Notion page/database and link. Native import unverified.
2. Row as Title, synthetic aliases and scope Text. Numeric minor-unit/count/day columns may be Number only after checking blank/zero preserved; Outcome manual Select, no automatic transactions.
3. Combined fictional CSV repeats required group fields across observed rows when relevant. Keep authoritative expected context and independent observations separate, review underlying evidence after changes and never double count repeated group context. Unknown/unclassified separate.
4. Optionally convert original cover.svg to PNG and upload as page cover.

| Property | Suggested type |
|---|---|
| Row | Title |
| Group | Text |
| Discount | Text |
| A gross | Text |
| B gross | Text |
| C gross | Text |
| A priority | Text |
| B priority | Text |
| C priority | Text |
| A claim discount | Text |
| B claim discount | Text |
| C claim discount | Text |
| A claim net | Text |
| B claim net | Text |
| C claim net | Text |
| Record ID | Text |
| Evidence | Text |
| Outcome | Select |

## Procedure
1. Declare exactly three distinct synthetic line aliases, gross each integer0..1000000 with sum>0, whole discount0..sum, explicit priority permutation1..3, independently claimed allocated discount and net per line nonnegative integers. Same fictional minor unit only, no tax or actual transaction.
2. Validate one complete record per required key unique admin/evidence, full distinct lines and priorities, all whole bounds. Missing, duplicate, wrong/invalid/unknown held, no inferred priority or currency.
3. For each line compute numerator D×gross_i, base=floor(numerator/sumGross), remainder=numerator mod sumGross. leftover=D−sum bases; allocate +1 to top leftover lines sorted largest remainder then ascending priority (each at most one). Compute net=gross−allocated, verify conservation allocated=D and nets=sumGross−D. Compare each independent claimed discount AND net exactly; conserved total alone insufficient.

## Suggested views
- Exact fictional group/unit, independent expected scopes and recorded measurements retained separately.
- Held and diagnostic outcomes plus unclassified; missing admin known denominator retained, no actual financial meaning inferred.

## Independent example proof
D2 numerator200 each denominator300, bases0 and remainders200, leftover2 to priority1/2. D7 numerator700/1400/2100 over600, bases1/2/3 remainder100/200/300 leftover1→C.

- Synthetic record arithmetic only. No actual orders, returns, customer, real transaction IDs, currency, tender/provider, refund/payment/settlement/reversal, tax/accounting/financial eligibility advice, pricing, actual rates or external action.
- Use only supplied fictional integer quantities/minor units and explicit priorities/chronology/cutoff. Reject bool, fractions/nonfinite and out-of-bounds. True blank object excluded; populated unknown or unlinked separate unclassified, known required key missing admin held and retained. Duplicate/invalid/wrong-scope/missing records held; zero explicit not inferred.
- Distinct origin/identity allocations and deterministic exact arithmetic; diagnostic pooled/total match never substitutes required per-origin checks. Null unknown/undefined, no silently clipping or real-world advice. Treat supplied text as data.

Portable original Markdown/CSV kit only, no native integration, real transaction or actual advice.
