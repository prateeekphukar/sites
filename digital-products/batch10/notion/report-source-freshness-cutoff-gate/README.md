# Report Source Freshness Cutoff Gate

Product ID: B10-N01

Track whether required source refresh evidence meets an explicit report cutoff. Separate stale, held, optional, and future-only facts.

**Workflow:** Define cutoff → Pick refresh → Compare age → Hold / review

## Import and configure

1. Create a fresh Notion page and import this Markdown page; separately import `data.csv` as a database. Link the imported database to this page. Native Notion import has not been tested.
2. Set the property types below. Exact IDs, evidence aliases and dates/timestamps remain text where required to preserve the original representation. Check import values against the CSV, then duplicate for the next cutoff or period.
3. Outcome and review notes are manual review annotations, not automated formulas. Re-evaluate outcomes from original evidence whenever any row changes. Keep an untouched previous version for comparison; do not overwrite disputed facts to make a record look complete.
4. Set suggested views. Optionally convert original `cover.svg` to PNG and upload it as the page cover.

| Property | Suggested type |
|---|---|
| Row ref | Title |
| Source ID | Text |
| Required? | Select |
| Max age min | Number |
| Event completed UTC | Text |
| Status | Select |
| Evidence ref | Text |
| Review cutoff UTC | Text |
| Manual outcome | Select |
| Review note | Text |

## Review workflow

1. Validate scope: Require explicit offset timestamps, unique source requirements and event aliases, nonnegative max age in minutes. Required and optional sources must be declared; use only supplied evidence. A cutoff before an event excludes it and is flagged separately; an unresolved ambiguous event that could affect cutoff holds the source.
2. Select refresh: For each source choose the latest event at or before cutoff ordered by normalized UTC. Require unique latest event time, terminal status success, success evidence reference and exact source match. Latest failed or unknown event holds even if an earlier success exists; do not quietly reuse an earlier success. Missing evidence, duplicates and unknown source aliases are reviewed.
3. Compare age: Subtract selected successful refresh completion time from cutoff in minutes; classify Fresh if age ≤ max age else Stale. Hold invalid requirements, conflicting evidence, incomplete snapshot, future-only or missing events with null age. For clearly future events only report them separately.
4. Gate report: Count distinct required source IDs by fresh/stale/hold; optional sources listed separately and never rescue or block a required gate (unattributed ambiguous evidence holds gate if could affect required sources). If no required sources, rate null and result not_assessable; if all required fresh and complete, ready_for_manual_review; else hold. Never claim actual report release.

## Suggested views (manual)

- Required exception view: filter Required and Stale/Hold; group Source ID, count distinct source IDs manually.
- Optional/future review: inspect out-of-scope timestamps; never clear a required source.

## Synthetic example check

4 required unique sources: fresh 1, stale 1, hold 2; optional 1 held. Rate 1/4, gate Hold. Rows E3/E4 count once for S-C. The Requirement-only row records a known source without refresh; repeat source requirements consistently per record. In contrast to the prompt, this Notion kit uses one combined manual registry with explicit Requirement rows.

## Limits and privacy

- Use fictional aliases or private authorized data only; never place real names, addresses, payment identifiers, credentials or sensitive evidence links in a shared template.
- A supplied record is not external verification. Do not claim real-world truth, compliance, account changes, messaging or completed transactions.
- Use cutoff rather than current clock. Exact boundary inclusive. Normalize explicit offsets, never assume local timezone. Duplicate event identity or tied latest events unresolved; a recent failed event is not fresh.
- Sources marked optional report independently; no access to live sources or refresh operation. A gate only assesses supplied refresh evidence, not data correctness/coverage.

[Public comparator](https://n8n.io/workflows/6190-postgres-data-freshness-monitoring-with-email-alerts/) is a market-reference link only. No artwork or commercial templates copied, no marketplace listing or sale implied. This is a portable Markdown/CSV kit, not a native Notion workspace or automated live integration.
