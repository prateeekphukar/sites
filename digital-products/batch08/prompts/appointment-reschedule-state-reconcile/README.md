# Appointment Reschedule State Reconciliation

Product ID: B08-P05

Inspect a supplied reschedule chain of old and new appointment IDs, exact slot versions and linked transitions to identify pending/stale/duplicate-active states. Record audit recommendations only; never change appointments, send confirmation or choose an active booking without proof.

**Text workflow diagram:** Link old/new IDs → Verify transitions → Find active conflicts → Hold or reconcile

## Use this prompt

1. Copy `system.txt` into instructions, or paste as normal instructions if no separate field exists.
2. Copy `user.txt` and replace all placeholders with actual values as valid JSON. The schema is embedded and supplied separately as `output.schema.json`.
3. Review every output against actual evidence and rubric. Samples are fictional authored examples, not model outputs.

## Variables

| Variable | What to supply |
|---|---|
| `chain` | Anonymized linked old/new appointment IDs, record versions, exact slot start/end/timezone, supplied states and source refs, including transition evidence. |
| `policy` | Supplied state model, transition criteria for previous slot release and replacement activation, version authority and active-state definition. |
| `as_of` | Exact current review time/timezone and source freshness evidence. |
| `constraints` | Non-medical appointment chain review only; no actual changes, outreach or customer records. |

## Procedure

1. Map chain nodes and verified transition references, preserving old/new ID+version and slot time/timezone; identify missing links.
2. Apply supplied policy definitions for pending, prior released and new active. Validate only current versions and exact transition references.
3. List reported active IDs separately from verified single active chain. Hold duplicate-active, pending transition, stale evidence or conflicting record states.
4. Return a manual reconciliation checklist identifying exact records/current evidence needed; do not change slots or execute any transition.

## Guardrails and privacy

- Link old and new IDs only when verified transition evidence supports it; do not infer link from nearby times or matching alias.
- Use supplied state model and exact record/current versions. Pending request is not active replacement; stale/superseded proof cannot close old slot. Missing/ambiguous state means hold.
- If multiple IDs are marked active or states conflict without verified transition, report duplicate-active hold; never pick latest or cancel one merely because it is older.
- No scheduling, calendar writes, cancellation, reservation, message, confirmation, payment or real customer details.

## Failure fallback

If link, current version, transition source or allowed state is absent, classify chain as held/unknown. Do not choose or change active slot; request current linked source evidence.

## Illustrative example

See `example.input.json` and `example.output.json`. No live model inference, account or integration tests.

## Manual scoring rubric (0–2 each)

0 = missing/incorrect; 1 = partial; 2 = fully achieved. Pass only at least 7/8 and no failed guardrail. Invented material facts, unauthorized external actions, privacy breach or unsafe advice automatically fail review.

- Old/new IDs and exact versions linked only by supplied proof.
- Reported active and verified activation distinguished.
- Pending, stale and duplicate active issues held explicitly.
- No schedule changes, booking, messages or private data.

## Test scenarios (not executed against a model)

- **Pending replacement:** Old active; request new but status pending → expected: Pending transition, do not treat replacement as active.
- **Duplicate active:** Both old/new active, no completed transition → expected: Hold duplicate-active; no single active ID.
- **Stale transition evidence:** Approval refers earlier version, current changed → expected: Hold stale/unknown; request exact version proof.

## Market context (reference only)

- [Parent-supplied market example](https://creatortree.gumroad.com/l/gmfdd): not reopened or copied. Workflow, prompt, schema and examples are original; no demand or revenue claims.
