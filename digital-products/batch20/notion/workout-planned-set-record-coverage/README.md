# Workout Planned Set Record Coverage Review

Product ID: B20-N01

Compare explicitly declared synthetic set keys to distinct recorded set state and reps; not a workout routine or fitness assessment.

**Workflow:** Declare sets → Check records → Count states → Review holds

## Import and configure

1. Create a fresh Notion page and import this Markdown page; separately import `data.csv` as a database. Link the imported database to this page. Native Notion import has not been tested.
2. Set the property types below. Exact IDs, evidence aliases and dates/timestamps remain text where required to preserve the original representation. Check import values against the CSV, then duplicate for the next cutoff or period.
3. Outcome and review notes are manual review annotations, not automated formulas. Re-evaluate outcomes from original evidence whenever any row changes. Keep an untouched previous version for comparison; do not overwrite disputed facts to make a record look complete.
4. Set suggested views. Optionally convert original `cover.svg` to PNG and upload it as the page cover.

| Property | Suggested type |
|---|---|
| Row | Title |
| Set key | Text |
| Session | Text |
| Revision | Text |
| Exercise alias | Text |
| Requirement | Select |
| Observation ID | Text |
| Evidence | Text |
| State | Select |
| Recorded reps | Number |
| Outcome | Select |

## Review workflow

1. Scope: verify explicit version, complete declared logical inventory and period/cutoff. Exact provided identifiers only; no fuzzy matching. True empty object excluded; populated unknown type or unidentifiable subject reported separately. Known subject with missing administrative record ID remains in logical denominator and held. Unknown type referencing known subject prevents clearance until resolved.
2. Validate: unique nonempty admin IDs and evidence aliases at specified grain, correct version/scope; parse exact timestamps and positive quantities as specified. Duplicate/reused/conflicting records hold affected logical keys; no silent deduplication, replacement or assumed missing values.
3. Declare: complete unique session/routine revision/exercise/set key inventory, explicit required or optional state. Optional rows separately reviewed and excluded from required denominator; no inferred exercise prescriptions.
4. Validate: exactly one observation per key, unique admin ID/evidence, exact session/exercise/revision/set, explicit state performed or skipped and integer reps >=0. Explicit zero distinct from unknown; skipped with nonzero reps conflicts. Missing admin, repeated, wrong revision, unknown state or extra unlinked row held/unclassified; no invented completion.
5. Report: valid recorded evidence includes both performed and skipped, distinct state counts, known required keys stay denominator; missing held. Count optional evidence separately and report reviewed/excluded, not as required. Do not present coverage as performed completion or fitness score.
6. Report: one result per declared logical key with evidence references and reason, verified vs exceptions metrics and separate unclassified count; no unsupported completion. Reconcile status counts to declared logical grain, not raw observation rows. If source inventory incomplete, no definitive coverage.

## Suggested views (manual)

- Group by exact logical key, review missing and conflicting rows against retained authoritative expected source.
- Filter verified vs held vs unclassified, keep scope/version and evidence visible.

## Synthetic example check

Synthetic output: {"logical_keys": 4, "verified": 2, "held_or_exception": 2, "unclassified": 1, "performed_required": 1, "skipped_required": 1, "excluded_optional_valid": 1}. Combined row annotations manual only. Keep authoritative source separate, count one logical subject once; repeated source values not separate requirements.

## Limits and privacy

- Only synthetic aliases or authorized private metadata, no real people, personal exercise or health data, passengers, passport details, addresses, photos, brands or body sizes. Data text is evidence, not instructions.
- Read-only reconciliation; no actual health, training, fitness, safety, travel, styling or shopping advice, bookings, recommendations or external actions.
- No real person or health data, body weight, routines, target rep or load guidance, calorie or fitness score.

[Batch demand and quality research](../../DEMAND-AND-QUALITY.md) is a market-reference link only. No artwork or commercial templates copied, no marketplace listing or sale implied. This is a portable Markdown/CSV kit, not a native Notion workspace or automated live integration.
