# Membership Dues Evidence Allocation

Product ID: B10-N03

Reconcile bounded membership periods against confirmed receipt allocations in explicit currency minor units. No collection or payment actions.

**Workflow:** Set due evidence → Match allocations → Check sums → Review records

## Import and configure

1. Create a fresh Notion page and import this Markdown page; separately import `data.csv` as a database. Link the imported database to this page. Native Notion import has not been tested.
2. Set the property types below. Exact IDs, evidence aliases and dates/timestamps remain text where required to preserve the original representation. Check import values against the CSV, then duplicate for the next cutoff or period.
3. Outcome and review notes are manual review annotations, not automated formulas. Re-evaluate outcomes from original evidence whenever any row changes. Keep an untouched previous version for comparison; do not overwrite disputed facts to make a record look complete.
4. Set suggested views. Optionally convert original `cover.svg` to PNG and upload it as the page cover.

| Property | Suggested type |
|---|---|
| Obligation ID | Title |
| Member alias | Text |
| Period ID | Text |
| Currency | Text |
| Effective due minor | Number |
| Obligation status | Select |
| Obligation ref | Text |
| Receipt ID | Text |
| Receipt original minor | Number |
| Receipt evidence ref | Text |
| Allocation ID | Text |
| Allocated minor | Number |
| Receipt time UTC | Text |
| Outcome | Select |
| Review note | Text |

## Review workflow

1. Validate obligations: Require explicit period ID/bounds and one distinct member/period/currency obligation with amount in integer minor units and status due/waived/exempt supported by reference. Waived/exempt need explicit zero effective due, reason/ref and no unreviewed allocations; never infer exemption from absence. Use single declared currency per obligation; no conversion.
2. Validate receipt allocations: Require unique receipt ID with confirmed status, explicit original amount, currency, date ≤ cutoff and evidence. Each allocation unique, positive integer amount, exact member/obligation/period/currency; allow a receipt split across multiple same-member obligations only when all assignments explicit and sum allocations ≤ receipt amount, with remainder listed unallocated. Duplicate receipt/allocation/ref ambiguity, over-allocation or mismatches hold impacted obligations, not just drop suspect rows.
3. Compare records: Sum only verified timely, exact, nonconflicting allocations per obligation. If complete and assessable, classify no_verified_allocation, partial, exact, over, exempt; missing evidence or contradiction hold with null compared amount and gap. Over refers recorded compared amount only, not money owed/refund. Unmatched refs separate; no charge or enforcement.
4. Report by obligation grain and currency. Count statuses, assessable obligations and exact-due fraction only over assessable due obligations (exact / assessable due, exclude exemptions; null if none). Do not combine money across currencies, infer payment status or take financial action. List per-currency totals only if complete and clearly scoped; no actual financial advice.

## Suggested views (manual)

- Manual due evidence: group Outcome and currency then count distinct obligations, do not sum duplicate rows.
- Exception queue: Hold, Partial, Over, No verified allocation; collect corrected authorized records, not money.

## Synthetic example check

At 2027-02-01T00:00Z, six distinct obligations: 1 exact, 1 partial, 1 over, 1 exempt, 1 held, 1 no verified allocation. Four assessable due records, exact fraction 25%. This CSV is a combined example only; if multiple allocations per receipt, maintain one allocation row with same confirmed receipt data and verify the entire receipt allocation sum. Require explicit receipt status confirmation against supplied evidence (the sample receipts all confirmed); unresolved shared receipt fields hold.

## Limits and privacy

- Use fictional aliases or private authorized data only; never place real names, addresses, payment identifiers, credentials or sensitive evidence links in a shared template.
- A supplied record is not external verification. Do not claim real-world truth, compliance, account changes, messaging or completed transactions.
- Only aliases and integer minor units. No live financial data, payment details, actual charge, collections, legal/accounting advice, access restriction or contact.

[Public comparator](https://payhip.com/b/mfaIr) is a market-reference link only. No artwork or commercial templates copied, no marketplace listing or sale implied. This is a portable Markdown/CSV kit, not a native Notion workspace or automated live integration.
