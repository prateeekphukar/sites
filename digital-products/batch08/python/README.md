# Appointment operations: six local Python CLI kits

Python 3.10+, standard library only. Synthetic codes only. Read-only JSON reports; no customer contact, calendar changes, booking, payment, or external system. Use an exported snapshot and review manually. All timestamps explicitly timezone-aware; no interpretation of naive timestamps. Supply `--as-of` for consistent snapshots. Duplicate primary IDs are held, not counted twice. Invalid schemas exit 2. Review incomplete records before acting. The following diagrams and expected results are original.

## Appointment attendance outcome audit

`CSV export → validate keys and timestamps → review flags → deterministic JSON → human review`

Run:

```sh
python3 -B appointment_attendance_audit.py samples/attendance.csv --as-of 2026-12-29T00:00Z
```

Input schemas:
- `attendance.csv`: appointment_id, start, end, outcome

Expected sample field: `attendance_denominator` = `2`.

## Cancelled slot waitlist match

`CSV export → validate keys and timestamps → review flags → deterministic JSON → human review`

Run:

```sh
python3 -B cancelled_slot_waitlist_match.py samples/slots.csv samples/waitlist.csv --as-of 2026-12-29T00:00Z
```

Input schemas:
- `slots.csv`: slot_id, service, provider, start, end, state
- `waitlist.csv`: request_id, service, provider, available_from, available_until, duration_minutes, opt_in, consent_until

Expected sample field: `candidates` = `{"S1":["W1"]}`.

## Appointment buffer conflict review

`CSV export → validate keys and timestamps → review flags → deterministic JSON → human review`

Run:

```sh
python3 -B appointment_buffer_conflict.py samples/buffers.csv --as-of 2026-12-29T00:00Z
```

Input schemas:
- `buffers.csv`: appointment_id, provider, resource, start, end, setup_minutes, cleanup_minutes, state

Expected sample field: `conflicts` = `[{"ids":["B1","B2"],"shared":["provider"],"overlap_minutes":15}]`.

## Appointment reschedule state reconciliation

`CSV export → validate keys and timestamps → review flags → deterministic JSON → human review`

Run:

```sh
python3 -B appointment_reschedule_reconcile.py samples/reschedule.csv --as-of 2026-12-29T00:00Z
```

Input schemas:
- `reschedule.csv`: appointment_id, version, previous_version, slot_id, state

Expected sample field: `ready` = `{"R1":{"version":2,"slot_id":"S2"}}`.

## Service session credit reconciliation

`CSV export → validate keys and timestamps → review flags → deterministic JSON → human review`

Run:

```sh
python3 -B service_session_credit_reconcile.py samples/allowances.csv samples/usage.csv --as-of 2026-12-29T00:00Z
```

Input schemas:
- `allowances.csv`: plan_id, allowance
- `usage.csv`: session_id, plan_id, units, state, evidence_ref

Expected sample field: `plans` = `{"P1":{"allowance":5,"completed":2,"pending":1,"voided":1,"remaining":3,"state":"review"},"P2":{"allowance":1,"completed":2,"pending":0,"voided":0,"remaining":null,"state":"hold"}}`.

## Appointment confirmation evidence gate

`CSV export → validate keys and timestamps → review flags → deterministic JSON → human review`

Run:

```sh
python3 -B appointment_confirmation_evidence.py samples/confirm-appointments.csv samples/confirm-evidence.csv --as-of 2026-12-29T00:00Z
```

Input schemas:
- `confirm-appointments.csv`: appointment_id, version, slot_id, state, allowed_channel
- `confirm-evidence.csv`: evidence_id, appointment_id, version, slot_id, channel, status, reference

Expected sample field: `evidence_ready` = `["C1"]`.

## Review boundaries

- Attendance: denominator includes completed/no-show past appointments only; completion and no-show percentages use that same denominator and are null when it is zero; scheduled duration is not actual attendance duration or revenue. Canceled, future and unknown outcomes are separate.
- Waitlist: exact provider/service and start window, duration, affirmative opt-in valid through slot start. Candidates matching multiple slots are held; remaining candidate lists are unallocated and require human verification.
- Buffer: half-open expanded intervals, conflicts by shared provider/resource; canceled records omitted, unknown states held.
- Reschedule: contiguous versions starting at 1, explicit predecessor, historical rows superseded, sole latest active. Pending/stale/broken chains held.
- Credits: supplied allowance less distinct completed units, pending/voided separately; invalid or duplicate affected usage holds remaining, overage held. No money.
- Confirmation: all current version records must agree with exact slot, status, allowed channel and reference. Stale never proves current confirmation. Does not send a message.

Run tests: `python3 -B -m unittest -v test_utilities.py`.
