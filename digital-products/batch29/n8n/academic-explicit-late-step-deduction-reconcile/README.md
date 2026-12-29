# Fictional late step deduction reconcile

**Manual only • Synthetic starter • Inactive**

Reconcile supplied fictional minute/step deduction arithmetic with protective floor and no-increase cap. No actual deadlines, grade deductions or rules.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance import workflow.json via editor workflow menu; keep inactive. Verify Manual Trigger v1 → Synthetic fixture Code v2 JavaScript Run Once for All Items → Review Code v2 same mode.
2. Execute only the supplied synthetic fixture and compare output against expected result below. No credentials, API, actual gradebook, event, enrollment, scheduling, messaging or decision nodes.
3. If import fails, manually recreate the three built-in nodes and paste the two jsCode strings. Native import/runtime not verified.
4. Adapt only with authorized fictional metadata. One JSON envelope; bounded arrays (10,000 each); identifiers exact trimmed nonblank aliases up to 80 chars. Cutoff and scope.effectiveAt are explicit ISO minute timestamps offset/Z, effectiveAt ≤ cutoff. Evidence observation time within these inclusive bounds. Points whole and percentages integer basis points; exact fractions, no policy inference.

## Configuration
scope assessmentAlias/ruleRevision/scoreRevision/version/scopeRef/effectiveAt; declaredScores scoreRowId/policyEvidence/scoreEvidence distinct/same scope/dueMinute/submittedMinute/graceMinutes whole0..100000/stepMinutes positive≤100000/deductionPerStep nonnegative≤100000/maximum positive≤100000/originalEarned and protectiveFloor whole≤maximum/observedAt; adjustedRecords exactly one recordId/evidenceRef distinct from declared evidence/same scope/adjustedPoints whole0..maximum/observedAt at/after source. delay=max(0,submitted−due), postGrace=max(0,delay−grace), steps=ceil(postGrace/step), nominal=steps×deduction; adjusted=min(original,max(floor,original−nominal)), never increase original.

## Independent expected synthetic result and counterexample
Due100 submitted111 grace10 gives delay11, postGrace1, one step, nominal2, original8 floor5 → adjusted6, actual deduction2. Submitted110 yields8. Original3 below floor5 must remain3, not increased to5. Binary late flag cannot derive step count.

Review reason, route and reviewRequired. Known required count retained when administrative evidence missing; malformed/invalid/duplicate/missing held. Undefined denominator null, explicit zero not blank. A match proves only supplied fictional arithmetic, not actual academic facts or recommendations.

## Limits
Synthetic practice metadata only. No real students, names, grades, school records, coursework answers, real assessment decisions, rankings, predictions, institutional policies, recommendation, eligibility, enrollment, communications or external action. Rules are explicitly supplied invented examples and do not represent any actual institution.

## Verification
Offline tests included in parent test-workflows.cjs, including explicit weaker-rule comparator counterexamples (not verbatim historical code). Run node --test test-workflows.cjs from category root. Actual native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
