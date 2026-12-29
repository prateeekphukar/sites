# Pet Sitter Routine Task Evidence

Product ID: B11-N02

Review whether explicitly agreed nonmedical household task occurrences have matching recorded evidence; no care decisions.

**Workflow:** Set checklist → Match record → Check window → Review gaps

## Import and configure

1. Create a fresh Notion page and import this Markdown page; separately import `data.csv` as a database. Link the imported database to this page. Native Notion import has not been tested.
2. Set the property types below. Exact IDs, evidence aliases and dates/timestamps remain text where required to preserve the original representation. Check import values against the CSV, then duplicate for the next cutoff or period.
3. Outcome and review notes are manual review annotations, not automated formulas. Re-evaluate outcomes from original evidence whenever any row changes. Keep an untouched previous version for comparison; do not overwrite disputed facts to make a record look complete.
4. Set suggested views. Optionally convert original `cover.svg` to PNG and upload it as the page cover.

| Property | Suggested type |
|---|---|
| Row ref | Title |
| Occurrence ID | Text |
| Pet alias | Text |
| Visit alias | Text |
| Owner-agreed task key | Text |
| Agreement ref | Text |
| Window start UTC | Text |
| Window end UTC | Text |
| Recorded UTC | Text |
| Recorded outcome | Select |
| Evidence alias | Text |
| Review outcome | Select |
| Review note | Text |

## Review workflow

1. Scope owner instructions: Require nonmedical owner-approved checklist occurrences with unique occurrence ID and exact pet alias + visit alias + task key + time window. Exclude medication, dosage, food quantities/recommendations, health/wellbeing decisions, diet and unsafe tasks; hold if out-of-scope rather than interpreting. IDs not actual owner names or addresses.
2. Match evidence: Match distinct occurrence records to exact pet/visit/task; only use timestamps with explicit offset inside task window (start ≤ time < end) and ≤ cutoff. Require distinct completion evidence ref with recorded outcome done/skipped/unknown, no assumption that attended visit proves task done. Duplicate or conflicting evidence held; wrong alias/window, no valid evidence, unacknowledged scope hold. Future evidence separate.
3. Classify per occurrence: Done_recorded only with valid matching done evidence; skipped_recorded only explicit skip; unknown outcome/invalid or ambiguous record Hold; no matching record in complete evidence snapshot = missing_record. Do not infer actual physical action or animal care quality. If no complete intended inventory, rate null.
4. Report distinct checklist occurrence counts and recorded done fraction = done / distinct intended occurrences for complete nonempty inventory, including skipped/missing/hold. List manual record clarification, not actual instructions, caretaker contact, scheduling, or health advice.

## Suggested views (manual)

- Group Visit alias then Occurrence ID; manual count distinct occurrences, not rows. Confirm agreement and record aliases from source.
- Exceptions view: skipped, missing or hold; inspect recorded facts, not animal needs.

## Synthetic example check

At 13:00Z on 2 Apr complete inventory six distinct occurrences: one done, one skipped, one missing, three held; done recorded fraction 1/6. R6a and R6b count once. Intended occurrences without records use a Requirement-only row. No actual agreement, identity or access info in samples.

## Limits and privacy

- Use fictional IDs or private authorized aliases only; no real addresses, customer or animal owner identities, access codes, credentials, or unnecessary personal data.
- Read-only evidence review only. No purchase, scheduling, communication, external access or claim about actual actions; references are supplied records, not independently verified evidence.
- Only simple nonmedical owner-defined household routine tasks, e.g. put towel in agreed place or record cleaned washable bowl; do not give food, medication, exercise, treatment, animal health, safety or behavior guidance.
- No keys, exact location/address, owner contact or personal details, or actual visit access/schedule changes. This does not prove task performed or adequate care.

[Public comparator](https://www.etsy.com/listing/4586170088/pet-sitting-visit-report-handoff-kit) is a market-reference link only. No artwork or commercial templates copied, no marketplace listing or sale implied. This is a portable Markdown/CSV kit, not a native Notion workspace or automated live integration.
