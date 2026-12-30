# FocusWeek v1.2 — private functional draft QA

30 Dec 2026 IST • Maintained by Shantaram • Browser release gate pending; not published.

Recovered owner original ZIP 9,006 bytes SHA256 `d421f4683d95fcbdd3d97b8f56f1205992ee6d14149aeab7d7722288c9781223` and original HTML `73d90d3424cc6c5bfb00b56a133812998f19e132fdd0ae662a5c310991840760`, unchanged; current live attachment bytes not compared. Seven independent [original checks](ORIGINAL-SOURCE-REVIEW.md) reproduced blank ID/overlapping restored schedule despite UI guard, corrupt storage fallback that is overwritten on save, and correctly recorded explicit zero (preserved). Revised exact 29,728-byte HTML SHA256 `a8449cb760bd3cc4b6aff46e5e92056e31c01e76e6d858da161b0714c1d8f01a`.

Date-local Monday–Sunday planner. Same-day half-open block boundaries validate adjacent blocks and reject overlaps in UI and restore; invalid/overlapping rows held defensively. Strict IDs globally unique across weeks, dates, bounds, whole minutes 0–1440 or null, categories, completion/notes and backup validation. Separate whole-week planned, actual-known subset planned, manually logged actual, signed difference and coverage. Empty week completion and no logged comparison N/A, numeric zero distinct from missing. Future planning allowed; manually supplied actuals are not authenticated. No overnight block, timer, payroll, billable evidence, automatic sync or productivity guarantee. Old v1 raw key preserved; invalid/known-changed storage blocked, recovery text, quota retry and backup-before-clear, CSV text formula protection while numeric negative deltas remain numeric.

## Tests

- 54/54 full embedded source Node tests including duplicate function declaration check, strict restore and storage adapter.
- 76 root full-script mock DOM/form, prompts, injected storage and Blob/download-request assertions: overlap/duplicates rejected, adjacent accepted, actual zero/null, edit retains actual and overlap gate, CSV, week navigation no write, backup+clear, corrupt/legacy/quota/external conflict.
- 1,300 independent comparison assertions over 100 seeded weekly fixtures with overlaps, duplicate IDs and invalid rows, eligible block totals, category/complete count, actual-known subset and delta. Repeated in default/Asia Kolkata/America New York, not separate cases.
- Worked Dec28 2026 fictional week: 180 minutes planned across four blocks, two logged actuals (including zero), planned subset 120, actual 75, signed difference -45; 2/4 complete. Jan4 2027 planning-only fixture and invalid overlap/duplicate fixtures. Not actual employee time or measured time saved.

Private ZIP SHA256 `db44b66a46fa46c32978c25369d2c40552bc3aa4d85a0312e0af0bf4892ed1b0` / 318,754 bytes, 16 unique exact entries with CRC/source equality. Includes self-contained HTML, START HERE, 8-page illustrated PDF, 12 actual browser checks all NOT_TESTED, v1/v2 practice, planned Jan4 and rejection fixtures, sample CSV/expected metrics, original cover, 60s silent 1280x720 H264 schematic, manifest and QA. Full video decode and cover/guide/video-frame visual review passed. Not a native screen recording.

**Release gate:** actual browser UI, responsive display, print, file export/reopen and storage persistence need genuine tests. Storage not encrypted or guaranteed, no atomic concurrent-tab lock; stable folder and one tab, verify local exports. No human time savings measured. $1.49 draft vs historical $4 unchanged; no publication or unit sales confirmed. [Market comparison](../audit/FOCUSWEEK-MARKET-REVIEW-2026-12-30.md).
