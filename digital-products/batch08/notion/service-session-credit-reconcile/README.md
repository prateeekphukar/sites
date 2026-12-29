# Service Session Unit Review

Product ID: B08-N03

Reconcile supplied session allowance against distinct, verified completed units, isolating pending, voided, duplicate and over-allowance items without money, charge or entitlement decisions.

**Workflow:** Load allowance → Verify units → Compute gap → Hold exceptions

## Import & configure

1. Import this Markdown page and separately import `data.csv` as a database.
2. Link the database to this page. CSV import does not create views, formulas or automation.
3. Set the suggested types below; replace the fictional records after reviewing the example. ISO timestamps remain Text unless explicitly configured and tested.
4. Optionally export `cover.svg` to PNG and use as a cover.

| Property | Suggested Notion type |
|---|---|
| Credit review reference | Title |
| Package alias | Text |
| Allowance evidence ref | Text |
| Allowance units | Number |
| Distinct completed units | Number |
| Completed-ID evidence refs | Text |
| Pending units held | Number |
| Voided units separate | Number |
| Duplicate or unclear IDs held | Text |
| Reported remaining units | Number |
| Over-allowance units held | Number |
| Review state | Select |
| Manual verification action | Text |

## Workflow

1. Verify the relevant allowance, scope and period from the supplied source. Units must be comparable and nonnegative; missing allowance cannot be treated as zero.
2. Count each distinct verified completed session ID once and only in the applicable package. Hold pending/unknown and conflicting duplicates; voided units are separate and not deducted. If duplicate rows are identical, collapse reference duplicates only after evidence verification.
3. Compute displayed remaining = max(0, allowance − verified completed units) and over-allowance = max(0, verified completed units − allowance). A non-zero overage is a review discrepancy, not authorization to consume/charge additional credits.
4. Keep held units and source refs visible; reconcile with the authorized service record owner. Never modify balances, grant, revoke, redeem sessions or infer payment/fees.

## Suggested views (manual)

- Remaining & overage — sort Reported remaining units and filter Over-allowance units held greater than 0.
- Held items — filter pending or duplicate unclear refs; examine each ID in the approved record system.

## Example quality check

A: 4−2=2 remaining, no overage; pending/voided/duplicate unclear excluded. B: max(0,1−2)=0 remaining; one over-allowance unit held. No credit account change.

## Data and workflow boundaries

No customer data, money, monetary value, tax or financial advice. Not authorization to use, refund, grant or redeem actual credits; use synthetic aliases and evidence refs.

## Market context (reference only)

- [Parent-supplied market example](https://www.etsy.com/listing/4583181195/tutoring-business-tracker-session-log): Parent-supplied market reference only; no copying. Original allowance/exception reconciliation rather than a generic session tracker.

Portable Markdown + CSV + SVG. No live Notion database or integrations.
