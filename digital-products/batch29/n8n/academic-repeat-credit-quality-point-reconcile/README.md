# Fictional repeat credit quality point reconcile

**Manual only • Synthetic starter • Inactive**

Keep raw attempted credits, independently included quality arithmetic and independently claimed earned-credit cap separate for invented repeated records. No official GPA, eligibility, grade decisions or academic recommendations.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance import workflow.json via editor workflow menu; keep inactive. Verify Manual Trigger v1 → Synthetic fixture Code v2 JavaScript Run Once for All Items → Review Code v2 same mode.
2. Execute only the supplied synthetic fixture and compare output against expected result below. No credentials, API, actual gradebook, event, enrollment, scheduling, messaging or decision nodes.
3. If import fails, manually recreate the three built-in nodes and paste the two jsCode strings. Native import/runtime not verified.
4. Adapt only with authorized fictional metadata. One JSON envelope; bounded arrays (10,000 each); identifiers exact trimmed nonblank aliases up to 80 chars. Cutoff and scope.effectiveAt are explicit ISO minute timestamps offset/Z, effectiveAt ≤ cutoff. Evidence observation time within these inclusive bounds. Points whole and percentages integer basis points; exact fractions, no policy inference.

## Configuration
scope repeatGroupAlias/ruleRevision/qualityScaleAlias/version/scopeRef/effectiveAt; declaredGroups groupRowId/capEvidence/same scope/earnedCreditCap integer0..100000/maximumQualityUnits integer1..10000/inventoryComplete true/requiredAttemptCount; attemptRecords attemptAlias/courseAlias unique/recordId/same scope/credits whole0..100/state completed/withdrawn/includeQuality YES/NO/earnedCredit YES/NO/qualityUnits whole0..declared max mandatory when included, nullable if excluded, null if withdrawn/qualityReceipt and earnedReceipt separate unique across all/observedAt. Withdrawn must both flags NO; no inferred threshold. Sum raw attempted, quality numerator=sum included credits×quality units, denominator included credits, and claimed earned independently. Excess above authorized cap held, verified earned null, never clip.

## Independent expected synthetic result and counterexample
Two completed 3-credit attempts with quality units2 and4 both included: raw attempted6, quality numerator18/denominator6. Both claiming earned gives6 vs cap3 excess3 held. One earned flag NO yields verified3, quality denominator stays6. No automatic attempt replacement.

Review reason, route and reviewRequired. Known required count retained when administrative evidence missing; malformed/invalid/duplicate/missing held. Undefined denominator null, explicit zero not blank. A match proves only supplied fictional arithmetic, not actual academic facts or recommendations.

## Limits
Synthetic practice metadata only. No real students, names, grades, school records, coursework answers, real assessment decisions, rankings, predictions, institutional policies, recommendation, eligibility, enrollment, communications or external action. Rules are explicitly supplied invented examples and do not represent any actual institution.

## Verification
Offline tests included in parent test-workflows.cjs, including explicit weaker-rule comparator counterexamples (not verbatim historical code). Run node --test test-workflows.cjs from category root. Actual native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
