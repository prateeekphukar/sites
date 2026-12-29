# Fictional remaining point target feasibility

**Manual only • Synthetic starter • Inactive**

Compute hypothetical attainable point range and exact target threshold from supplied fictional maxima. No predictions, actual student advice or grades.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance import workflow.json via editor workflow menu; keep inactive. Verify Manual Trigger v1 → Synthetic fixture Code v2 JavaScript Run Once for All Items → Review Code v2 same mode.
2. Execute only the supplied synthetic fixture and compare output against expected result below. No credentials, API, actual gradebook, event, enrollment, scheduling, messaging or decision nodes.
3. If import fails, manually recreate the three built-in nodes and paste the two jsCode strings. Native import/runtime not verified.
4. Adapt only with authorized fictional metadata. One JSON envelope; bounded arrays (10,000 each); identifiers exact trimmed nonblank aliases up to 80 chars. Cutoff and scope.effectiveAt are explicit ISO minute timestamps offset/Z, effectiveAt ≤ cutoff. Evidence observation time within these inclusive bounds. Points whole and percentages integer basis points; exact fractions, no policy inference.

## Configuration
scope scenarioAlias/ruleRevision/version/scopeRef/effectiveAt; scenarios exactly one scenarioRowId/same scope/currentEarned/currentPossible/remainingMaximum whole0..100000, earned≤possible/targetBps integer0..10000/pointEvidence,remainingEvidence,targetEvidence distinct/observedAt/inventoryComplete true. Final denominator positive; ceil(targetBps×finalPossible/10000), minimum additional max(0,threshold−currentEarned); compare remaining max; no remaining explicitly separate. Report exact attainable numerator/denominator fractions, not rounded forecasts.

## Independent expected synthetic result and counterexample
Current73/100 and remaining max20, target8000 bps: final max denominator120, threshold96, additional23>20 impossible. Attainable min73/120 max93/120. Changing hypothetical target to7750 yields exact threshold93, 20 exactly feasible; current average alone misleading.

Review reason, route and reviewRequired. Known required count retained when administrative evidence missing; malformed/invalid/duplicate/missing held. Undefined denominator null, explicit zero not blank. A match proves only supplied fictional arithmetic, not actual academic facts or recommendations.

## Limits
Synthetic practice metadata only. No real students, names, grades, school records, coursework answers, real assessment decisions, rankings, predictions, institutional policies, recommendation, eligibility, enrollment, communications or external action. Rules are explicitly supplied invented examples and do not represent any actual institution.

## Verification
Offline tests included in parent test-workflows.cjs, including explicit weaker-rule comparator counterexamples (not verbatim historical code). Run node --test test-workflows.cjs from category root. Actual native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
