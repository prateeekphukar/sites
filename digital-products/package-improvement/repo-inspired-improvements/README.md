# Peedeefff review workspace improvements
Original reusable foundation for future template improvements; NOT a separately counted product or marketplace listing. 30 Dec 2026 IST • Shantaram.

## Which references informed which work
All seven public GitHub repositories were read only. License text and metadata inspected; push timestamps are GitHub metadata, not a guarantee of maintenance/security. No upstream source code, assets, proprietary layout or theme copied.

| Repository | Declared license | Last push date (UTC observed) | Decision |
|---|---|---|---|
| [diegoeis/obsidianotion](https://github.com/diegoeis/obsidianotion) | [Unlicense](https://github.com/diegoeis/obsidianotion/blob/master/LICENSE) | 2026-08-24 | Reference opt-in variable-based visual styling and clean layout; original scoped CSS. |
| [chonnz/obsidian-notion-style](https://github.com/chonnz/obsidian-notion-style) | [MIT](https://github.com/chonnz/obsidian-notion-style/blob/master/LICENSE) | 2026-03-17 | Reference light/dark palette and clearer callout/table hierarchy; no copying. |
| [bgarciamoura/obsidian-notion-bases-plugin](https://github.com/bgarciamoura/obsidian-notion-bases-plugin) | [GPL-3.0](https://github.com/bgarciamoura/obsidian-notion-bases-plugin/blob/main/LICENSE) | 2026-09-02 | Reference frontmatter-driven multiple views and relations only; no GPL code incorporated or plugin installed. Native compatibility not verified. |
| [shanipix/google-sheets-dashboards-portfolio](https://github.com/shanipix/google-sheets-dashboards-portfolio) | No verified license | 2026-03-03 | Portfolio visual cues only; original KPI layout, chart labels, controlled formulas; no source/assets reused. |
| [mastroalex/gSheet-to-obsidian-notes](https://github.com/mastroalex/gSheet-to-obsidian-notes) | No verified license | 2024-01-14 | Reference manual row-to-note idea only. No gspread keys or Dataview JS; original offline static exporter. |
| [AndreaBellomia/GoogleSheetsNotion](https://github.com/AndreaBellomia/GoogleSheetsNotion) | No verified license | 2024-03-11 | Reference data-transfer purpose only. No Apps Script trigger, token, network, or copied code. Explicit offline Notion-compatible CSV first. |
| [quanphan2906/nobsidion](https://github.com/quanphan2906/nobsidion) | [GPL-3.0](https://github.com/quanphan2906/nobsidion/blob/master/LICENSE) | 2024-05-05 | Reference cross-tool navigation idea; not assume bidirectional safe sync. No GPL code, live vault upload, installation, or credentials. |

## Improvements delivered
1. Original `peedeefff-review.css` opt-in Obsidian note styling with light/dark tokens, restrained headings, callouts and tables, focus styling and print handling. No global theme update, no external fonts/assets. Native Obsidian visual rendering NOT TESTED.
2. `bridge.py`: strict offline review record CSV to static Markdown (Obsidian-ready) or a CSV for manual Notion import. Preserves explicit zero vs unknown; rejects duplicate IDs, malformed input, unsafe titles, formula-like text, invalid states, and unbounded input. No credentials/network, no Dataview runtime, no file write except user-directed shell redirection. Supports label-safe text only, not arbitrary rich text. Notion native import/runtime NOT TESTED; CSV roundtrip structurally tested.
3. Release Dashboard tab added to the existing Peedeefff Bundle Product & Market QA report using actual linked formulas, two charts, explicit source-area coverage and browser QA gate. Confirmed formula values and chart metadata in native Google Sheets; native visual appearance not verified. Matching tab in generated XLSX mirror keeps the same canonical sources, not a separate spreadsheet. This is a dashboard for QA status, not sales.
4. Static Obsidian design preview note is deliberately separate from the historical business log. No existing themes or plugins activated.

## Try the local synthetic bridge
```sh
python bridge.py sample.csv > example.md
python bridge.py sample.csv --format notion > notion-import.csv
python -m unittest -v test_bridge.py
```
Create a separate test vault, optionally copy the stylesheet into its `.obsidian/snippets/` directory and enable it in Appearance only if you choose. Copy `example.md` into that test vault; the note includes its scoped `cssclasses` property. Disable/remove the snippet to revert. No effects on notes without that class. Manual Notion import: create a disposable database, import CSV, verify columns and select properties; count blanks are unknown. Do not use real client or private notes for testing. Native Obsidian/Notion workflow is not claimed verified.

Future optional automated sync only after explicit review of exact permissions and destination, allowlist source/destination IDs, dry run, redaction, idempotent revisions, conflict holds and user-controlled writes. No background upload. 
