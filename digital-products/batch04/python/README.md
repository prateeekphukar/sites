# Peedeefff: 5 standalone Python utilities — batch 04

Five original, dependency-free command-line utilities for recurring administrative and productivity work. Each has a separate entry point, synthetic fixture, and functional tests. All scripts read only the explicit local inputs; they do not email, upload, book, edit files, or access accounts. Outputs are JSON on stdout, not spreadsheets or live integrations. Python 3.10+ recommended. Run the examples from this folder. File-manifest safety relies on POSIX directory descriptors and no-follow flags (Linux/macOS on a supported filesystem); it fails closed on unsupported platforms.

| Utility | Typical user need | Inputs → report |
|---|---|---|
| Transfer buffer audit | A traveller wants to see if observed arrival leaves enough time for the next leg | arrivals + departures → planned / observed slack |
| JSONL error summary | A support operator needs a shareable count without exposing log content | JSON lines → level + fixed-category counts |
| Snapshot comparison | An operations analyst checks what changed between two exports | old + new CSV → added / removed / changed / ambiguous |
| SHA-256 manifest | A file owner inventories a specific handoff folder | visible regular files → sorted size + hash list |
| Decimal group summary | A bookkeeper or operations analyst needs a quick local pivot | CSV amount + group columns → count / sum / min / max |

## 1. Travel transfer buffer

```sh
python3 travel_transfer_buffer.py samples/transfers.csv
```

Headers: `transfer_id,planned_arrival,actual_arrival,next_departure,minimum_minutes`. Give all timestamps an explicit ISO UTC offset (for example `+05:30` or `Z`); actual arrival may be blank. IDs are unique and minimum minutes must be an integer 0–1440. Provide the actual departure in the correct time zone, and include immigration/security/walking allowance yourself; no timetable lookup or travel assurance is implied. The tool uses departure minus arrival minus your minimum transfer duration, flooring to whole minutes. Negative means short; blank actual means unknown, not late. Sample DEMO-A is planned +30, observed −5. DEMO-C is exactly zero observed slack.

Workflow: 📅 Timestamp pair → ⏱ Offset-aware difference → 🚦 Slack versus your minimum.

## 2. JSONL error summary

```sh
python3 jsonl_error_summary.py samples/app-log.jsonl
```

Prepare one JSON object per line, with optional `level` and `category`. Recognized levels are DEBUG, INFO, WARN/WARNING, ERROR, CRITICAL. Known error categories are timeout, validation, dependency, permission, resource, unknown; other strings collapse to unknown. Errors are ERROR + CRITICAL. Non-object or malformed lines are counted, not reproduced. Message text, identifiers, URLs and arbitrary category strings are never included. Max 100,000 lines, 20 MiB total, 1 MiB per line. Sample has 3 errors, one malformed line, one unrecognized level. This is a quick severity tally, not root-cause diagnosis.

Workflow: 🧾 Lines → 🧪 Parse → 🔒 Fixed taxonomy → 📊 Counts only.

## 3. CSV snapshot difference

```sh
python3 csv_snapshot_diff.py samples/before.csv samples/after.csv --key sku --compare price status
# Optional local inspection of business keys, which may be private:
python3 csv_snapshot_diff.py samples/before.csv samples/after.csv --key sku --compare price status --show-keys
```

Prepare two UTF-8 CSV exports sharing the explicit key and comparison headers. Key strings are exact; leading zeros, case, and whitespace are preserved. Blank keys are counted and excluded. If a key is duplicated on either side, it is flagged ambiguous and excluded from all matched, added and removed counts; resolve duplicates upstream rather than trusting a guessed match. Text comparisons are exact, so 3.0 and 3.00 differ. Sample totals: added 1, removed 1, changed 1, unchanged 1, ambiguous 1. Default hides actual keys and field values; `--show-keys` lists only key values. Do not share output containing confidential identifiers.

Workflow: 📁 Before + after → 🔑 Key validation → ⚠️ Ambiguities held → 📊 Change counts.

## 4. Visible-file SHA-256 manifest

```sh
python3 file_sha256_manifest.py samples/manifest-demo
```

Name a stable folder you own. Hidden items, symbolic links, non-regular entries, and entries on a different device are skipped. Every absolute root component is opened with no-follow flags; recursive opening is descriptor-relative and file identities are checked before and after reading. Changed files or directory timestamps cause a nonzero exit. Relative paths are sorted; source files are untouched. The maximum is 10,000 visited entries, 100 MiB file data, and 64 directory levels. Paths and hashes remain potentially sensitive; do not share manifests of private folders. This tool is not a backup, a malware scan, or evidence of authorship. Use a stable folder, not a concurrent or untrusted filesystem; mount arrangements and link races on adversarial filesystems are outside its guarantee. Sample contains alpha.txt and report.txt.

Workflow: 📂 Explicit folder → 🔍 No-follow traversal → # SHA-256 + bytes → 🧾 Manifest.

## 5. Decimal CSV group summary

```sh
python3 csv_group_summary.py samples/grouped.csv --group category currency --value amount
```

Choose one or more group columns and one decimal numeric column. Values accept an optional plus/minus, 1–12 integer digits and up to 6 fractional digits. Blank values are counted and excluded; malformed values or rows stop the report. Preserve group text exactly. Report count, exact decimal sum, min and max for each group; numeric results are serialized as strings to avoid JSON floating-point errors. Include currency among grouping columns if monetary input uses more than one currency. No conversions, financial recommendations or tax logic are applied. Sample sums: materials/INR 80.50, materials/USD 7.30, shipping/USD −1.00, one blank excluded. Max 100,000 rows.

Workflow: 📥 Rows → 🔠 Group keys → 🧮 Decimal arithmetic → 📊 Deterministic summary.

## Verification

```sh
python3 -B -m unittest -v test_utilities.py
```

Tests exercise synthetic sample calculations, timezone offsets, fractional-minute shortfalls, duplicate and blank business keys, malformed inputs, redaction invariants, hidden and symlink exclusions, exact decimal arithmetic, and bounded file reads. The scripts are local CLI utilities, not installed background automations. They need no license or credentials for third-party services; code is original and uses Python's standard library. No guarantee of production suitability is made without checking your own input contracts.
