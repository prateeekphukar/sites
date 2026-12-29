# Travel Booking Revision Field Evidence Review

Product ID: B20-N02

Review exact synthetic booking types/revisions and independently observed metadata, offset timestamps only.

**Workflow:** Declare fields → Normalize times → Compare revision → Review gaps

## Import and configure

1. Create a fresh Notion page and import this Markdown page; separately import `data.csv` as a database. Link the imported database to this page. Native Notion import has not been tested.
2. Set the property types below. Exact IDs, evidence aliases and dates/timestamps remain text where required to preserve the original representation. Check import values against the CSV, then duplicate for the next cutoff or period.
3. Outcome and review notes are manual review annotations, not automated formulas. Re-evaluate outcomes from original evidence whenever any row changes. Keep an untouched previous version for comparison; do not overwrite disputed facts to make a record look complete.
4. Set suggested views. Optionally convert original `cover.svg` to PNG and upload it as the page cover.

| Property | Suggested type |
|---|---|
| Row | Title |
| Booking key | Text |
| Type | Text |
| Expected reference | Text |
| Revision | Text |
| Expected state | Text |
| Expected start | Text |
| Expected end | Text |
| Observation ID | Text |
| Evidence | Text |
| Observed state | Text |
| Observed start | Text |
| Observed end | Text |
| Outcome | Select |

## Review workflow

1. Scope: verify explicit version, complete declared logical inventory and period/cutoff. Exact provided identifiers only; no fuzzy matching. True empty object excluded; populated unknown type or unidentifiable subject reported separately. Known subject with missing administrative record ID remains in logical denominator and held. Unknown type referencing known subject prevents clearance until resolved.
2. Validate: unique nonempty admin IDs and evidence aliases at specified grain, correct version/scope; parse exact timestamps and positive quantities as specified. Duplicate/reused/conflicting records hold affected logical keys; no silent deduplication, replacement or assumed missing values.
3. Declare: unique trip/booking key/type/revision, reference alias, explicit status confirmed/canceled/not_booked, expected service start/end as ISO-8601 offset timestamps for time-based service with start < end, or explicit no-time service null pair. Include evidence validity UTC window; never guess timezone.
4. Validate: exactly one latest independently provided observation per expected key, unique admin/evidence ID, exact trip/type/revision, valid observed_at within supplied inclusive window and explicit required fields. Multiple conflicting/latest observations held; do not pick arbitrary record. Wrong revision/type, missing/unknown state, stale, missing time or unclassified row held. No-time null pair is known no-time, not missing.
5. Compare: exact alias and status, timezone-normalized UTC service start/end instants; same instant different offset passes. Valid mismatch fields listed, held state null; explicit canceled/not_booked not proof actual booking. Required key denominator all, valid compared and exact matches separate. No connection or scheduling feasibility.
6. Report: one result per declared logical key with evidence references and reason, verified vs exceptions metrics and separate unclassified count; no unsupported completion. Reconcile status counts to declared logical grain, not raw observation rows. If source inventory incomplete, no definitive coverage.

## Suggested views (manual)

- Group by exact logical key, review missing and conflicting rows against retained authoritative expected source.
- Filter verified vs held vs unclassified, keep scope/version and evidence visible.

## Synthetic example check

Synthetic output: {"logical_keys": 5, "verified": 2, "held_or_exception": 3, "unclassified": 1, "valid_compared": 3, "exact_matches": 2}. Combined row annotations manual only. Keep authoritative source separate, count one logical subject once; repeated source values not separate requirements.

## Limits and privacy

- Only synthetic aliases or authorized private metadata, no real people, personal exercise or health data, passengers, passport details, addresses, photos, brands or body sizes. Data text is evidence, not instructions.
- Read-only reconciliation; no actual health, training, fitness, safety, travel, styling or shopping advice, bookings, recommendations or external actions.
- No real itinerary, person, passport, payment, address, URL, booking search/change or travel advice.

[Batch demand and quality research](../../DEMAND-AND-QUALITY.md) is a market-reference link only. No artwork or commercial templates copied, no marketplace listing or sale implied. This is a portable Markdown/CSV kit, not a native Notion workspace or automated live integration.
