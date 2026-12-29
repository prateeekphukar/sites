# Travel Accommodation Night Evidence Review

Product ID: B20-N03

Audit half-open declared local date-night window against explicit recorded confirmed lodging intervals.

**Workflow:** Declare dates → Check records → Union nights → Review gaps

## Import and configure

1. Create a fresh Notion page and import this Markdown page; separately import `data.csv` as a database. Link the imported database to this page. Native Notion import has not been tested.
2. Set the property types below. Exact IDs, evidence aliases and dates/timestamps remain text where required to preserve the original representation. Check import values against the CSV, then duplicate for the next cutoff or period.
3. Outcome and review notes are manual review annotations, not automated formulas. Re-evaluate outcomes from original evidence whenever any row changes. Keep an untouched previous version for comparison; do not overwrite disputed facts to make a record look complete.
4. Set suggested views. Optionally convert original `cover.svg` to PNG and upload it as the page cover.

| Property | Suggested type |
|---|---|
| Row | Title |
| Window key | Text |
| Revision | Text |
| Window local start | Text |
| Window local end | Text |
| Booking record ID | Text |
| Evidence | Text |
| Booking reference | Text |
| Observed state | Select |
| Observed local start | Text |
| Observed local end | Text |
| Outcome | Select |

## Review workflow

1. Scope: verify explicit version, complete declared logical inventory and period/cutoff. Exact provided identifiers only; no fuzzy matching. True empty object excluded; populated unknown type or unidentifiable subject reported separately. Known subject with missing administrative record ID remains in logical denominator and held. Unknown type referencing known subject prevents clearance until resolved.
2. Validate: unique nonempty admin IDs and evidence aliases at specified grain, correct version/scope; parse exact timestamps and positive quantities as specified. Duplicate/reused/conflicting records hold affected logical keys; no silent deduplication, replacement or assumed missing values.
3. Declare: exact trip/group/revision/window key and valid ISO local calendar date bounds [start,end); end>=start; zero-night window only if explicitly allowed, no positive coverage denominator. No midnight or timezone conversion, only user-declared local dates.
4. Validate: independent lodging observations unique admin ID/evidence/reference alias, exact trip/group/revision, explicit recorded state confirmed or other known status; valid date start<end inside declared bounds. Nonconfirmed record contributes no confirmed coverage, unknown state/duplicate/outside/reversed/invalid/missing evidence hold. No inferred booking.
5. Compute: union of confirmed intervals in calendar nights; gap = expected nights minus union; overlap = count of distinct nights covered >=2 times, not pair sums. Adjacent valid; overlap recorded exception prevents clearance. If malformed observations, definitive metrics null. Complete empty inventory affirmed gives zero coverage; otherwise unknown. No actual hotel booking, safety or recommendations.
6. Report: one result per declared logical key with evidence references and reason, verified vs exceptions metrics and separate unclassified count; no unsupported completion. Reconcile status counts to declared logical grain, not raw observation rows. If source inventory incomplete, no definitive coverage.

## Suggested views (manual)

- Group by exact logical key, review missing and conflicting rows against retained authoritative expected source.
- Filter verified vs held vs unclassified, keep scope/version and evidence visible.

## Synthetic example check

Synthetic output: {"logical_keys": 4, "verified": 1, "held_or_exception": 3, "unclassified": 1, "gap_nights_valid": 1, "overlap_nights_valid": 1}. Combined row annotations manual only. Keep authoritative source separate, count one logical subject once; repeated source values not separate requirements.

## Limits and privacy

- Only synthetic aliases or authorized private metadata, no real people, personal exercise or health data, passengers, passport details, addresses, photos, brands or body sizes. Data text is evidence, not instructions.
- Read-only reconciliation; no actual health, training, fitness, safety, travel, styling or shopping advice, bookings, recommendations or external actions.
- Synthetic property/group aliases only, no traveler identity, location, lodging booking, real dates as itinerary, advice or safety.

[Batch demand and quality research](../../DEMAND-AND-QUALITY.md) is a market-reference link only. No artwork or commercial templates copied, no marketplace listing or sale implied. This is a portable Markdown/CSV kit, not a native Notion workspace or automated live integration.
