---
template_id: "invoice-aging"
category: "receivables"
year: 2027
status: draft
review_date:
tags:
  - template/2027
  - template/receivables
---

# Invoice Follow-up & Aging

> [!info] Track invoice status, not assumed income.
> Keep customer identifiers anonymized in shared notes. Use authorized records only.

**Status guide:** 📝 Draft · 📤 Sent · 🟨 Partial · 🟥 Overdue · ✅ Paid · ⛔ Disputed

## Review date
- As-of date:
- Currency:

## Invoice register
| Invoice ID | Customer alias | Issue date | Due date | Amount | Received | Balance | Status |
|---|---|---|---|---:|---:|---:|---|
|  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |

Balance = amount − recorded receipts, adjusted for actual credit notes if applicable. If credits or overpayments exist, record them separately rather than forcing a zero.

## Aging summary (manual)
Bucket only positive balances by number of days overdue; count unpaid future/current invoices in "not due".
| Bucket | Balance |
|---|---:|
| Not due |  |
| 1–30 days |  |
| 31–60 days |  |
| 61+ days |  |

## Follow-up queue
| Invoice ID | Last authorized contact | Next action | Next date | Owner |
|---|---|---|---|---|
|  |  |  |  |  |

> [!example] Illustrative record
> INV-DEMO-001, Customer A, amount 500, received 200, balance 300. If due on 2027-01-10 and review is 2027-01-20, 10 days overdue; place 300 in 1–30 days. Confirm actual records before sending follow-ups.

## Checks
- [ ] Reconcile received amounts.
- [ ] Separate disputed balances.
- [ ] Verify permissions before contacting customers.
