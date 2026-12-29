# Peedeefff batch08: appointment and session operations

Six original deterministic local JavaScript utilities. Node.js 18+, no dependencies, no network. Run a sample with `node run.mjs <kit-id> <kit-id>/sample.json`. Run tests using `node --test test.mjs`. Each kit contains a synthetic sample, actual expected CLI output, input/limits guide and original editable SVG workflow diagram. These are local records checks, never actual booking or payment decisions.

- [Attendance Outcome Audit](appointment-attendance-outcome-audit/README.md): Group unique supplied records into completed, no-show, cancelled, future or ongoing, and unknown; total scheduled minutes.
- [Cancelled Slot Waitlist Match](cancelled-slot-waitlist-match/README.md): Review a future cancelled slot against current explicit opt-in, service, provider, duration, and availability windows.
- [Appointment Buffer Conflict Check](appointment-buffer-conflict-check/README.md): Expand appointments by setup and cleanup, compare shared provider or resource IDs and report overlapping time.
- [Reschedule State Reconcile](appointment-reschedule-state-reconcile/README.md): Check a contiguous supplied booking version chain rooted at 1 with each replacement pointing to prior exact slot ID and exactly one active current record.
- [Session Credit Reconcile](service-session-credit-reconcile/README.md): Calculate supplied allowance minus whole units from unique completed records; pending, voided and overage hold.
- [Confirmation Evidence Gate](appointment-confirmation-evidence-gate/README.md): Check exactly one current slot/version confirmation reference, supplied allowed reminder channel, and future appointment.
