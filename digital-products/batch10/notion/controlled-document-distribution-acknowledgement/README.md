# Document Distribution Acknowledgement

Product ID: B10-N02

Match the exact authoritative issued revision to recipient receipt and acknowledgement evidence, and maintain a manual follow-up queue without sending anything.

**Workflow:** Issue version → Match recipient → Check dates → Review gaps

## Import and configure

1. Create a fresh Notion page and import this Markdown page; separately import `data.csv` as a database. Link the imported database to this page. Native Notion import has not been tested.
2. Set the property types below. Exact IDs, evidence aliases and dates/timestamps remain text where required to preserve the original representation. Check import values against the CSV, then duplicate for the next cutoff or period.
3. Outcome and review notes are manual review annotations, not automated formulas. Re-evaluate outcomes from original evidence whenever any row changes. Keep an untouched previous version for comparison; do not overwrite disputed facts to make a record look complete.
4. Set suggested views. Optionally convert original `cover.svg` to PNG and upload it as the page cover.

| Property | Suggested type |
|---|---|
| Assignment ID | Title |
| Document ID | Text |
| Current issued revision | Text |
| Issue UTC | Text |
| Issue ref | Text |
| Recipient alias | Text |
| Acknowledged revision | Text |
| Receipt UTC | Text |
| Acknowledgement UTC | Text |
| Evidence ref | Text |
| Outcome | Select |
| Review note | Text |

## Review workflow

1. Validate issue register: Require unique current document + issued revision, issue timestamp at/before cutoff and recorded issue reference. Match designated recipient assignment IDs and document/recipient pairs uniquely; no deduced recipients from past activity.
2. Compare acknowledgement evidence: Match exact current revision, assignment and recipient alias. Require unique ack reference and issue ≤ evidenced receipt ≤ acknowledgement ≤ cutoff, all with explicit timezone. Wrong version is mismatch even if receipt exists; absent evidence with incomplete snapshot holds. Duplicate/contradictory acknowledgements or assignments hold; never pick latest just to clear.
3. Classify each intended recipient/document pair: exact evidence = acknowledged_recorded, wrong revision = wrong_revision, no receipt and complete snapshot = missing_ack, ambiguous = hold. Unexpected acks listed separately. Future records do not count; missing chronology holds.
4. Review counts: Count distinct intended assignment grain, not raw acks. Acknowledgement fraction = current exact recorded ack / distinct intended pairs if complete and nonempty. Hold uncertainty. Acknowledgement only establishes a record, not reading, understanding, acceptance or compliance.

## Suggested views (manual)

- Current exact evidence: filter Acknowledged recorded; group Document ID and compare intended pairs.
- Action queue: wrong revision, missing or hold; require evidence before resolving.

## Synthetic example check

As of 2027-01-05T15:00Z, four intended pairs: 1 exact, 1 wrong version, 1 missing, 1 held. 25% recorded current-revision acknowledgements. This combined assignment register is manual; to review multiple ack records, preserve aliases in separate rows and hold duplicate pairs until resolved.

## Limits and privacy

- Use fictional aliases or private authorized data only; never place real names, addresses, payment identifiers, credentials or sensitive evidence links in a shared template.
- A supplied record is not external verification. Do not claim real-world truth, compliance, account changes, messaging or completed transactions.
- Receipt does not prove reading or acceptance. No sending, file change or regulatory guarantee.

[Public comparator](https://www.etsy.com/listing/4586222495/document-control-register-template-for) is a market-reference link only. No artwork or commercial templates copied, no marketplace listing or sale implied. This is a portable Markdown/CSV kit, not a native Notion workspace or automated live integration.
