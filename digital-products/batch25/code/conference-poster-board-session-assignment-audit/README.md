# Conference poster board session assignment audit

![Original flow](diagram.svg)

Run `node run.mjs conference-poster-board-session-assignment-audit conference-poster-board-session-assignment-audit/sample.json` and `node --test test.mjs` from code. Independent expected.json provided. Node.js 18+, no dependencies; input JSON ≤1 MB and each array ≤500. Synthetic metadata only.

## Contract
Expected records type expected: id, event/layout revision, session, board, capacity exactly one, poster, abstract, current abstractRevision and final assetRevision. Observed type observed: same scope, board, poster and abstract when assigned, unique id/evidence and assigned/withdrawn/unassigned state. To count an assigned record, separately supplied decisionEvent, decisionAbstract, decisionAbstractRevision, decisionState accepted and decisionReceipt must match the expected event/current abstract. Also separately supplied assetEvent, assetPoster, assetRevision, assetAbstract, assetAbstractRevision and assetEvidence must match exact current final poster link. Distinct assignment, receipt and asset evidence aliases required; reuse of identical attestation across sessions allowed, conflicting reuse held. No actual file or decision access.

## Review policy
Exact board and poster identity alone is insufficient: an otherwise exact board assignment with old accepted abstract revision, pending/declined decision, missing receipt, stale final asset or incorrect linked abstract is held. Poster exclusivity within session and slot uniqueness remain; same exact poster may appear in another session. Withdrawn/unassigned distinct from missing and not confirmed. Missing admin retains known slot in required count. Unknown/duplicate/unclassified or stale records held; no inferred approval, actual judging, submissions, placements, communication, venue/safety advice, artwork or real private records.
