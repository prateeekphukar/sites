# Move Item Condition Evidence Pair

Product ID: B09-N02

Review recorded condition before and after a move by exact item alias. Separate clear evidence pairs with unchanged or changed labels from unresolved pairs; no liability or valuation decisions.

**Workflow:** Pair records → Check dates → Compare labels → Hold gaps

## Import and configure

1. Import this Markdown page, then separately import `data.csv` as a database. Link the database to this page. Use a fresh snapshot per move, home or set of loans rather than mixing periods.
2. Set the property types below; keep IDs and evidence aliases as Text. Exact ISO timestamps remain Text unless configured and tested. Keep original CSV as an untouched reference, and review import values before replacing the fictional rows.
3. Add the suggested manual views; status and review notes are human-reviewed annotations, not automation or calculated formulas. Use original records to re-evaluate every outcome after editing.
4. Optionally export `cover.svg` to PNG and use as cover. No external image assets.

| Property | Suggested type |
|---|---|
| Row ref | Title |
| Item ID | Text |
| Phase | Select |
| Recorded timestamp UTC | Text |
| Recorded condition | Select |
| Evidence ref | Text |
| Outcome | Select |
| Review note | Text |

## Workflow

1. Define one move and explicit phase boundary timestamps; use mutually exclusive Before and After windows. The example uses Before at or before 09:00Z and After at or after 13:00Z on Jan 9.
2. Group by exact item alias. Demand exactly one valid row of each phase, nonempty independent evidence aliases, known condition labels from a supplied vocabulary and timestamps in the correct windows, with after strictly later than before. Hold duplicate/ref reuse (including across items), missing phase, conflicting condition, unclear timezone, invalid dates or unknown identity.
3. Only after validation compare recorded condition labels literally using the defined vocabulary; label either Unchanged or Changed. Do not assume condition from a filename, nor infer a new defect, cause, severity, value or coverage. References indicate records, not verified image contents.
4. Report distinct item IDs per bucket with source refs and manual evidence follow-up. Do not mark a held item complete until new verified evidence resolves the gap; preserve prior record versions.

## Suggested views (manual)

- Pair status — group by Outcome; manually count distinct item IDs.
- Evidence holds — filter Hold, review every before/after pair; compare source references in a private workspace.

## Example quality check

IT1 unchanged, IT2 changed, IT3 missing after, IT4 repeated evidence, IT5 invalid chronology; 2 usable pairs and 3 holds, 5 distinct items. If E4 is blank, IT2 becomes Hold, not Changed.

## Data and scope boundaries

Use fictitious item aliases and evidence aliases, not photo links, real addresses, faces, private possessions or value details. Do not adjudicate claims or inspect real files.

## Market context (reference only)

- [Public comparable reviewed in parent demand scan](https://www.vertex42.com/ExcelTemplates/inventory-spreadsheet.html): topic evidence only, not a source of copied artwork, layout or content. Original review workflow; no claim of verified sales.

Portable Markdown + CSV + original SVG; native Notion import, actual data and automation not verified.
