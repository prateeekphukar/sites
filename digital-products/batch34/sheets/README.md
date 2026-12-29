# Quilt-record arithmetic workbooks

Six original XLSX checks, 200 prepared rows per tracker, formula dashboards, charts, conditional formatting and editable synthetic inputs. Each checks an independent recorded claim rather than predicting material needs or giving cutting/sewing directions. Blank, zero, held and matched are distinct.

- [Alternating checkerboard counts](quilt-block-grid-checkerboard-parity-audit.xlsx) — phase-specific count claims.
- [Interior sashing topology](quilt-sashing-segment-cornerstone-count-audit.xlsx) — per-axis segment and intersection counts.
- [Sequential border dimensions](quilt-sequential-border-dimension-provenance.xlsx) — both intermediate and terminal claims.
- [Three-panel overlap axes](quilt-backing-panel-join-overlap-axis-audit.xlsx) — nonoverlapping join widths, minimum common height and both target dimensions.
- [Closed loop length](quilt-binding-closed-loop-join-length-reconcile.xlsx) — closure join loss and perimeter.
- [Three-component bundle yield](quilt-precut-bundle-integer-yield-reconcile.xlsx) — minimum integer capacity and residuals.

See [direct local dashboard previews](previews/) and [native QA](NATIVE-QA.md). Edit a private copy, read the Start Here tab and compare independent observations. No actual quilt pattern, material suitability, cutting, purchasing or external actions. Native Sheets visual layout not tested.

Build: `python build_sheets.py` (XlsxWriter). Check `python verify_sheets.py` (openpyxl). Expected outcomes and source code are included. No third-party workbooks or artwork.
