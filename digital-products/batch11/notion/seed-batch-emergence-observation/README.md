# Seed Batch Emergence Observation

Product ID: B11-N01

Review explicitly sown and cumulative emerged counts by batch without interpreting viability or advising planting.

**Workflow:** Set actual sown → Pick observation → Compare counts → Review unknowns

## Import and configure

1. Create a fresh Notion page and import this Markdown page; separately import `data.csv` as a database. Link the imported database to this page. Native Notion import has not been tested.
2. Set the property types below. Exact IDs, evidence aliases and dates/timestamps remain text where required to preserve the original representation. Check import values against the CSV, then duplicate for the next cutoff or period.
3. Outcome and review notes are manual review annotations, not automated formulas. Re-evaluate outcomes from original evidence whenever any row changes. Keep an untouched previous version for comparison; do not overwrite disputed facts to make a record look complete.
4. Set suggested views. Optionally convert original `cover.svg` to PNG and upload it as the page cover.

| Property | Suggested type |
|---|---|
| Row ref | Title |
| Batch ID | Text |
| Cultivar alias | Text |
| Source alias | Text |
| Sown UTC | Text |
| Actual sown | Number |
| Observation UTC | Text |
| Cumulative emerged | Number |
| Evidence ref | Text |
| Manual outcome | Select |
| Review note | Text |

## Review workflow

1. Define batch grain: Require one unique batch ID with explicitly recorded sown count (whole nonnegative integer), source, cultivar alias, sown timestamp and evidence. Select report window and cutoff with explicit offsets; reject duplicate or inconsistent baseline facts and missing timestamps, no assumption a packet count equals actual sown.
2. Resolve observations: Match exact batch ID and unique observation ID; every selected observation is cumulative emerged count, not new-emergence increment. At/before cutoff choose latest observation within the specified window, validate monotonic nondecreasing counts since sowing, chronology, evidence and count ≤ actual sown. Conflicting ties and duplicate IDs hold; unknown or corrections without explicit reconciled record hold. Future observations separate.
3. Calculate recorded rate: If valid observed and sown positive, emerged / sown; exact observed zero yields 0% if denominator positive. No observation with a complete snapshot means not_observed and rate null, not zero. Zero denominator or missing sown count means hold and rate null. Do not average per-batch percentages as overall: sum assessable emerged and sown counts, then divide.
4. Return by batch: report emerged, sown, ratio, evidence and reason; count assessed/not observed/held separately and list future refs. Report aggregate per cultivar/source only if scope explicit; no conclusions about viability, success predictions, planting/weather or climate advice.

## Suggested views (manual)

- Group Batch ID, sort observation timestamp, show latest assessable record only in review. For each batch manually verify consistent baseline and separate sown evidence reference.
- Hold or not observed view: check conflicting baseline/observation and explicitly distinguish zero versus missing.

## Synthetic example check

Window 1 Mar 00:00Z to 8 Mar 00:00Z, complete known batch inventory. Assessed B1/B2 (7/18 weighted = 38.89%); B3/B6 not observed; B4/B5 held. This single combined registry requires manual verification of separate baseline sown evidence before marking ratios. Row count 7 ≠ 6 distinct batches.

## Limits and privacy

- Use fictional IDs or private authorized aliases only; no real addresses, customer or animal owner identities, access codes, credentials, or unnecessary personal data.
- Read-only evidence review only. No purchase, scheduling, communication, external access or claim about actual actions; references are supplied records, not independently verified evidence.
- Do not advise seed treatment, pesticides, fertilizer, climate, planting timing, or conclusions about seed viability; only compare observations.
- Do not add cumulative observations. Distinct explicit zero and unknown. For corrections to earlier cumulative records require a reconciled snapshot with source evidence; otherwise hold.

[Public comparator](https://www.etsy.com/listing/4340710536/seed-starting-germination-tracker-google) is a market-reference link only. No artwork or commercial templates copied, no marketplace listing or sale implied. This is a portable Markdown/CSV kit, not a native Notion workspace or automated live integration.
