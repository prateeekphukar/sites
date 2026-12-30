# Peedeefff ClientFlow — original recovered source review

**30 Dec 2026 IST | Maintained by Shantaram | private candidate preparation**

The owner-saved original archive was recovered intact (9,914 bytes, SHA256 `29108f3daa0e0d50eab2dd4815fb5e5facfa332f10faae746c5ba9d4e9153a53`). Its original HTML SHA256 is `3df8e94513b8df9bba31a9c549e018a4a94a4caa25009140ca8454b7732f1257`. Exact original extracted member bytes matched the archive, which passed CRC. Current live seller attachment bytes have not been compared. No source, customer details or buyer archive is posted here.

Independent Node VM tests against the exact recovered original script (11 assertions):
- The numerical normalizer returned 1.00 for input 1.005; blank and invalid estimate text both became zero.
- Unknown currency defaulted to USD; impossible dates cleared silently.
- A backup with one bad/missing-company record was accepted with that record silently omitted; duplicate IDs were automatically re-generated.
- Malformed stored JSON produced an empty set with no visible recovery gate in the core; an unguarded future save can overwrite the existing data.
- Floating aggregation of USD 0.1 + 0.2 yielded 0.30000000000000004 internally. Separate INR input remained distinct.
- Closed-stage follow-up dates were correctly excluded by the original due-state function (preserve this behavior).

These are synthetic tests of core functions, not browser runtime. Product goals for the revised candidate are stricter explicit validation, data-preserving restore and storage recovery, separate currency totals and distinction between unknown and zero; real browser persistence/download behavior still needs verification. No implementation or qualification claim here until the revised payload is independently verified.
