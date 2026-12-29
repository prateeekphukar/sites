# Fictional normalized score exclusion audit

**Manual only • Synthetic starter • Inactive**

Compare explicit fictional exclusion rule against raw synthetic fractions using exact normalized rational comparison; no grades, student records or policy recommendation.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance import workflow.json via editor workflow menu; keep inactive. Verify Manual Trigger v1 → Synthetic fixture Code v2 JavaScript Run Once for All Items → Review Code v2 same mode.
2. Execute only the supplied synthetic fixture and compare output against expected result below. No credentials, API, actual gradebook, event, enrollment, scheduling, messaging or decision nodes.
3. If import fails, manually recreate the three built-in nodes and paste the two jsCode strings. Native import/runtime not verified.
4. Adapt only with authorized fictional metadata. One JSON envelope; bounded arrays (10,000 each); identifiers exact trimmed nonblank aliases up to 80 chars. Cutoff and scope.effectiveAt are explicit ISO minute timestamps offset/Z, effectiveAt ≤ cutoff. Evidence observation time within these inclusive bounds. Points whole and percentages integer basis points; exact fractions, no policy inference.

## Configuration
scope groupAlias/ruleRevision/version/scopeRef/effectiveAt; declaredRules exactly one ruleRowId/policyEvidence/same scope/rule DROP_ONE_LOWEST_NORMALIZED/inventoryComplete true/requiredRecordCount 2..10000; scoreRecords assessmentAlias/recordId/same scope/earned integer0..max/maximum positive integer≤100000/priority unique positive integer/protected boolean/evidenceRef/observedAt; exclusionRecords exactly one exclusionRecordId/same scope/excludedAssessmentAlias/evidenceRef/observedAt. Sort eligible only by exact cross-products, lower priority number breaks exact tie. Drop one numerator and denominator; at least one droppable and one retained.

## Independent expected synthetic result and counterexample
3/5=60% vs 40/100=40%; raw score rule would pick 3, normalized selects B(40/100). Before43/105, after3/5, independently recorded B matches. Protect B and the selection changes; same rounded percentages do not determine exact ratio tie.

Review reason, route and reviewRequired. Known required count retained when administrative evidence missing; malformed/invalid/duplicate/missing held. Undefined denominator null, explicit zero not blank. A match proves only supplied fictional arithmetic, not actual academic facts or recommendations.

## Limits
Synthetic practice metadata only. No real students, names, grades, school records, coursework answers, real assessment decisions, rankings, predictions, institutional policies, recommendation, eligibility, enrollment, communications or external action. Rules are explicitly supplied invented examples and do not represent any actual institution.

## Verification
Offline tests included in parent test-workflows.cjs, including explicit weaker-rule comparator counterexamples (not verbatim historical code). Run node --test test-workflows.cjs from category root. Actual native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
