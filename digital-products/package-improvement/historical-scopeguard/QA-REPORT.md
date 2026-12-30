# Peedeefff ScopeGuard v1.1 — private functional draft QA

30 Dec 2026 IST • Shantaram • **No marketplace publication or actual browser qualification.**

## Exact source and corrected behavior

Recovered owner original ZIP 12,956 bytes SHA256 `0312cff0ace93cf3be8be2c3be694a28c9acaa61637381a50e4c8349036fd147` and HTML `711ad0d6e778d329c2d72750d1a4b5c072470831a0f3a81ef90603dfa1688360` unchanged; live attachment bytes not compared. [Original source review](ORIGINAL-SOURCE-REVIEW.md): 15 independent assertions (plus eight overlapping agent original checks). Original restore admitted Approved with empty reference, counted 50 over base100; original 1.50×6.05 = 9.07. Revised exact 45,078-byte HTML SHA256 `c82c28eafbff549ae9ffd2a1fbd2a19c94084f4d6c2d1d72ab61b2667fa0a586`.

Full record/date/ID/currency/decimal validation, approval-reference and recorded-date gate on all imports/mutations with defensive totals exclusion, changed Approved terms require new reviewed reference or Pending, single currency without relabel of existing amounts, half-up cent arithmetic (9.08), explicit whole days/rounds, reject overreceipt rather than clipping, v2 storage preserves legacy key and known conflicts/corruption/quota warnings, verified manual JSON backup and CSV formula-prefix protection. Reference merely a user-entered record label, not authentication, payment, proof of legal agreement or tamper detection. No transactional concurrent-tab lock.

## Independent end-to-end code QA

Initial isolated-core test was insufficient: root full-script simulated UI uncovered same-name validator and UI field generator, causing HTML to replace text and invalid approval restore to be accepted. Packaging halted immediately; distinct `checkedText` and UI field functions, updated full-script VM test (not sliced core), duplicate declaration assertion; final exact hash above passed all tests including exact text preservation and rejected restore without writing.

- 54/54 whole embedded Node VM core and injected storage adapter tests pass, no actual browser.
- 51 independent exact full-script minimal mock DOM/dynamic-form/storage/confirm/Blob assertions pass: exact plain text/approval, malformed backup and cancellation preserve state, form blocks missing reference, valid fee, changed terms with old reference blocked/new reference accepted, currency relabel blocked, overreceipt and fraction rejected, formula-safe CSV and manual draft request, quota/retry/dirty warning, corrupt raw export and in-memory-only restore.
- 24 independently calculated core assertions across 100 synthetic records: approved109.05, pending322.32, revised209.05, 30 approved days, used7/reserved15/remaining18, planned370.50, manually entered received85.50 and balance285.00, 10 overdue and plan exceeds project fee161.45. Independent rounding, leap date, duplicate, missing approval/date, currency and revision guards passed.
- Worked synthetic project base750 + approved150 =900, pending85, indicative +1 day, used1/reserved1/remaining0, planned900, manually recorded received400, balance500, overdue1 at fixed 2030-01-03; revised target 2030-01-11. Not actual fees, payment or approval.

Private ZIP SHA256 `3503540dfcde54089d09506b151d2f650359550ac8477b7b3186b7ca409efec7`, 375,934 bytes, 15 unique exact members/CRC/SHA passed. 8-page illustrated A4 PDF, 12 real browser checks all NOT_TESTED, valid v1/v2 and duplicate/missing-reference rejection fixtures, synthetic CSV and draft text, original cover, 60-second silent 1280x720 H264 schematic based on verified synthetic values (not screen recording), START HERE, limits, manifest and QA. Full decode; cover, guide page2 and 18s frame visually checked. No private buyer payload or Library ID in public Git.

**Release gate:** actual browser persistence, reload, download/restore, responsive rendering and local storage semantics remain untested; prior local Chromium absent/cloud file protocol denied, no workaround. Review using disposable data, stable folder and single tab. Storage unencrypted, not guaranteed; verify backups externally. 129 revised checks across suites (not 129 distinct features); no human time savings measured. $1.99 draft hypothesis not guaranteed lowest; current $6 listing unchanged, no unit sales or new publication. [Market review](../audit/SCOPEGUARD-MARKET-REVIEW-2026-12-30.md).
