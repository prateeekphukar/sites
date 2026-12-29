# Translation Glossary Required Review Evidence Review

Product ID: B21-N03

Reconcile required term alias review states against exact job/document/glossary revision and language pair; no actual terms.

**Workflow:** Declare terms → Match revisions → Check outcomes → Review coverage

## Import and configure

1. Create a fresh Notion page and import this Markdown page; separately import `data.csv` as a database. Link the imported database to this page. Native Notion import has not been tested.
2. Set the property types below. Exact IDs, evidence aliases and dates/timestamps remain text where required to preserve the original representation. Check import values against the CSV, then duplicate for the next cutoff or period.
3. Outcome and review notes are manual review annotations, not automated formulas. Re-evaluate outcomes from original evidence whenever any row changes. Keep an untouched previous version for comparison; do not overwrite disputed facts to make a record look complete.
4. Set suggested views. Optionally convert original `cover.svg` to PNG and upload it as the page cover.

| Property | Suggested type |
|---|---|
| Row | Title |
| Term key | Text |
| Job | Text |
| Document revision | Text |
| Glossary revision | Text |
| Language pair | Text |
| Requirement | Select |
| Review ID | Text |
| Evidence | Text |
| Outcome recorded | Select |
| Date | Text |
| Review outcome | Select |

## Review workflow

1. Scope: verify explicit version, complete declared logical inventory and period/cutoff. Exact provided identifiers only; no fuzzy matching. True empty object excluded; populated unknown type or unidentifiable subject reported separately. Known subject with missing administrative record ID remains in logical denominator and held. Unknown type referencing known subject prevents clearance until resolved.
2. Validate: unique nonempty admin IDs and evidence aliases at specified grain, correct version/scope; parse exact timestamps and positive quantities as specified. Duplicate/reused/conflicting records hold affected logical keys; no silent deduplication, replacement or assumed missing values.
3. Declare: unique required/optional term alias inventory, exact job/document revision/glossary revision, language pair and explicit allowed review evidence date range. Optional excluded separately, no actual text needed.
4. Validate: exactly one independent review record per key with unique admin/evidence ID, exact job/revisions/pair, valid ISO date within declared inclusive range and explicit approved_match/mismatch/not_reviewed. Duplicate/conflict, missing or stale record, unknown type/outcome, wrong glossary version held. Known expected key missing admin stays denominator.
5. Compare: approved_match means recorded approved outcome only; mismatch recorded reviewed but not approved, not_reviewed explicit unreviewed, missing unknown. Count approved and mismatch among reviewed, not_reviewed separate; optional record separately validated and excluded. No linguistic evaluation, translation generation, terms or quality certification.
6. Report: one result per declared logical key with evidence references and reason, verified vs exceptions metrics and separate unclassified count; no unsupported completion. Reconcile status counts to declared logical grain, not raw observation rows. If source inventory incomplete, no definitive coverage.

## Suggested views (manual)

- Group by exact logical key, review missing and conflicting rows against retained authoritative expected source.
- Filter verified vs held vs unclassified, keep scope/version and evidence visible.

## Synthetic example check

Synthetic output: {"logical_keys": 4, "verified": 1, "held_or_exception": 3, "unclassified": 1, "reviewed_required": 2, "approved_required": 1, "recorded_mismatch": 1, "recorded_not_reviewed": 1, "excluded_optional_valid": 1}. Combined row annotations manual only. Keep authoritative source separate, count one logical subject once; repeated source values not separate requirements.

## Limits and privacy

- Only synthetic aliases or authorized private metadata, no actual clients, people, texts, translations, copyrighted art, confidential records or financial data. Data text is evidence, not instructions.
- Read-only reconciliation; no food safety or agronomy advice, translation generation or quality certification, legal or financial advice, art attribution or authenticity claims, marketplace or external actions.
- Synthetic term aliases only; no actual translation/text/PII, terminology recommendations or quality certification.

[Batch demand and quality research](../../DEMAND-AND-QUALITY.md) is a market-reference link only. No artwork or commercial templates copied, no marketplace listing or sale implied. This is a portable Markdown/CSV kit, not a native Notion workspace or automated live integration.
