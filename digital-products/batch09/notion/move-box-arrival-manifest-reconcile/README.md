# Move Box Arrival Reconciliation

Product ID: B09-N01

Dispatched does not mean delivered. Compare each expected box with the recorded arrival and destination room, isolate exceptions and leave incomplete evidence unresolved.

**Workflow:** Match IDs → Check rooms → Resolve gaps → Verify close

## Import and configure

1. Import this Markdown page, then separately import `data.csv` as a database. Link the database to this page. Use a fresh snapshot per move, home or set of loans rather than mixing periods.
2. Set the property types below; keep IDs and evidence aliases as Text. Exact ISO timestamps remain Text unless configured and tested. Keep original CSV as an untouched reference, and review import values before replacing the fictional rows.
3. Add the suggested manual views; status and review notes are human-reviewed annotations, not automation or calculated formulas. Use original records to re-evaluate every outcome after editing.
4. Optionally export `cover.svg` to PNG and use as cover. No external image assets.

| Property | Suggested type |
|---|---|
| Row ref | Title |
| Box ID | Text |
| Record type | Select |
| Expected room | Text |
| Observed room | Text |
| Evidence ref | Text |
| Outcome | Select |
| Review note | Text |

## Workflow

1. Choose one move and as-of cut-off; use only supplied dispatch and arrival evidence, one distinct row ref per event. A dispatch is a record of departure, not a packed checklist. A dispatch requires box ID, expected room and evidence; an arrival requires observed room and evidence.
2. Group by exact box ID across record types. Hold the entire box if an ID or record ref is missing/reused, either side has multiple records, required fields/evidence conflict or source completeness is unknown. Do not resolve duplicates by latest timestamp alone.
3. For valid records, label one dispatch + one arrival with exact same room Matched; different room Wrong room. Dispatch without arrival = Missing arrival in the supplied complete snapshot; arrival without dispatch = Unexpected arrival. Unknown completeness changes unpaired classification to Hold.
4. Count distinct IDs, not rows: report matched, missing, wrong room, unexpected and held separately. Missing means missing from the snapshot, not proven lost. Close only a resolved exception when a new reconciled snapshot proves what changed; preserve original row references.

## Suggested views (manual)

- Outcome dashboard — group by Outcome, filter one current move snapshot; manually count distinct IDs, never use raw row counts as box counts.
- Exceptions — filter all statuses except Matched; inspect source pairs before marking resolution.

## Example quality check

BX1 matched; BX2 missing arrival; BX3 wrong room; BX4 unexpected; BX5 held for repeated arrivals. 5 distinct boxes, 9 records. If arrival A3 lacks evidence, BX3 becomes Hold, not Matched or Wrong room. No physical item location is inferred.

## Data and scope boundaries

Move and box aliases only. Do not use addresses, photos or personal names in a public copy; no contact, tracking, delivery claim or liability decision.

## Market context (reference only)

- [Public comparable reviewed in parent demand scan](https://www.etsy.com/listing/1718587608/moving-planner-google-sheets-home-moving): topic evidence only, not a source of copied artwork, layout or content. Original review workflow; no claim of verified sales.

Portable Markdown + CSV + original SVG; native Notion import, actual data and automation not verified.
