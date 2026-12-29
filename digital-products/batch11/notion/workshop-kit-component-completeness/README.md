# Workshop Kit Component Completeness

Product ID: B11-N04

Review known individual paper craft kits and exact BOM version against supplied packed component evidence. No actual packing or distribution.

**Workflow:** Set known kits → Match BOM → Count evidence → Review gaps

## Import and configure

1. Create a fresh Notion page and import this Markdown page; separately import `data.csv` as a database. Link the imported database to this page. Native Notion import has not been tested.
2. Set the property types below. Exact IDs, evidence aliases and dates/timestamps remain text where required to preserve the original representation. Check import values against the CSV, then duplicate for the next cutoff or period.
3. Outcome and review notes are manual review annotations, not automated formulas. Re-evaluate outcomes from original evidence whenever any row changes. Keep an untouched previous version for comparison; do not overwrite disputed facts to make a record look complete.
4. Set suggested views. Optionally convert original `cover.svg` to PNG and upload it as the page cover.

| Property | Suggested type |
|---|---|
| Row ref | Title |
| Kit ID | Text |
| Project | Text |
| Required BOM version | Text |
| Required component | Text |
| Unit | Text |
| Required qty | Number |
| Packed component | Text |
| Packed version | Text |
| Packed unit | Text |
| Recorded qty | Number |
| Recorded UTC | Text |
| Evidence ref | Text |
| Component outcome | Select |
| Kit outcome | Select |
| Review note | Text |

## Review workflow

1. Define actual documented kit inventory: require unique individual kit IDs, project and exact authoritative BOM version; complete required component list for version with unique component IDs, exact units and positive counts. Missing/zero required list not automatic complete. Entire workflow limited to nonhazardous paper craft record checks.
2. Match packed evidence: match exact kit ID + component + BOM version and unit; require unique record ID and reference with explicit counted quantity and timestamp ≤ cutoff. Use one verified count row per required component (not additive snapshots); duplicate/conflicting records or uncertain scope hold kit. Unexpected component IDs listed separately and held for clarification; no assumed packed items.
3. Compare by required component: valid recorded count equal required = matched_recorded; below = short_recorded; above = over_recorded; absent with complete snapshot = missing_record (not zero); invalid ID/version/unit/record/duplicate evidence = hold. Report unexpected components without adding to required denominator. If kit has wrong project/version or complete required BOM not supplied, hold whole kit.
4. Roll up by distinct kit: complete_recorded only if a nonempty required BOM, every required line uniquely exact, no unexpected/conflict and explicit complete packed evidence scope. Short/missing/over with all other records valid = incomplete_recorded; ambiguity or unexpected = hold. Ratio complete kits / known kits when complete nonempty inventory; unknown/zero denominator null. No actual distribution, packing, craft tool or safety assertion.

## Suggested views (manual)

- Group Kit ID; inspect all required lines and unexpected evidence. Count distinct kit IDs, not component rows. Require independent actual authoritative BOM reference before marking complete.
- Exceptions: incomplete or hold kit; inspect missing/over/short/wrong version/duplicate/ unexpected lines, preserve actual supplied refs.

## Synthetic example check

Cutoff 1 May 10:00Z, known five kits: K1 complete, K2/K3 incomplete, K4/K5 held. Ratio 1/5. This Notion combined registry uses a Requirement-only row for missing packed component and unexpected-only row with blank required fields. Validate against separate current BOM records (same V1 requires 2 sheets/3 stickers), never infer BOM from packed data.

## Limits and privacy

- Use fictional IDs or private authorized aliases only; no real addresses, customer or animal owner identities, access codes, credentials, or unnecessary personal data.
- Read-only evidence review only. No purchase, scheduling, communication, external access or claim about actual actions; references are supplied records, not independently verified evidence.
- Only simple paper materials; no actual actions, hazardous tools, safety recommendations or conclusions.

[Public comparator](https://www.etsy.com/listing/4596804827/holiday-craft-night-planner-christmas) is a market-reference link only. No artwork or commercial templates copied, no marketplace listing or sale implied. This is a portable Markdown/CSV kit, not a native Notion workspace or automated live integration.
