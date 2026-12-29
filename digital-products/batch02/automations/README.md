# Peedeefff Mini Automations — Batch 02
Five additional original, read-only Python 3.9+ standard-library CLI reports. Local files are read on the user's explicit command; JSON is printed to stdout. No network, sign-in, messages, deletion, renaming or other account action.

| Command | Purpose |
|---|---|
| schema | CSV column/header validation, missing/duplicate/blank headers, data widths and blank-cell counts without exposing cell values |
| filenames | Potential duplicate filenames, case-insensitive grouping, relative paths, explicit folder only; no content comparison |
| stock | Suggested reorder units based on hand stock, reserved quantities, open orders, thresholds and targets |
| utm | Typed CSV campaign URL composition with encoded values and preservation of unrelated parameters |
| timesheets | Exact minutes versus what an optional nearest-increment half-up rounding rule would produce, grouped by worker |

## Run (synthetic examples)
```sh
python3 mini_automations_02.py schema samples/schema.csv --required sku,qty,price
python3 mini_automations_02.py filenames samples/name-demo --recursive
python3 mini_automations_02.py stock samples/stock.csv
python3 mini_automations_02.py utm samples/utm.csv
python3 mini_automations_02.py timesheets samples/timesheets.csv --increment 15
python3 -B test_mini_automations_02.py
```

The schema sample intentionally contains duplicate/blank headers, a missing required column and a short record. Extra headers are reported but do not count as errors; blank cells are counts, not a required-field failure. Record ordinals count the CSV header as one; multiline physical lines can differ. Report details include the first 100 malformed widths.

Filename scan is nonrecursive unless explicitly requested, excludes dot-prefixed paths and symlinks, scans names rather than contents, and is capped by entry count (default 10,000). A duplicate name does not mean duplicate content. Do not scan private folders unless authorized. Run against a stable directory; concurrent filesystem edits are not supported. The sample uses separate directories so the filenames can coexist on case-insensitive filesystems. Use `--recursive` for the sample.

Stock uses nonnegative whole units, distinct case-sensitive SKU strings and projected availability = on-hand − reserved + on-order. Recommendations are informational and use a target level; they do not purchase anything or account for delivery uncertainty, shelf life or sales forecasts. Negative projected availability indicates a shortage.

UTM uses HTTP(S) URLs only, rejects embedded credentials, does not contact domains, preserves fragments and unrelated query pairs (re-encoded), and replaces preexisting standard UTM parameters without duplication. Source, medium and campaign are mandatory; term/content optional. Do not include access tokens or private visitor information in URLs.

Timesheet uses exact whole minutes per entry (0–1440), distinct IDs and dates in YYYY-MM-DD. It calculates a comparison only, not payroll, wages, legal compliance or tax advice. Use pseudonymous worker IDs where possible. Don't implement a rounding policy from this tool alone.

## Inputs -> outputs
```text
  CSV or explicit folder -> validate / inspect -> report on stdout
            |                                    |
        user-owned                           no write-back
```

## Quality
Ten automated tests and five CLI samples validate edge cases with synthetic data. No authenticated account, external service or real business record was accessed. Test code uses temporary local files for filename fixtures.
