# Peedeefff • Digital product factory

Batches 01–04 contain **77 template filesets across 67 distinct template workflow families** (24 Notion import kits, 28 Google Sheets-importable XLSX workbooks, 25 Obsidian note/vault kits), plus 20 Python task types, 6 JavaScript code kits, 5 n8n workflow starters, 6 skill-agent specifications and 8 detailed prompt kits. Cross-format variants share a workflow ID and count once toward the distinct-workflow target.

- [Notion import kits](notion/README.md): editable Markdown, CSV, fictional sample rows and original SVG cover graphics.
- [Google Sheets workbook kits](sheets/README.md): XLSX with tracker, formula, dashboard/chart and validation; Three 2027 starter workbooks tested in native Google Sheets with live recalculation, chart/validation metadata, and restored synthetic inputs; remaining workbook imports and visual rendering are unverified.
- [Obsidian Markdown templates](obsidian/README.md): plugin-free notes and labeled workflow graphics; native app rendering not verified.
- [Five small automations](automations/README.md): read-only CSV reports for invoice aging, subscription renewals, habit logs, task queues and duplicate-review expenses. 8 offline unit tests and 5 sample commands passed.
- Batch 02: [Notion business workflows](batch02/notion/README.md), [Sheets seller operations](batch02/sheets/README.md), [Obsidian knowledge and work](batch02/obsidian/README.md), [five additional automation commands](batch02/automations/README.md).
- Batch 03: [Notion retail/team workflows](batch03/notion/README.md), [Sheets operating tools](batch03/sheets/README.md), [Obsidian study/career/web QA](batch03/obsidian/README.md), [five new automation commands](batch03/automations/README.md).
- [2027 Reset Starter Pack listing draft](ready-to-sell/2027-reset-starter/Listing-draft.md) with checked ZIP, cover and PDF guide. Packaged from existing workflows; draft price $4.99; not marketplace-published, not counted as new templates.
- Batch 04: [designed Sheets dashboards](batch04/sheets/README.md), [client delivery control-room vault](batch04/obsidian-vaults/service-delivery-control-room/README.md), [standalone Python scripts](batch04/python/README.md), [JS code kits](batch04/code/README.md), [n8n workflow starters](batch04/n8n/README.md), [portable AI agent packs](batch04/agents/README.md) and [detailed prompt kits](batch04/prompts/README.md).
- [Quality gates and eight-category target](QUALITY-GATES.md): 10,000 distinct items per category, long-term target, no delivery or revenue guarantee. Global distinct template family count and category counts tracked separately.
- [Next distinct-workflow backlog](NEXT.md) (ideas only, not counted as built).
- [Checked catalog](catalog.json): file hashes, individual QA status, workflow-family deduplication.

Source and examples are original; no commercial templates or third-party artwork were copied. The workbook generator uses the [XlsxWriter BSD-2-Clause library](https://github.com/jmcnamara/XlsxWriter/blob/main/LICENSE.txt), and workbook QA uses openpyxl, installed separately; no third-party code is vendored. This is a public GitHub source collection, not a paid marketplace listing or native shared Notion/Sheets workspace. Use local/private copies for personal or business records. The financial templates are tracking aids, not legal, tax or financial advice. No real financial or customer data is included.

QA entry point: `python verify_catalog.py`; run `python sheets/verify_sheets.py` for workbook checks (openpyxl required).
