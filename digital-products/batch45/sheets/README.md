# Timecode and exact rational numeric record checks

Six original formula-backed XLSX workbooks, each with 200 prepared rows, Start Here tab, chart-backed dashboard, evidence/identity gates, data validation and conditional formatting. Numeric fictional metadata only. Copy privately; no actual media files are loaded or modified.

| Workbook | Independent mechanism |
|---|---|
| [29.97 drop-label index](timecode-2997-drop-label-index-audit.xlsx) | Declared 30-label/30000:1001 DF index; invalid skipped labels held, not actual dropped frames. |
| [24-hour single rollover](timecode-24h-single-rollover-duration-audit.xlsx) | Explicit one-day wrap under fixed 24 NDF indices; inclusive versus exclusive counts. |
| [Three segment rational rounding drift](timecode-three-segment-rational-rounding-drift-audit.xlsx) | Integer nearest half-up per segment versus aggregate; signed difference. |
| [Preserve count versus duration](timecode-preserve-count-vs-duration-ratio-audit.xlsx) | Bounded source/destination rate ratio and two independently rounded elapsed-millisecond calculations. |
| [NDF nominal clock drift](timecode-ndf-nominal-clock-drift-audit.xlsx) | Compare nominal versus fractional clock, using exact ratio then integer ms. |
| [Frame to sample boundary](timecode-frame-to-sample-boundary-rational-audit.xlsx) | Symbolic integer quotient, remainder, ceiling and nearest; no audio or music generation. |

See [native exact source QA](NATIVE-QA.md), [direct preview images](previews/), [static checks](verification.json), and [shared canonical normalization](../verify_cross_format.py). Regenerate with `python build_sheets.py` (XlsxWriter) and validate `python verify_sheets.py` (openpyxl). Each holds missing/invalid evidence blank; valid explicit zero is numeric. Chart previews are local; appearance in native Sheets not verified.

These are bounded record calculations, not actual media-edit, storage, synchronization, mixing, conform, standards compliance or output tools. No copyrighted content, actual audio/video/music, media parsing, generation, playback, rendering, or file manipulation. The frame/sample boundary is only an abstract numerical ratio.
