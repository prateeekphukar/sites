# Peedeefff ClientFlow v1.1 — private functional draft QA

30 Dec 2026 IST • Maintained by Shantaram • **No marketplace publication or native-browser release qualification.**

## Exact source and improvement

Original recovered ZIP 9,914 bytes SHA256 `29108f3daa0e0d50eab2dd4815fb5e5facfa332f10faae746c5ba9d4e9153a53` and HTML SHA256 `3df8e94513b8df9bba31a9c549e018a4a94a4caa25009140ca8454b7732f1257` preserved. The live attachment bytes were not accessed/compared. See [original source review](ORIGINAL-SOURCE-REVIEW.md). Revised self-contained 31,740-byte HTML SHA256 `8e4a0645008a3ccddff5a8dd97b58c073ebadee698657579cb2d02685357f6a7`.

The exact recovered original silently normalized bad/blank estimates to zero, defaulted an unknown currency, removed malformed records and re-IDed duplicates, defaulted corrupt storage to blank, and had binary floating aggregation. Revised strict record/field/ID/currency/date validation, exact decimal integer cents, zero versus unknown, full JSON restore validation before confirmation and replacement, versioned storage preserving legacy key, corrupt/raw recovery and readback/known conflict/quota warning, session backup and retry, text CSV formula-prefix protection. No transactional lock across simultaneously open tabs: avoid concurrent tabs. No automatic migration overwrites original v1. Closed deals still excluded from follow-up queue.

## Test evidence

- 48/48 exact revised embedded Node core and injected storage adapter tests passed; separate 11 independent original behavior assertions (plus five agent original checks; overlapping scopes).
- 43 independent exact full embedded script assertions with minimal mocked DOM, Blob/download, confirm and localStorage: fixture dashboard/queue, backup/CSV invocation, duplicate restore rejected without writes, canceled restore, invalid amount prevented, explicit zero, CSV prefix defense, quota visible with memory draft and dirty close warning, retry, corrupt raw export, blocked restore and legacy migration.
- 10 independent checked values from 100 synthetic records: USD784.70, INR1150.98, EUR1203.12, eight unknown open estimates, six queued earliest open records, true-zero and unknown distinctions, closed follow-up excluded.
- Five-record fixed 2030-01-02 fictional case: 4 open; 2 overdue/due today; INR18000.00 and USD600.30 open with 1 unknown; USD600.00 won (not cash); queue B, A, C.
- Private ZIP: 13 exact entries, CRC and each byte/SHA matched, 364,884 bytes SHA256 `066973a7fe403fa7a11863a6472066b371c69add1371d3358f068a94ee8dfd2d`. Contains 8-page illustrated A4 manual, 12-point real browser checklist (all NOT_TESTED), valid v1/v2 and duplicate-rejected fixtures, example CSV, cover, usage limits/START HERE/manifest/QA, 60-second original silent schematic 1280x720 H264 (not screen recording); verified full decode and visual cover/guide page 3/restore scene. Source/revised buyer payload and Library IDs not published.

**Browser gate:** actual local browser storage, reload, mobile layout, export and restore files untested; local Chromium executable unavailable and cloud file protocol denied earlier, no workaround. Extract and verify on intended browser with disposable examples. No guarantee of durability, encryption or tamper authenticity; manual offline file, no automated notification/contact/payment/FX. No measured human time savings. 101 revised assertions across test sets are not 101 independently distinct product features.

**Commercial scope:** $1.49 draft only; current live $5 unchanged. Multiple lower/free alternatives, no claim of price minimum or sales. [Market review](../audit/CLIENTFLOW-MARKET-REVIEW-2026-12-30.md). No account, spend, publishing or contact.
