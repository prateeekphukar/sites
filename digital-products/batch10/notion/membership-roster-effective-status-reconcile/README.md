# Membership Effective Roster Review

Product ID: B10-N04

Trace explicit dated membership events and compare a roster snapshot at the same cutoff. Keep future and ambiguous records visible without enforcing membership access.

**Workflow:** Set cutoff → Trace events → Match roster → Review gaps

## Import and configure

1. Create a fresh Notion page and import this Markdown page; separately import `data.csv` as a database. Link the imported database to this page. Native Notion import has not been tested.
2. Set the property types below. Exact IDs, evidence aliases and dates/timestamps remain text where required to preserve the original representation. Check import values against the CSV, then duplicate for the next cutoff or period.
3. Outcome and review notes are manual review annotations, not automated formulas. Re-evaluate outcomes from original evidence whenever any row changes. Keep an untouched previous version for comparison; do not overwrite disputed facts to make a record look complete.
4. Set suggested views. Optionally convert original `cover.svg` to PNG and upload it as the page cover.

| Property | Suggested type |
|---|---|
| Row ref | Title |
| Membership alias | Text |
| Record type | Select |
| Event type | Select |
| Effective UTC | Text |
| Evidence ref | Text |
| Roster snapshot UTC | Text |
| Roster status | Select |
| Review outcome | Select |
| Review note | Text |

## Review workflow

1. Validate member inventory and review cutoff: explicit as-of timestamp with timezone, unique member aliases, initial state not_joined and complete status chronology, unique roster entries. Unknown history cannot support a current status result.
2. Build status ledger: Sort explicit event timestamps ≤ cutoff after UTC normalization. Unique IDs and evidence; no multiple events at same exact instant without authoritative sequence. Transitions allowed: not_joined→joined(active), active→paused, paused→resumed(active), active/paused→left; left terminal for this scoped membership, reopening requires a new explicit membership identity and is held. Future events separately listed, never counted in current state.
3. Compare roster snapshot with derived state at same cutoff; exact recognized roster status matches; differing state mismatch; missing roster in complete snapshot missing; conflicting IDs, invalid transitions, uncertain dates/history or incomplete roster hold. Do not infer state from attendance, dues or receipt.
4. Return distinct member alias results with evidence refs, derived and recorded state, counts. Match fraction denominator = complete intended inventory (including holds); if zero/unknown null. No account activation, access control, communication or conclusions about membership eligibility.

## Suggested views (manual)

- Group by Membership alias and sort Effective UTC; compare one roster row per alias; count distinct alias not raw event rows.
- Exceptions: mismatch, missing and hold. Inspect timeline chronology and retain contradictory facts.

## Synthetic example check

At 2027-02-01T00:00Z, 5 intended aliases and complete histories: M1/M4 match; M2 mismatch; M3 hold; M5 missing roster, derived Left. 2/5 match. E5 occurs after cutoff and does not activate M4. This Notion combined registry uses Event and Roster rows, plus add explicit Inventory row for members with no events or roster.

## Limits and privacy

- Use fictional aliases or private authorized data only; never place real names, addresses, payment identifiers, credentials or sensitive evidence links in a shared template.
- A supplied record is not external verification. Do not claim real-world truth, compliance, account changes, messaging or completed transactions.
- No actual members, minor details, email, payment state or access change. Status evidence is not membership eligibility judgment.

[Public comparator](https://www.etsy.com/listing/4531696138/membership-tracker-google-sheets) is a market-reference link only. No artwork or commercial templates copied, no marketplace listing or sale implied. This is a portable Markdown/CSV kit, not a native Notion workspace or automated live integration.
