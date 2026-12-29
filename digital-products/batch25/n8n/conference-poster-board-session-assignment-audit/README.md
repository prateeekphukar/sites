# Conference poster board session assignment audit

**Manual only • Synthetic starter • Inactive**

Audit synthetic board-session and exact abstract/poster assignment records. No venue plan, physical site/crowd guidance or assignment action.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance import workflow.json via editor workflow menu; keep inactive. Verify Manual Trigger v1 → Synthetic fixture Code v2 JavaScript Run Once for All Items → Review Code v2 same mode.
2. Execute only the supplied synthetic fixture and compare output against expected result below. No credentials, API, external request, file action, judging, scheduling, messaging, actual reveal or payment nodes.
3. If import fails, manually recreate the three built-in nodes and paste the two jsCode strings. Native import/runtime not verified.
4. Adapt only with authorized synthetic metadata. One JSON envelope; bounded arrays (10,000 each); identifiers are exact trimmed nonblank aliases up to 80 chars. Cutoff and scope.effectiveAt are explicit ISO minute timestamps offset/Z, effectiveAt ≤ cutoff. Observation time must be within these inclusive bounds. No inferred timezone or locale.

## Configuration
scope eventAlias/layoutRevision/version/scopeRef/effectiveAt; expectedBoards sessionAlias/boardAlias/boardRowId/abstractAlias/posterAlias/currentAbstractRevision/finalPosterAssetRevision/capacity exactly 1/same scope/requirementRef.

assignmentRecords preserve exact board/session/poster/abstract metadata, state assigned/unassigned/withdrawn, recordId/evidenceRef/observedAt, and two **independently supplied attestations**:
- Decision: decisionEventAlias/decisionVersion, decisionState accepted, decisionReceiptId, acceptedAbstractAlias/acceptedAbstractRevision, decisionObservedAt. These must match the current expected abstract and declared event/version; pending, declined, receipt missing, stale or mismatched holds even exact board.
- Final asset: assetEventAlias/assetVersion/assetLayoutRevision, assetPosterAlias/assetRevision, assetLinkedAbstractAlias/assetLinkedAbstractRevision, assetEvidenceId, assetObservedAt. Exact final expected poster revision and current abstract linkage required. Both evidence observation times must fall within effectiveAt/cutoff and at/before assignment observation. Evidence aliases are distinct from assignment evidence and one another.
- Same poster may recur in another session only; identical attestations can legitimately be repeated across sessions, but competing claims under a receipt/asset evidence ID are held. Duplicate assignment record or same-session poster/board conflict held. Recorded withdrawn/unassigned never count as matched even if attestations are aligned.

Missing admin with known session/board remains required denominator. Unclassified held separately.

## Independent expected synthetic result
SESSION-A BOARD-1 matches with current accepted abstract ABS-R2 and final asset ASSET-R3; BOARD-2 withdrawn with valid attestations remains withdrawn. SESSION-B BOARD-1 legitimate same-poster reuse with identical attestation claims matches; BOARD-2 missing admin held; BOARD-3 missing. 2/5 matched (40%). Adverse tests keep exact board/session/poster but use old accepted revision, stale final asset version/link, pending/blank receipt, missing evidence or conflicting reused evidence; old assignment-only rule matches those cases, revised gate holds.

Review results, reason, unclassified records, and reviewRequired. Known logical keys remain in the denominator when administrative ID missing; unknown required identities make coverage undefined. Unclassified records separate from valid assessed values. A match is narrow supplied-record evidence, not independent authenticity or real-world approval. No external actions.

## Limits
Metadata-only; no actual manuscript, titles, text, author/customer/presenter identities, copyrighted rubric or artwork, actual event judging/eligibility, submission, communication or publication, actual tasting/sample reveal, brew techniques, sensory recommendations, health/safety advice, standardized quality claims, payments or external access.

## Verification
Offline tests included in parent test-workflows.cjs. Run node --test test-workflows.cjs from category root. Actual native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
