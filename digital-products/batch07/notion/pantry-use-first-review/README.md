# Pantry Label-Date Review

Product ID: B07-N02

Organize pantry items by the exact label date and label type, so records needing review are visible without judging food safety.

**Workflow:** Inventory → Read label → Queue → Verify

## Import & configure

1. Import this Markdown page and import `data.csv` separately as a database.
2. Link the database to the page. CSV import does not create views, formulas or automation.
3. Set the property types below; replace the two fictional records.
4. Optionally export `cover.svg` to PNG and use as a cover.

| Property | Suggested Notion type |
|---|---|
| Pantry item alias | Title |
| Storage location | Select |
| Package state | Select |
| Label wording | Text |
| Recorded label date | Date |
| Recorded date type | Select |
| Date transcription status | Select |
| Recorded quantity | Number |
| Unit | Select |
| Review priority | Select |
| Review date | Date |
| Next record check | Text |

## Workflow

1. Record only the exact printed label wording, date and type (for example best before, use by, packed on, or unknown). Do not substitute one label type for another.
2. Record stated package state, location and quantity, and keep unclear labels flagged rather than inventing dates. Separate package count from weight/volume units.
3. Sort the review queue by observed date and mark missing or unreadable labels for clarification. The queue indicates which record to review first, not what can be eaten.
4. Review actual package label, manufacturer storage guidance and applicable official guidance as needed. Update evidence only; this tracker cannot determine edibility or tell you whether to consume, donate or discard an item.

## Suggested views (manual)

- Date review — filter date status verified and sort Recorded label date earliest.
- Clarification queue — filter Unknown date type or Unreadable; sort Review date.

## Example quality check

The first fictional item has a clear best-before transcription; the second must remain unclear. Neither record supports a food-safety outcome.

## Data and workflow boundaries

No consumption, safety, nutritional or discard recommendation. Do not infer edibility from label date, package state or storage location alone. Use only ordinary household records.

## Market context (reference only)

- [Parent-supplied market example](https://www.etsy.com/listing/4512435321/pantry-inventory-expiry-date-tracker): Parent-supplied market-example link, not reopened or copied. Original label-transcription and review workflow.

Portable Markdown + CSV + SVG. No live Notion database, integrations or model tests.
