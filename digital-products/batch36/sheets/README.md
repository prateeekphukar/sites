# Sprite metadata arithmetic workbooks

Six original designed XLSX checks, each with 200 prepared rows, formula-backed graphical dashboard, conditional formatting, data validation and synthetic examples. Work on a local/private copy; independent recorded claims, exact coordinate conventions and held markers are explicit. No actual artwork, game or engine integrations are included.

- [Grid frame index and origin](sprite-grid-row-major-index-origin-audit.xlsx)
- [Trimmed pivot reconstruction](sprite-trim-pivot-source-reconstruction-audit.xlsx)
- [Clockwise quarter-turn coordinate transform](sprite-clockwise-quarter-turn-pixel-coordinate-audit.xlsx)
- [Padded rectangle disjointness and bounds](sprite-padded-rectangle-disjoint-bounds-audit.xlsx)
- [Nine-slice invariant edges and center](sprite-nine-slice-fixed-edge-center-extent-audit.xlsx)
- [Variable-duration ping-pong endpoint cycle](sprite-pingpong-endpoint-duration-cycle-audit.xlsx)

Read Start Here. Native test scope and known results in [native QA](NATIVE-QA.md); [direct local dashboard previews](previews/). Native visual and engine behavior remain unverified. Build `python build_sheets.py` (XlsxWriter), verify `python verify_sheets.py` (openpyxl). Original geometry, no protected artwork or third-party source copied.
