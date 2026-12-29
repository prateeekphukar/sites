# Return policy-parameter review

**Category:** Retail operations • **Manual only** • **Synthetic starter**

Evaluate synthetic return-case facts against an explicit example policy supplied in the fixture. Distinguish parameter matches from cases needing manual review, never approve or reject a claim.

![Workflow diagram](diagram.svg)

## Setup
1. In your own test n8n instance, create a blank workflow and select Import JSON in the workflow menu. Load the supplied `workflow.json`; confirm three nodes: Manual Trigger → Synthetic fixture (Code v2) → Review policy criteria (Code v2).
2. Keep inactive. Inspect each Code node and run manually (Execute Workflow). Review the final node JSON. No credentials, destinations or automatic triggers.
3. If import is rejected, create those three nodes manually, set both Code nodes to JavaScript / Run Once for All Items, and paste the matching `jsCode` fields from the JSON into their editors. Connect left to right.
4. Execution inputs/outputs may be retained by n8n. Use synthetic fixtures first; only authorized data in a properly configured private instance. Never enable automatic or real account actions from this starter.

## Configuration
Set `policy.windowDays` to a whole number 0–365; `policy.categories` and `policy.conditions` to explicit distinct allowed labels (case-sensitive); `policy.asOf` YYYY-MM-DD. Each unique `caseId` needs category, condition, purchase date, request date. Window is inclusive and measured in UTC calendar-day differences. Supply verified applicable policy yourself.

## Expected result
R1 matches exactly at day 30; R2 day 31 flags outside supplied window; R3 category not listed; R4 condition not listed; R5 dates reversed. 1 match, 4 manual reviews, zero decisions or refunds.

## Limits
This is a policy-parameter review, not consumer-law advice or automatic return determination. Defects, warranties, misdescription, jurisdictions, policy exceptions, shipping, receipts, time zones and legal entitlements are not modeled; resolve all claims through an authorized human process.

## Verification
The node type/version, JSON workflow shape, graph connections, data envelopes, and exact code with synthetic edge cases were tested in an offline Node VM harness. Actual n8n import/runtime **not verified** (n8n unavailable). No live services used. Original logic and diagram.

[Import/export guide](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger v1](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code v2](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/) · [n8n data structure](https://docs.n8n.io/data/data-structure/)
