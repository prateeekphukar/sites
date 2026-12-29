# Peedeefff Mini Automations — Batch 03
Five additional original, local and read-only Python 3.9+ standard-library tools. No network, credentials, messages, live calendars, payments or record modifications. All reports print to stdout. The calendar exporter prints an interoperable text calendar for the user to inspect and optionally import themselves.

| Command | Output |
|---|---|
| links | Markdown common inline links missing, outside the selected root, absolute, or targeting a hidden path/symlink |
| calendar | Calendar .ics text, explicit UTC, unique event IDs, line folding and text escaping |
| reconcile | Exact date/currency/positive amount match candidates, duplicate-key ambiguities, unmatched receipts and statement items |
| backlog | Outstanding order/SKU units, due dates and overdue flags, remaining totals by SKU |
| digest | Seven-day Markdown note counts and approximate word counts from explicitly named files |

## Run all synthetic examples
```sh
python3 mini_automations_03.py links samples/links
python3 mini_automations_03.py calendar samples/events.csv --stamp 2027-01-14T12:00:00Z > synthetic.ics
python3 mini_automations_03.py reconcile samples/receipts.csv samples/statements.csv
python3 mini_automations_03.py backlog samples/orders.csv --today 2027-01-15
python3 mini_automations_03.py digest samples/notes/2027-01-10.md samples/notes/2027-01-15.md --today 2027-01-15
python3 -B test_mini_automations_03.py
```

The link checker only inspects .md files under your explicit root, skips hidden entries and symlink files/directories, checks simple inline relative links and image links, ignores code fences and simple inline code, ignores external URLs and pure fragment links, and reports outside-root links without reading their targets. It is not a full Markdown parser: reference-style links, wikilinks, HTML, escaped/nested link syntax and anchor validity are not covered. Use a stable directory; do not inspect folders without authorization. Entries cap defaults to 10,000; markdown files up to 2 MB each.

Calendar requires UTC timestamps in YYYY-MM-DDTHH:MM:SSZ; convert local times before input. No all-day, recurring, attendee or time-zone conversion features. Output uses CRLF and folded UTF-8 lines. A repeated event ID gives a stable synthetic UID; use globally distinct event IDs when merging source calendars. The printed event text contains your supplied descriptions, so inspect it privately before sharing/importing. No appointment is actually booked or event added.

Reconciliation is a review aid only: exact date, currency and amount uniquely present on one side each gives a candidate, not proof; multiple same-key records are ambiguous and never paired automatically. Positive charge amounts only, up to two decimal places, no exchange conversions, returns, fees, split/partial settlement matching or tax advice. Distinct receipt IDs and distinct transaction IDs required.

Backlog computes ordered minus shipped (nonnegative whole units) for unique order/SKU pairs. Due dates before the as-of date are overdue. It does not update inventory, choose procurement, ship, reserve or contact customers.

Weekly digest needs a simple frontmatter field `date: YYYY-MM-DD`, not a full YAML parser. It reports counts only, filenames and dates, no note body, task text or unrelated frontmatter; excludes fenced code. Approximate word counts, basic Markdown list checkboxes; 100 files maximum, 2 MB per file. Dates outside the inclusive trailing 7 days or missing dates are visibly skipped. Explicit files should be stable, non-hidden, ordinary Markdown files with no symlinks. Use synthetic inputs first.

## Local flow
```text
 explicit local inputs → validation → computation → stdout
                             │
                      flagged ambiguity
```

Ten synthetic unit tests; five actual CLI samples. No third-party code or real records used. Test code uses temporary files for Markdown and symlink fixtures.
