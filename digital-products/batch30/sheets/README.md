# Peedeefff | Batch 30 designed puzzle key review workbooks

Six original bounded, fictional puzzle QA XLSX files. Each has 200 preallocated Tracker rows, color-coded calculated cells, input constraints/validation, a formula-driven dashboard with a derived chart, and quick-start instructions. Import a private copy into Google Sheets or use Excel; do not enter private student records, third-party puzzle content, or live business records.

| Workbook | Specific calculation | Diagram preview |
|---|---|---|
| [Crossword shared start](puzzle-crossword-shared-start-number-audit.xlsx) | Distinct row-major start-cell rank and shared A/D number, duplicate direction held | [PNG](previews/puzzle-crossword-shared-start-number-audit.png) |
| [Crossword crossing](puzzle-crossword-intersection-letter-audit.xlsx) | Geometric crossing, offsets and two exact letters | [PNG](previews/puzzle-crossword-intersection-letter-audit.png) |
| [Word search occurrence](puzzle-wordsearch-exact-occurrence-audit.xlsx) | Exactly 48 directed three-letter paths on 4×4 grid, unique hit and claimed key | [PNG](previews/puzzle-wordsearch-exact-occurrence-audit.png) |
| [Scramble multiplicities](puzzle-scramble-letter-multiplicity-audit.xlsx) | Exact A–Z histogram and changed order | [PNG](previews/puzzle-scramble-letter-multiplicity-audit.png) |
| [Educational card overlap](puzzle-bingo-pair-overlap-budget.xlsx) | Shared eight-token card subset against explicit cap; FREE excluded | [PNG](previews/puzzle-bingo-pair-overlap-budget.png) |
| [Mini Sudoku key](puzzle-mini-sudoku-key-consistency-audit.xlsx) | Row/column/box membership and nonzero clue agreement independently | [PNG](previews/puzzle-mini-sudoku-key-consistency-audit.png) |

These are not puzzle generators or solvers, nor a Sudoku uniqueness proof, real wagering tool or actual academic decision system. Read the first sheet for precise restrictions. The supplied local dashboard PNGs show original synthetic data, not native Google Sheets visuals. See [native QA](NATIVE-QA.md) for exact tested source hashes, recalculation results and limitations.

To reproduce, install XlsxWriter and openpyxl, then run `python build_sheets.py` and `python verify_sheets.py`. The source artifacts are original and publicly available; no marketplace sale is claimed.
