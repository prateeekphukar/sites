# Fictional blind sample code reveal reconcile

**Manual only • Synthetic starter • Inactive**

Compare fictional blind sample code and independently recorded reveal alias. No actual reveal action, sensory judgment, preparation method or quality claim.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance import workflow.json via editor workflow menu; keep inactive. Verify Manual Trigger v1 → Synthetic fixture Code v2 JavaScript Run Once for All Items → Review Code v2 same mode.
2. Execute only the supplied synthetic fixture and compare output against expected result below. No credentials, API, external request, file action, judging, scheduling, messaging, actual reveal or payment nodes.
3. If import fails, manually recreate the three built-in nodes and paste the two jsCode strings. Native import/runtime not verified.
4. Adapt only with authorized synthetic metadata. One JSON envelope; bounded arrays (10,000 each); identifiers are exact trimmed nonblank aliases up to 80 chars. Cutoff and scope.effectiveAt are explicit ISO minute timestamps offset/Z, effectiveAt ≤ cutoff. Observation time must be within these inclusive bounds. No inferred timezone or locale.

## Configuration
scope sessionAlias/keyVersion/version/scopeRef/effectiveAt and cutoff as before; expectedCodes roundAlias/blindCode/sampleAlias/codeRowId/same scope/requirementRef/sealEvidenceId unique per code/sealAt UTC ISO minute Z/roundCloseAt UTC ISO minute Z. Expected round close must agree across all code rows in that round.

revealRecords roundAlias/blindCode/sampleAlias exact (nonblank for revealed; explicit null for unrevealed), same scope/state revealed or unrevealed/recordId/evidenceRef/observedAt UTC ISO minute Z, and explicit chronology:
- sealEvidenceId and sealAt must exactly match declared code seal evidence and UTC instant.
- blindEntryEvidenceId independently unique and blindEntryAt explicit UTC minute.
- roundCloseAt independently recorded UTC minute equals declared round close.
- revealAt and revealEvidenceId explicit UTC minute and unique evidence when revealed; both null when unrevealed.
- Effective scope ≤ seal ≤ blind entry ≤ round close ≤ reveal ≤ observation ≤ cutoff; same instant permitted. Unrevealed requires valid closed round by observation/cutoff and explicit state evidence; no reveal timestamp, alias or evidence. Blank does not imply unrevealed. Evidence labels for seal, blind entry, reveal and state distinct. One-to-one code/sample within round; different-round reuse permitted; invalid, stale, conflicting or unlinked held. No actual reveal or sensory method.

## Independent expected synthetic result
ROUND-A CODE-1 matched with seal then blind entry then close/reveal at same instant; CODE-2 expressly unrevealed with full seal/entry/close and null reveal fields. ROUND-B CODE-1 reuses same synthetic sample in another round and matches. CODE-2 missing admin held, CODE-3 missing. 2/5 matched=40%. Adverse regression tests hold exact code/sample when reveal is pre-close, seal after blind entry, seal/blind evidence absent or explicit unrevealed has contradictory reveal fields; prior one-to-one identity rule would match an exact code/sample despite failed chronology.

Review results, reason, unclassified records, and reviewRequired. Known logical keys remain in the denominator when administrative ID missing; unknown required identities make coverage undefined. Unclassified records separate from valid assessed values. A match is narrow supplied-record evidence, not independent authenticity or real-world approval. No external actions.

## Limits
Metadata-only; no actual manuscript, titles, text, author/customer/presenter identities, copyrighted rubric or artwork, actual event judging/eligibility, submission, communication or publication, actual tasting/sample reveal, brew techniques, sensory recommendations, health/safety advice, standardized quality claims, payments or external access.

## Verification
Offline tests included in parent test-workflows.cjs. Run node --test test-workflows.cjs from category root. Actual native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
