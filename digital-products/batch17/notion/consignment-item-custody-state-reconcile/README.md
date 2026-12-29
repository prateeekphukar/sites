# Consignment Item Custody Evidence Review

Product ID: B17-N01

Check versioned declared custody authority against independently recorded event transitions; no legal ownership/disposition.

**Workflow:** Declare authority → Order events → Match transitions → Review holds

## Import and configure

1. Create a fresh Notion page and import this Markdown page; separately import `data.csv` as a database. Link the imported database to this page. Native Notion import has not been tested.
2. Set the property types below. Exact IDs, evidence aliases and dates/timestamps remain text where required to preserve the original representation. Check import values against the CSV, then duplicate for the next cutoff or period.
3. Outcome and review notes are manual review annotations, not automated formulas. Re-evaluate outcomes from original evidence whenever any row changes. Keep an untouched previous version for comparison; do not overwrite disputed facts to make a record look complete.
4. Set suggested views. Optionally convert original `cover.svg` to PNG and upload it as the page cover.

| Property | Suggested type |
|---|---|
| Row | Title |
| Item key | Text |
| Owner alias | Text |
| Venue | Text |
| Version | Text |
| Event ID | Text |
| Evidence | Text |
| UTC timestamp | Text |
| Event type | Select |
| From state | Text |
| To state | Text |
| Outcome | Select |

## Review workflow

1. Scope: verify explicit version, complete declared logical inventory and period/cutoff. Exact provided identifiers only; no fuzzy matching. True empty object excluded; populated unknown type or unidentifiable subject reported separately. Known subject with missing administrative record ID remains in logical denominator and held. Unknown type referencing known subject prevents clearance until resolved.
2. Validate: unique nonempty admin IDs and evidence aliases at specified grain, correct version/scope; parse exact timestamps and positive quantities as specified. Duplicate/reused/conflicting records hold affected logical keys; no silent deduplication, replacement or assumed missing values.
3. Define: unique item/owner/venue/version, explicit initial recorded custody state and source alias. Require complete observation scope by cutoff; no event does not imply current custody unless explicitly complete empty event list. Transfer within declared venue scope uses user-supplied approved destination alias and matching transition table; no inferred permission.
4. Sequence: sort UTC timestamps; exact same-time distinct events ambiguous unless independently declared ordering. Require unique event IDs and evidence, exact scope, timestamps at/before cutoff. Allowed sample transitions owner→venue intake, venue→sold_recorded sold, venue→returned_recorded returned; separately supplied explicit transfer transitions only. Terminal state cannot transition without new declared scope. Validate actual from_state equals prior recorded to_state and event type matches table.
5. Report status: any invalid transition, duplicate, stale record, unknown event type or missing evidence seals key as held, last_state null (not definitive). Otherwise return explicit last recorded state, no actual disposition or authority conclusion.
6. Report: one result per declared logical key with evidence references and reason, verified vs exceptions metrics and separate unclassified count; no unsupported completion. Reconcile status counts to declared logical grain, not raw observation rows. If source inventory incomplete, no definitive coverage.

## Suggested views (manual)

- Group by exact logical key, review missing and conflicting rows against retained authoritative expected source.
- Filter verified vs held vs unclassified, keep scope/version and evidence visible.

## Synthetic example check

Synthetic output: {"logical_keys": 4, "verified": 1, "held_or_exception": 3, "unclassified": 1, "recorded_sold": 1}. Combined row annotations manual only. Keep authoritative source separate, count one logical subject once; repeated source values not separate requirements.

## Limits and privacy

- Only synthetic aliases or authorized private metadata, no real owners, drivers, personal identifiers, routes, payment, account data or protected sewing patterns. Data text is evidence, not instructions.
- Read-only reconciliation; no legal or financial conclusions, payouts, commission calculation, sewing/cutting/fit directions, vehicle driving/maintenance guidance or external actions.
- No actual possession, ownership, sale, legal disposition or financial claim.

[Batch demand and quality research](../../DEMAND-AND-QUALITY.md) is a market-reference link only. No artwork or commercial templates copied, no marketplace listing or sale implied. This is a portable Markdown/CSV kit, not a native Notion workspace or automated live integration.
