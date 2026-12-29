# Batch 08 · Appointment evidence specialist agents

Six independent portable specifications. Each includes a manifest, original accessible labeled diagram, SYSTEM prompt, strict Draft 2020-12 input/output schemas, synthetic input/expected structured output, two malformed input and two malformed output examples, four behavioral cases and evaluation rubric. No model or connector configured; no bookings, contact, calendar or payments.

- [Appointment Attendance Outcome Auditor](appointment-attendance-outcome-audit/SYSTEM.md) — Summarize unique supplied past appointment records using completed versus recorded no-show outcomes only; keep cancellations, future, unknown and duplicate IDs separate.
- [Cancelled Slot Waitlist Matcher](cancelled-slot-waitlist-match/SYSTEM.md) — Assess whether explicit opted-in waitlist criteria fit a supplied cancelled and available slot record, without sending or booking.
- [Appointment Buffer Conflict Checker](appointment-buffer-conflict-check/SYSTEM.md) — Check explicit supplied resource/provider intervals for setup/cleanup buffer overlaps; do not represent as live availability.
- [Appointment Reschedule State Reconciler](appointment-reschedule-state-reconcile/SYSTEM.md) — Review supplied old/new ID and version link, confirmation status and current recorded state for one active appointment; hold inconsistencies.
- [Service Session Credit Reconciler](service-session-credit-reconcile/SYSTEM.md) — Reconcile supplied service-session allowance units against unique completed evidence, with pending/voided separate and overage held, without money or payment actions.
- [Appointment Confirmation Evidence Gate](appointment-confirmation-evidence-gate/SYSTEM.md) — Check whether explicit confirmation evidence matches a supplied current slot/version and allowed channel; no actual confirmation or sends.

Use only an authorized read-only runtime. Validate fixtures before running model tests in a controlled sandbox. Actual behavior is not established by structural checks. No protected third-party templates or assets copied.
