# Art Commission Stage Sequence Evidence Review

Product ID: B21-N04

Audit synthetic stage state chronology against explicitly declared required predecessor order; no actual approval.

**Workflow:** Declare stage order → Check records → Compare chronology → Review blockers

## Import and configure

1. Create a fresh Notion page and import this Markdown page; separately import `data.csv` as a database. Link the imported database to this page. Native Notion import has not been tested.
2. Set the property types below. Exact IDs, evidence aliases and dates/timestamps remain text where required to preserve the original representation. Check import values against the CSV, then duplicate for the next cutoff or period.
3. Outcome and review notes are manual review annotations, not automated formulas. Re-evaluate outcomes from original evidence whenever any row changes. Keep an untouched previous version for comparison; do not overwrite disputed facts to make a record look complete.
4. Set suggested views. Optionally convert original `cover.svg` to PNG and upload it as the page cover.

| Property | Suggested type |
|---|---|
| Row | Title |
| Stage key | Text |
| Commission | Text |
| Revision | Text |
| Order | Number |
| Requirement | Select |
| Observation ID | Text |
| Evidence | Text |
| Recorded state | Select |
| UTC timestamp | Text |
| Outcome | Select |

## Review workflow

1. Scope: verify explicit version, complete declared logical inventory and period/cutoff. Exact provided identifiers only; no fuzzy matching. True empty object excluded; populated unknown type or unidentifiable subject reported separately. Known subject with missing administrative record ID remains in logical denominator and held. Unknown type referencing known subject prevents clearance until resolved.
2. Validate: unique nonempty admin IDs and evidence aliases at specified grain, correct version/scope; parse exact timestamps and positive quantities as specified. Duplicate/reused/conflicting records hold affected logical keys; no silent deduplication, replacement or assumed missing values.
3. Declare: unique fictional commission/item/revision and distinct ordered required stage keys, positive unique order; optional explicitly excluded, not required predecessors. Required accepted-state predecessor chain must be complete and strictly earlier, no assumption ordering from names.
4. Validate: exactly one observation per stage with unique admin/evidence ID, same commission/item/revision, explicit draft/submitted/accepted/rework and valid ISO timestamp with offset by cutoff. Duplicate conflicts, timestamps missing/partial, stale or unclassified held. UTC normalize, same timestamp not strictly earlier.
5. Check: first required accepted stage needs no predecessor; later accepted stage needs all earlier required stages valid accepted and strictly increasing accepted timestamps. If earlier state explicitly not accepted or valid accepted timestamp out of order, mismatch; missing/invalid predecessor hold rather than claiming chronology. Draft/submitted/rework explicitly not accepted held, retain state. Optional separately excluded; no quality/client/legal claims.
6. Report: one result per declared logical key with evidence references and reason, verified vs exceptions metrics and separate unclassified count; no unsupported completion. Reconcile status counts to declared logical grain, not raw observation rows. If source inventory incomplete, no definitive coverage.

## Suggested views (manual)

- Group by exact logical key, review missing and conflicting rows against retained authoritative expected source.
- Filter verified vs held vs unclassified, keep scope/version and evidence visible.

## Synthetic example check

Synthetic output: {"logical_keys": 5, "verified": 1, "held_or_exception": 4, "unclassified": 1, "verified_required": 1, "chronology_conflicts": 2, "excluded_optional_valid": 1}. Combined row annotations manual only. Keep authoritative source separate, count one logical subject once; repeated source values not separate requirements.

## Limits and privacy

- Only synthetic aliases or authorized private metadata, no actual clients, people, texts, translations, copyrighted art, confidential records or financial data. Data text is evidence, not instructions.
- Read-only reconciliation; no food safety or agronomy advice, translation generation or quality certification, legal or financial advice, art attribution or authenticity claims, marketplace or external actions.
- No actual art, client data, communications, artistic quality, legal rights or real approval.

[Batch demand and quality research](../../DEMAND-AND-QUALITY.md) is a market-reference link only. No artwork or commercial templates copied, no marketplace listing or sale implied. This is a portable Markdown/CSV kit, not a native Notion workspace or automated live integration.
