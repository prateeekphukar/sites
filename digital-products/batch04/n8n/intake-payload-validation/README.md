# Manual intake payload validation

**Category:** Operations • **Local/synthetic starter** • **Manual only**

Practice validating the body of a potential support-intake webhook using a manual synthetic array. Review event ID uniqueness, allowed request type, basic email syntax, message length and explicit consent; report reasons without echoing message or email.

![Workflow diagram](diagram.svg)

## Setup

1. Open your own compatible n8n instance and create a blank workflow. Import the included `workflow.json` from the workflow menu (UI label varies by n8n version).
2. Confirm exactly three built-in nodes appear: Manual Trigger → Synthetic fixture (Code v2, JavaScript) → Validate simulated intake (Code v2, JavaScript).
3. Keep this flow inactive; click Execute Workflow to run the fixture after inspecting both Code nodes. Open the terminal Code node's JSON output. There are no credentials or destinations.
4. If the runtime rejects the import, create those three nodes manually in that order, set both Code nodes to Run Once for All Items, and copy the corresponding `jsCode` fields from the JSON. Re-run only on your own test instance.
5. n8n can retain workflow inputs and outputs in execution history. Keep synthetic fixtures or configure appropriate retention and permissions before introducing any authorized real data. Do not import into production automatically.

## Configuration

Edit synthetic `rows`; each object needs `eventId` (1–80 letters/numbers/dash/underscore), `type` exactly support_request, `email` basic syntax ≤254 chars, `message` 1–500 trimmed chars, and Boolean `consent` true. This is a manual fixture, not a Webhook Trigger.

## Expected default output

6 checked, 1 ready for review (the sixth), 5 held. Both repeated E1 entries, no-consent E2, wrong-type E3, and invalid E4 held. `transmitted` is false. No email/messages returned.

## Limitations

Not a real webhook endpoint, identity verification, spam detector or consent record. No authentication, signature checking, throttling, delivery, account creation or communication. Never expose this as a public webhook without a separate security review and authorization.

## Verification

The JSON structure, node IDs, types, versions, connection endpoints, and JavaScript output envelope were checked. The fixture and exact embedded business logic were executed under an offline Node.js VM harness, including invalid-input cases. n8n itself was not installed in the available environment: import and live n8n execution are **not verified**. No production data or accounts accessed. Original workflow logic; official n8n guidance was used only for compatibility.

[Workflow import and export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code node](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/) · [Data structure](https://docs.n8n.io/data/data-structure/)
