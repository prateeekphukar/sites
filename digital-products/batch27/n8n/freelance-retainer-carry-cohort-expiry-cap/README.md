# Freelance retainer carry cohort expiry cap

**Manual only • Synthetic starter • Inactive**

Simulate user-declared fictional carry cohort expiry, cap and consumption order. No actual contracts, rates, policies or advice.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance import workflow.json via editor workflow menu; keep inactive. Verify Manual Trigger v1 → Synthetic fixture Code v2 JavaScript Run Once for All Items → Review Code v2 same mode.
2. Execute only the supplied synthetic fixture and compare output against expected result below. No credentials, API, external request, data capture, file action, scheduling, messaging, payroll, invoice, contract or payment nodes.
3. If import fails, manually recreate the three built-in nodes and paste the two jsCode strings. Native import/runtime not verified.
4. Adapt only with authorized synthetic metadata. One JSON envelope; bounded arrays (10,000 each); identifiers exact trimmed nonblank aliases up to 80 chars. Cutoff and scope.effectiveAt are explicit ISO minute timestamps offset/Z, effectiveAt ≤ cutoff. Evidence observation time within these inclusive bounds. Synthetic minute offsets are not actual local dates or timezone/DST calculations.

## Configuration
scope scenarioAlias/periodAlias/policyRevision/version/scopeRef/effectiveAt; declaredPolicies exactly one policyRowId/policyReceipt/same scope/cutoffDay integer0..3650/carryCap and freshMinutes whole0..2880/consumeOrder exact declared_priority_carry_first/cohortInventoryComplete true/requiredCohortCount; carryCohorts cohortAlias/same scope/remainder0..2880/expiryDay0..3650/priority unique positive integer/evidenceRef/observedAt; usageRecords exactly one usageRowId/usageEvidence/same scope/usedMinutes whole0..2880/observedAt. Expiry <= cutoff excluded. Sort declared priority, cap eligible carry in order, consume accepted carry in same order before fresh. Report per-cohort expiry/eligibility/cap exclusion/accepted/used/remaining, fresh used, total remaining and overage. Derived aggregate may exceed input minute limit; no FIFO inferred.

## Independent expected synthetic result and counterexample
40 expires at cutoff20, 40 valid, cap60, fresh60, used90. Eligible40, expired40, accepted40, carry used40, fresh used50, remaining10. If both cohorts unexpired, same raw balance yields accepted60 and cap excluded20; remaining30.

Review reason, route and reviewRequired. Known demanded synthetic scope retained in result even if its administrative evidence missing. Invalid or ambiguous input never implies zero or approval. A match is narrow supplied-record arithmetic, not actual authorization or a recommendation.

## Limits
Record arithmetic only; no real workers/customers, tracking capture, surveillance, payroll, labor law, tax, actual invoice/charge/contract/payment, pricing recommendations, selection of rounding or carry policy, calendar or communication. Fictional points are not monetary units. No external access or actions.

## Verification
Offline tests included in parent test-workflows.cjs, including explicit weaker-rule comparator counterexamples (not verbatim historical code). Run node --test test-workflows.cjs from category root. Actual native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
