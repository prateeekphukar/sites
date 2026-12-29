# Consignment Records | Quick start

Two independent workbook tools, not a payment or inventory transaction system.

## 1. Review item custody

Open `consignment-item-custody-state-reconcile.xlsx`. Read Start Here first, then examine the synthetic examples in Tracker. Replace input cells (white); keep formula cells (teal). One current item authority and owner/venue/revision per row; record an independently evidenced intake, and optionally one subsequent transfer, sold, or returned event. The worksheet is intentionally limited to this two-event chain; use a full evidence ledger for longer histories. Preserve the exact observed revision, timestamps, and aliases. A held or matching record does not prove actual physical custody, legal ownership or permission to act.

Read the dashboard for matched, mismatch and held review counts.

## 2. Check sale statement line coverage

Open `consignment-sale-statement-line-coverage.xlsx`. Enter each expected sale tuple in Tracker even if the observed statement line is missing; enter only observed evidence and exact metadata. Record signed minor units in the declared currency (zero is a recorded amount, not blank). Review the dashboard and held rows, and compare eligible observed minus expected amounts only within matching metadata/currency. No payout, tax, commission or settlement calculation.

Both XLSX have 200 prepared rows ending at row 205. Keep the original blank inputs and formulas as a separate backup. For Google Sheets, upload a private copy and convert it; no public sharing or credentials needed. Native import and specific test evidence are in the source repository; native visual appearance is not asserted. All examples are invented. No legal, financial or tax advice. No external actions or automatic changes.

The original sources are public in the Peedeefff development repository. The bundle is a convenient packaging of existing product types, not exclusive source access.
