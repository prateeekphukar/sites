# Fictional status conditioned point population

**Manual only • Synthetic starter • Inactive**

Separate explicit fictional score record populations and pending maxima for arithmetic range only; no actual grades or policies.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance import workflow.json via editor workflow menu; keep inactive. Verify Manual Trigger v1 → Synthetic fixture Code v2 JavaScript Run Once for All Items → Review Code v2 same mode.
2. Execute only the supplied synthetic fixture and compare output against expected result below. No credentials, API, actual gradebook, event, enrollment, scheduling, messaging or decision nodes.
3. If import fails, manually recreate the three built-in nodes and paste the two jsCode strings. Native import/runtime not verified.
4. Adapt only with authorized fictional metadata. One JSON envelope; bounded arrays (10,000 each); identifiers exact trimmed nonblank aliases up to 80 chars. Cutoff and scope.effectiveAt are explicit ISO minute timestamps offset/Z, effectiveAt ≤ cutoff. Evidence observation time within these inclusive bounds. Points whole and percentages integer basis points; exact fractions, no policy inference.

## Configuration
scope groupAlias/ruleRevision/version/scopeRef/effectiveAt; declaredInventories inventoryRowId/inventoryRef/same scope/inventoryComplete true/requiredRecordCount; assessmentRecords assessmentAlias/recordId/same scope/maximum positive≤100000/state GRADED,MISSING_ZERO,EXCUSED,NOT_GRADED/earned whole0..max for graded, exact0 for missing_zero, null for excused/not graded/statusReceipt/observedAt. Current numerator/denominator graded+missing_zero only; excused excluded, pending max only hypothetical final denominator. Undefined denominator null; any malformed/missing/duplicate evidence holds all totals.

## Independent expected synthetic result and counterexample
8/10 graded, 0/10 missing-zero, 10 excused and10 pending gives current8/20, pending10, excused10, final attainable8/30..18/30. Change missing-zero to excused with blank score: current8/10 and final denominator20. Raw recorded zero does not imply missing/absence.

Review reason, route and reviewRequired. Known required count retained when administrative evidence missing; malformed/invalid/duplicate/missing held. Undefined denominator null, explicit zero not blank. A match proves only supplied fictional arithmetic, not actual academic facts or recommendations.

## Limits
Synthetic practice metadata only. No real students, names, grades, school records, coursework answers, real assessment decisions, rankings, predictions, institutional policies, recommendation, eligibility, enrollment, communications or external action. Rules are explicitly supplied invented examples and do not represent any actual institution.

## Verification
Offline tests included in parent test-workflows.cjs, including explicit weaker-rule comparator counterexamples (not verbatim historical code). Run node --test test-workflows.cjs from category root. Actual native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
