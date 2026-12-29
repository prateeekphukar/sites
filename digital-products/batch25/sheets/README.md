# Peedeefff • Manuscript, conference and fictional tasting record workbooks

Six original designed XLSX workbooks, each with 200 prepared Tracker rows, validation, formula outputs, filters, conditional formatting, a legible KPI dashboard and an original count-based chart. All records synthetic and alias-only. No actual manuscript or abstract text, author/customer/presenter identities, submissions, publishing, judging, external contact, actual coffee reveal or preparation, sensory/industry standards, quality recommendations, health/safety advice or payment activity.

| Workbook | Scope and sample |
|---|---|
| Manuscript Chapter Revision Word Count Reconcile | Exact project, revision, chapter, sequence and independently observed planned/actual count. Explicit zero distinct blank. Nine known required, three comparable, six held; complete group totals withheld unless declared inventory is coherent. Row signed difference and complete group totals live in Tracker. |
| Manuscript Cross Reference Target Coverage Audit | Enter separately inventoried target IDs/types/versions and required occurrences. Two references may legitimately resolve to one known target; orphan, wrong type, stale and missing proofs held. Eight known required occurrences, two exact, six held, two held target rows. |
| Conference Abstract Version Decision Evidence Reconcile | Exact event/track/abstract/current revision plus independently supplied observed receipt; accepted/declined require receipt, pending explicitly recorded without it. Nine known required, one accepted, one declined, one pending, six held. No actual decision or review of research quality. |
| Conference Poster Board Session Assignment Audit | One declared board per session, exact matching confirmed poster and evidence; same poster/slot can be reused across sessions, conflicting simultaneous claims held. Ten known, two assigned match, one unassigned, one withdrawn, six held; no actual assignment or floorplan advice. |
| Coffee Blind Sample Code Reveal Reconcile | Fictional session and key revision, independent expected/observed sample codes and reveal evidence. Within-round uniqueness, different-round reuse allowed, explicit unrevealed distinct from missing. Ten known required, two match, one unrevealed, seven held. |
| Coffee Replicate Score Record Coverage Audit | Synthetic 0–10 integer ordinal-scale records only, same session/sample/rubric/replicate key and independently recorded support. Nine known, four recorded, five held; complete sample means only with valid complete inventory. Sample 0/8 mean 4; no quality, ranking or comparison recommendation. |

Work in a private copy. Read the workbook's Start Here and Tracker headers; clear fictional records only after saving them. Extend formula, validation and chart ranges if adding rows beyond 205. Keep input and derived fields distinct. Charts compare counts, not dissimilar units. Native rendering not verified.

## QA

Rebuild with `python build_sheets.py` (XlsxWriter), then `python verify_sheets.py` (openpyxl). Rebuilding changes binary metadata; retain the frozen versions for exact QA. Static QA: 3,800 Tracker formulas, 221 authored sample formula cells, 31 KPIs and 114 chart source/cache comparisons, chart axis/anchor and validation checks. All six [local dashboard PNGs](previews/) directly rendered from the source and inspected; no native visual claims. Exact native proof detail: [Native QA](NATIVE-QA.md). No LibreOffice evidence.
