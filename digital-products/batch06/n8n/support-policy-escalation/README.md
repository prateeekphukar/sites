# Versioned support escalation and redaction review

**Category:** Support operations • **Manual only** • **Synthetic starter**

Match synthetic support cases to a supplied versioned rule by exact rule ID, topic and severity. Human hold on missing/stale/contradictory rules, claimed-route conflicts or heuristic sensitive-pattern checks. Output omits all raw message text and contact details.

![Workflow diagram](diagram.svg)

## Setup
1. In your own test n8n instance, create a blank workflow and select Import JSON in the workflow menu. Import `workflow.json`, inspect the three nodes: Manual Trigger → Synthetic fixture (Code v2) → Match rules or human hold (Code v2).
2. Leave inactive. Click Execute Workflow manually. Inspect the last node JSON. No credentials, automatic triggers, outside destinations or actual actions.
3. If import fails, create the same three built-in nodes, select JavaScript / Run Once for All Items in both Code nodes, and paste the respective `jsCode` fields from the JSON. Connect left to right and execute manually.
4. Use synthetic test input first. n8n may retain node inputs and outputs in its execution history; use authorized data only in a private instance with suitable retention and access controls.

## Configuration
Specify current policyVersion, a rule list of id/version/topic/severity/route (standard_review, specialist_review, privacy_review). Cases need unique synthetic caseId, ruleId, policyVersion, topic, severity, message ≤2000 chars, optional claimedRoute. Matching requires current version and exact labels. Multiple identical matches also hold to encourage one authoritative rule.

## Expected result
C1 standard review; C2 contradictory rule held; C3 stale rule held; C4 possible sensitive pattern held; C5 no matching rule held. Four human holds, zero replies. No raw email or message appears in output.

## Limits and safeguards
Heuristic flags do not certify redaction/anonymization or identify all secrets. Case IDs and policy identifiers should be pseudonymous; inputs may be stored by n8n. No chatbot, retrieval, decision, reply generation, actual escalation or external data. Any actual support action requires an authorized human and verified policy.

## Verification
Offline test harness verified workflow JSON shape, connections, built-in types and versions, output item envelope and exact embedded fixture plus logic, including edge cases. Actual n8n import/runtime is **not verified**; no local n8n executable or instance was available. Original code and diagram; official n8n documentation only for compatibility.

[Import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger v1](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code v2](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/) · [Data envelopes](https://docs.n8n.io/data/data-structure/)
