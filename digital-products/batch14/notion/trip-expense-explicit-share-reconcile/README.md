# Trip Expense Explicit Share Reconciliation

Product ID: B14-N01

Review explicit unequal participant shares against versioned recorded expense amounts; no financial advice/payment.

**Workflow:** Set expense → Match shares → Check totals → Review holds

## Import and configure

1. Create a fresh Notion page and import this Markdown page; separately import `data.csv` as a database. Link the imported database to this page. Native Notion import has not been tested.
2. Set the property types below. Exact IDs, evidence aliases and dates/timestamps remain text where required to preserve the original representation. Check import values against the CSV, then duplicate for the next cutoff or period.
3. Outcome and review notes are manual review annotations, not automated formulas. Re-evaluate outcomes from original evidence whenever any row changes. Keep an untouched previous version for comparison; do not overwrite disputed facts to make a record look complete.
4. Set suggested views. Optionally convert original `cover.svg` to PNG and upload it as the page cover.

| Property | Suggested type |
|---|---|
| Row ref | Title |
| Expense ID | Text |
| Version | Text |
| Currency | Text |
| Minor units per major | Number |
| Payer alias | Text |
| Paid minor | Number |
| Receipt ref | Text |
| Participant | Text |
| Share ID | Text |
| Share minor | Number |
| Outcome | Select |
| Review note | Text |

## Review workflow

1. Validate scoped expense register: unique expense ID + version, explicit receipt evidence reference, one payer alias in authorized participant roster, positive integer minor-unit paid amount, exact declared currency and minor-unit scale. Hold conflicting duplicate expense IDs and receipt reused by distinct expenses. Do not infer payer/split, change currency or imply transaction actually occurred.
2. Validate each participant obligation: exact expense/version/currency with unique admin share ID and explicit participant alias; one explicit share per participant declared for expense, including zero. Provide intended participant roster for each expense; missing, extra, unknown, duplicated participant or missing administrative ID on a known participant line holds entire expense. Truly empty spreadsheet rows are not records. Nonnegative integer minor units only. Wrong currency or version held, no FX.
3. Compare allocation: sum all unique valid explicit shares exactly equals recorded paid amount, otherwise hold entire expense. For valid expense compute per-person net=recorded paid as payer minus recorded shares (integer minor units). Net sum must zero by currency; no assumed equality/fairness or suggested payment. Use exact integer arithmetic, not rounded dollars.
4. Aggregate exclusively reconciled expenses per currency, separately report held expense IDs and refs. Totals/net not actual bank balances or debt advice. Never include disputed shares or silently discard a bad participant to make allocation balance.

## Suggested views (manual)

- Group Expense ID and exact version, compare against separately declared participant roster. Do not sum repeated paid amounts as separate payments.
- Exception view: holds and missing administrative IDs with logical participant key present; truly blank rows omitted only.

## Synthetic example check

Complete intended roster P1/P2/P3 for each E1–E4, all USD 100 minor units per major. E1/E2 reconcile (1600 paid and shares), E3/E4 held. Reconciled-only nets P1 +500, P2 −400, P3 −100, sum0. Combined CSV repeats paid facts for manual group review; count each expense once. No actual payment.

## Limits and privacy

- Use fictional aliases or authorized private record metadata only; never include real identities, bank/payment details, protected book or media contents, document text, PII, credentials or access links. Supplied reference is not independent verification.
- Read-only arithmetic or record comparison; no actual payments, purchases, contacts, files, account operations, OCR or external lookups. Do not claim financial/legal/retention/accessibility/compliance conclusions.
- Record arithmetic only; no payment requests, debt advice, fairness assumptions, FX or tax/finance advice. Currency and minor unit explicit; never mix currencies.
- Only positive integer expense amount, explicit whole nonnegative shares. Zero valid only explicitly supplied; blank missing. Every intended participant requires a unique identifiable share record.

[Public comparator](https://www.etsy.com/listing/1709494686/travel-expense-splitter-google-sheets) is a market-reference link only. No artwork or commercial templates copied, no marketplace listing or sale implied. This is a portable Markdown/CSV kit, not a native Notion workspace or automated live integration.
