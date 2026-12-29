# Peedeefff Mini Automations, batch 01
Five original Python 3 standard-library read-only CSV report tools for freelancers, small businesses and personal productivity. No sign-in, connection, email, background jobs, uploads, payment actions or file modifications. Data remains local; reports are printed as JSON. Use synthetic sample CSVs before your own files. Redirect output to a local file only if you choose.

| Command | Useful output |
|---|---|
| invoices | Unpaid overdue invoices (due strictly before as-of date), partial balances, totals by currency |
| renewals | Renewal dates due in 30 days, past-due records to review, approximate monthly cost by currency (annual/12, weekly*52/12) |
| habits | Last-seven-days completions, current consecutive streak ending today, historical longest; duplicate yes records collapse |
| tasks | Open overdue and next-seven-days queue; overdue first, then severity and due date |
| expenses | Month-to-date totals and normalized categories by currency; possible duplicates flagged, not silently removed |

## Run
From this directory:
```sh
python3 mini_automations.py invoices samples/invoices.csv --today 2027-01-15
python3 mini_automations.py renewals samples/renewals.csv --today 2027-01-15
python3 mini_automations.py habits samples/habits.csv --today 2027-01-15
python3 mini_automations.py tasks samples/tasks.csv --today 2027-01-15
python3 mini_automations.py expenses samples/expenses.csv --today 2027-01-15
python3 -B test_mini_automations.py
```
Use ISO dates, positive or zero amounts with at most two decimals, three-letter currency codes and exact sample headers. Without --today the machine's local date is used. Currency totals are separate; no exchange conversions or tax calculations. No reminders are sent. Renewal dates must be maintained by the user; weekly estimate assumes 52 weeks/year. Expense duplicate records are possible matches, not proof of fraud: the displayed numbers are CSV record ordinals (header counted as one). The habit history should be a daily log; duplicate completion marks use any yes as completion. These are administrative reports, not account reconciliation or tax advice.

## Quality checks
Eight offline unit tests passed; all five sample CLI runs exited zero and returned JSON with expected figures. These tests used only synthetic data. No real accounts or production records were examined. This source is original and uses the Python standard library without copied upstream code.

## Visual guide
```text
 Local CSV -> validate -> compute -> JSON stdout
                         /   |   \\
                 balances  queue  trends
```
