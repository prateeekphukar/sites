# Pet Sitter Supply Handoff Records

Product ID: B11-N03

Compare owner-defined nonmedical supply requirements to matching recorded quantities. No advice or actual care actions.

**Workflow:** Set requirement → Check records → Compare units → Review gaps

## Import and configure

1. Create a fresh Notion page and import this Markdown page; separately import `data.csv` as a database. Link the imported database to this page. Native Notion import has not been tested.
2. Set the property types below. Exact IDs, evidence aliases and dates/timestamps remain text where required to preserve the original representation. Check import values against the CSV, then duplicate for the next cutoff or period.
3. Outcome and review notes are manual review annotations, not automated formulas. Re-evaluate outcomes from original evidence whenever any row changes. Keep an untouched previous version for comparison; do not overwrite disputed facts to make a record look complete.
4. Set suggested views. Optionally convert original `cover.svg` to PNG and upload it as the page cover.

| Property | Suggested type |
|---|---|
| Requirement ID | Title |
| Period ID | Text |
| Item alias | Text |
| Location alias | Text |
| Unit | Text |
| Required quantity | Number |
| Optional | Checkbox |
| Agreement ref | Text |
| Record ID | Text |
| Recorded unit | Text |
| Recorded quantity | Number |
| Record status | Select |
| Recorded UTC | Text |
| Confirmed through UTC | Text |
| Evidence ref | Text |
| Review outcome | Select |
| Review note | Text |

## Review workflow

1. Define owner-specified requirements: require explicit care-period alias and unique nonmedical item requirement IDs with owner-defined quantity/units/location alias and agreed source ref. Only simple equipment/supplies like towel, bag, washable bowl or scoop; exclude food, medication, dosage, diet or welfare recommendations. Whole nonnegative quantities as specified, no advice on required amounts.
2. Validate recorded availability: match exact requirement/item/period/location alias and unit. Require unique confirmed quantity evidence with inspected/recorded timestamp ≤ cutoff and confirmed-through ≥ care end, with complete source snapshot and explicit availability scope. For this single-location kit require one consistent record per requirement. Duplicate records or IDs, uncertain availability, stale/future evidence, wrong units or source conflict hold; no inference from a storage label.
3. Compare record facts: valid confirmed quantity ≥ required = covered_recorded except zero requirement explicitly optional only (optional_excluded), actual below = short_recorded; no valid matching record in complete snapshot = missing_record. Unknown evidence or mismatched location/period/unit = hold and null comparison. Preserve explicit zero actual as real short if required >0.
4. Review totals: count unique positive requirement IDs, coverage fraction covered / intended positive requirements if complete nonempty; exclude explicitly optional zero entries and show separately. List clarification queue only; not actual handoff, purchases, access, or safety/care readiness determination.

## Suggested views (manual)

- Filter one period and positive requirements, group outcome, count distinct Requirement ID.
- Exception view: short/missing/hold. Inspect source ref and availability window; no purchase action.

## Synthetic example check

CP1 starts 2 Apr 11:00Z, ends 3 Apr 12:00Z, cutoff 2 Apr 09:00Z. Five positive required lines, 1 covered, 1 short, 1 missing, 2 held, one optional zero excluded. Coverage 20%. This Notion combined registry assumes single location/availability per requirement; keep independent source facts available for verification, preserve duplicate records for Hold.

## Limits and privacy

- Use fictional IDs or private authorized aliases only; no real addresses, customer or animal owner identities, access codes, credentials, or unnecessary personal data.
- Read-only evidence review only. No purchase, scheduling, communication, external access or claim about actual actions; references are supplied records, not independently verified evidence.
- Only simple nonmedical owner-defined household routine tasks, e.g. put towel in agreed place or record cleaned washable bowl; do not give food, medication, exercise, treatment, animal health, safety or behavior guidance.
- No keys, exact location/address, owner contact or personal details, or actual visit access/schedule changes. This does not prove task performed or adequate care.

[Public comparator](https://payhip.com/b/Ff9cw) is a market-reference link only. No artwork or commercial templates copied, no marketplace listing or sale implied. This is a portable Markdown/CSV kit, not a native Notion workspace or automated live integration.
