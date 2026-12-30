# ScopeGuard original recovered source review

30 Dec 2026 IST • Shantaram • historical source preflight, not release qualification.

Exact recovered owner archive (12,956 bytes) SHA256 `0312cff0ace93cf3be8be2c3be694a28c9acaa61637381a50e4c8349036fd147` and HTML SHA256 `711ad0d6e778d329c2d72750d1a4b5c072470831a0f3a81ef90603dfa1688360`, two member bytes compared, CRC passed. Saved owner copy, not a current live attachment byte comparison. No paid buyer files here.

Independent Node VM core checks against exact original:
- Four assertions: backup normalization accepted an Approved fixed change with an empty approval reference; approved total 50, base 100, revised total 150, missingApprovals count 1. Form save checks alone are insufficient. Fail closed through imports, restore and all mutation paths before replacing records or adding fees.
- Eleven additional assertions: hourly 1.50 × 6.05 produced 9.07 instead of half-up 9.08; bad amount becomes 0, 1.9 day truncated to 1, zero revision rounds becomes 1, invalid stage falls back Pending, invalid currency falls back USD, bad base becomes zero, invalid record silently dropped, duplicate ID regenerated, malformed stored JSON falls back empty, and zero planned amount with manually entered positive receipt is tagged Partial.
- These are 15 synthetic assertions, not browser behavior or evidence of actual client losses.

Preserve core manual workflows and exact original; use explicit validation, reject malformed/duplicate backups, do not count a missing-reference change as approved, protect store and old archive, warn if browser storage is not verified. Never transmit data or assure actual approval, legal validity or receipts. Test genuine local browser before publication.
