# Software Named Seat Entitlement Review

Product ID: B15-N04

Compare manually declared named-seat allowance with recorded assignment states and explicit unresolved records. No account operation.

**Workflow:** Set allowance → Match seat alias → Count confirmed → Review unknowns

## Import and configure

1. Create a fresh Notion page and import this Markdown page; separately import `data.csv` as a database. Link the imported database to this page. Native Notion import has not been tested.
2. Set the property types below. Exact IDs, evidence aliases and dates/timestamps remain text where required to preserve the original representation. Check import values against the CSV, then duplicate for the next cutoff or period.
3. Outcome and review notes are manual review annotations, not automated formulas. Re-evaluate outcomes from original evidence whenever any row changes. Keep an untouched previous version for comparison; do not overwrite disputed facts to make a record look complete.
4. Set suggested views. Optionally convert original `cover.svg` to PNG and upload it as the page cover.

| Property | Suggested type |
|---|---|
| Row ref | Title |
| Workspace | Text |
| Plan ID | Text |
| Version | Text |
| Approved allowance | Number |
| Plan approval ref | Text |
| Seat ID | Text |
| User alias | Text |
| Recorded state | Select |
| Recorded UTC | Text |
| Evidence ref | Text |
| Assignment review | Select |
| Plan review | Select |
| Review note | Text |

## Review workflow

1. Define fixed workspace/plan version and cutoff, unique declared plan ID and approved nonnegative integer allowance and named-seat-only policy. Do not infer vendor license rules or count across plans. Missing entitlement/admin ID or wrong policy holds plan. Zero allowance is valid if explicitly approved.
2. Validate seat assignment records: distinct seat admin alias, exact workspace/plan/version, assigned user alias, state active/inactive/pending, explicit status evidence and at/before cutoff. v1 verified active consumes; inactive only documented nonconsuming; pending held/unknown. Duplicate seat ID or duplicate active user in same plan conflicts; hold affected assignments, not double count. Missing admin seat ID on known user/plan logical row holds that plan context; truly empty row ignored, missing user/plan identity unresolved. Future excluded and noted.
3. Count valid active records per plan; approved allowance minus verified active subset gives signed margin; over=max(active−allowance,0), remaining=max(allowance−active,0) only if complete verified scope and zero held/future affecting cutoff. If unresolved report valid subset count and provisional margin (label), definitive remaining null. Explicit zero allowance and valid positive active = observed over-entitlement arithmetic only, no vendor compliance determination.
4. Report distinct plans and valid active/held/inactive counts, unknown/unmatched records separately. Do not pool seats, recommend purchases/removals, access real admin portal, change subscriptions or claim free seat definitive when unverified.

## Suggested views (manual)

- Group exact Plan ID/version, independently confirm unique approved plan allowance and complete assignment source. Count valid active and held rows; repeated allowance column not summed.
- Hold/over review: unresolved pending or duplicate/blank ID; no definitive remaining count while held.

## Synthetic example check

Cutoff 10 Aug 12:00Z, confirmed active named-only policy. PL1 active2/allowance3, one inactive and one held, margin1 provisional only, definitive remaining null. PL2 active1/allowance0, over1. PL3 active0 valid subset, three held incl blank admin seat, margin2 not definitive. This combined table requires separate approved plan registry; add a Plan-only row for explicit no assignments, not inferred zero.

## Limits and privacy

- Use fictional aliases or authorized private metadata only; no real guest, learner, student, employee or account identities, personal/health data, credentials or access links. Reference aliases supplied only, not independent verification.
- Read-only evidence review; do not assign seats/groups, contact, grade, make payments or orders, change licenses/accounts or claim certification, safety, legal or vendor compliance.
- Generic named-seat-only policy manually declared; no vendor-specific billing/compliance rules, actual removal, account access, employee identities or employment decisions.
- Separate counts by exact plan/version; valid active only, pending unknown. Missing admin ID on populated known plan+user row remains held; no false remaining seats.

[Public comparator](https://orafiles.com/products/software-license-tracker) is a market-reference link only. No artwork or commercial templates copied, no marketplace listing or sale implied. This is a portable Markdown/CSV kit, not a native Notion workspace or automated live integration.
