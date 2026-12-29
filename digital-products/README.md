# Peedeefff • Digital product factory

Batch 01 contains **23 template filesets across 16 distinct workflow families** (8 Notion import kits, 7 Google Sheets-importable XLSX workbooks, 8 Obsidian Markdown templates). Cross-format variants share a workflow ID and count once toward the distinct-workflow target.

- [Notion import kits](notion/README.md): editable Markdown, CSV, fictional sample rows and original SVG cover graphics.
- [Google Sheets workbook kits](sheets/README.md): XLSX with tracker, formula, dashboard/chart and validation; Google Sheets cloud import not verified.
- [Obsidian Markdown templates](obsidian/README.md): plugin-free notes and labeled workflow graphics; native app rendering not verified.
- [Five small automations](automations/README.md): read-only CSV reports for invoice aging, subscription renewals, habit logs, task queues and duplicate-review expenses. 8 offline unit tests and 5 sample commands passed.
- [Checked catalog](catalog.json): file hashes, individual QA status, workflow-family deduplication.

Source and examples are original; no commercial templates or third-party artwork were copied. The workbook generator uses the [XlsxWriter BSD-2-Clause library](https://github.com/jmcnamara/XlsxWriter/blob/main/LICENSE.txt), and workbook QA uses openpyxl, installed separately; no third-party code is vendored. This is a public GitHub source collection, not a paid marketplace listing or native shared Notion/Sheets workspace. Use local/private copies for personal or business records. The financial templates are tracking aids, not legal, tax or financial advice. No real financial or customer data is included.

QA entry point: `python verify_catalog.py`; run `python sheets/verify_sheets.py` for workbook checks (openpyxl required).
