# Cancelled slot and opted-in waitlist review

**Category:** Service operations • **Manual only** • **Synthetic starter**

Identify possible match windows between explicitly cancelled future slots and valid opted-in waitlist rows, with exact service/provider match and duration fit. Returns candidate intervals, not a schedule or outreach.

![Workflow diagram](diagram.svg)

## Setup
1. Open a private test n8n instance, create a blank workflow and import `workflow.json` through the editor. Confirm Manual Trigger → Synthetic fixture (Code v2) → Match opted-in candidates (Code v2).
2. Keep inactive. Inspect both Code nodes and run manually on fixtures. Review the terminal node JSON. No credentials, destinations, external trigger or account action.
3. Fallback: if import fails, recreate those three nodes, set both Code nodes to JavaScript / Run Once for All Items, copy the respective `jsCode` strings from JSON into their editors, and connect left to right.
4. Execution input/output may be retained. Start with synthetic pseudonymous IDs; consider real data only in an authorized private instance with appropriate retention and access controls.

## Configuration
Provide `asOf`, up to 500 slots each unique slotId, status cancelled, exact service/provider labels, start/end; potentially 10,000 waitlist rows with waitId, Boolean optIn, service/provider, earliest/latest, durationMinutes 1–10,080. All dates must use timezone-stamped minute intervals; end exclusive. Candidates use earliest feasible start within both windows. Candidate output limited to 10,000 pairs per run; narrow fixture if exceeded. 

## Expected fixture result
S1 matches only W1 at 10:20–10:50 UTC. S2 active held; W2 lacks opt-in, W3 wrong provider, W4 insufficient time. Zero bookings or messages.

## Limits
A true fixture opt-in is an unverified supplied flag, not actual consent to contact. Candidate lists across slots may overlap or include same person, without reservation or allocation. No live availability, candidate prioritization, messages, calendar connection or booking.

## Verification
Offline Node VM checked JSON node and connection shape, types/versions, data envelopes and exact embedded fixture and logic including negative cases. Actual n8n import/runtime **not verified** (n8n executable not available). Original workflow logic and diagram.

[Workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger v1](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code v2](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/) · [Data structure](https://docs.n8n.io/data/data-structure/)
