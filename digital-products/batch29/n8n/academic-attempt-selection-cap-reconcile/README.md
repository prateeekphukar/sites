# Fictional attempt selection cap reconcile

**Manual only • Synthetic starter • Inactive**

Compare supplied fictional attempt rule and cap against independent recorded selection. No school policy, grades or retake advice.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance import workflow.json via editor workflow menu; keep inactive. Verify Manual Trigger v1 → Synthetic fixture Code v2 JavaScript Run Once for All Items → Review Code v2 same mode.
2. Execute only the supplied synthetic fixture and compare output against expected result below. No credentials, API, actual gradebook, event, enrollment, scheduling, messaging or decision nodes.
3. If import fails, manually recreate the three built-in nodes and paste the two jsCode strings. Native import/runtime not verified.
4. Adapt only with authorized fictional metadata. One JSON envelope; bounded arrays (10,000 each); identifiers exact trimmed nonblank aliases up to 80 chars. Cutoff and scope.effectiveAt are explicit ISO minute timestamps offset/Z, effectiveAt ≤ cutoff. Evidence observation time within these inclusive bounds. Points whole and percentages integer basis points; exact fractions, no policy inference.

## Configuration
scope assessmentAlias/assessmentRevision/ruleRevision/version/scopeRef/effectiveAt; declaredRules ruleRowId/policyEvidence/same scope/rule LATEST_GRADED or HIGHEST_NORMALIZED/capBps0..10000/inventoryComplete true/requiredAttemptCount; attemptRecords attemptAlias/recordId/same scope/sequence unique positive integer/state GRADED or PENDING/earned whole0..max/maximum positive≤100000 for graded, both null for pending/evidenceRef/observedAt; selectionRecords exactly one selectionRecordId/same scope/selectedAttemptAlias/cappedBps/evidenceRef/observedAt. Highest exact rational cross-products; exact tie latest sequence; latest graded ignores pending. Floor to whole bps only after selection; cap=min(capBps,raw floor).

## Independent expected synthetic result and counterexample
OLD80/100 vs NEW7/10, pending later not selected. Highest normalized chooses OLD, raw8000, cap7500. Latest graded chooses NEW raw/cap7000. Even same cap value cannot validate wrong selected alias.

Review reason, route and reviewRequired. Known required count retained when administrative evidence missing; malformed/invalid/duplicate/missing held. Undefined denominator null, explicit zero not blank. A match proves only supplied fictional arithmetic, not actual academic facts or recommendations.

## Limits
Synthetic practice metadata only. No real students, names, grades, school records, coursework answers, real assessment decisions, rankings, predictions, institutional policies, recommendation, eligibility, enrollment, communications or external action. Rules are explicitly supplied invented examples and do not represent any actual institution.

## Verification
Offline tests included in parent test-workflows.cjs, including explicit weaker-rule comparator counterexamples (not verbatim historical code). Run node --test test-workflows.cjs from category root. Actual native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
