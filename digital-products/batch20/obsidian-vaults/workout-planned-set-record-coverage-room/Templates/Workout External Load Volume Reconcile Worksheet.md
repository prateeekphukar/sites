---
kit_id: "workout-planned-set-record-coverage-room"
template_type: "workout-external-load-volume-reconcile-worksheet"
status: draft
review_date:
tags:
  - template/workout-planned-set-record-coverage-room
---
# Workout External Load Volume Reconcile Worksheet

> [!info] Reconcile synthetic external load×whole repetitions in one declared unit against explicit reported total.

## Review context
- Review alias:
- Explicit scope / cutoff and timezone:
- Reviewer role:
- Source limitations:

## Working table
### Reported Totals
| total_id | exercise | equipment | revision | mass_unit | reported_total | total_ref |
|---|---|---|---|---|---|---|
| | | | | | | |

### Expected Sets
| requirement_id | exercise | equipment | revision | mass_unit | set_key | requirement_ref |
|---|---|---|---|---|---|---|
| | | | | | | |

### Set Observations
| observation_id | exercise | equipment | revision | mass_unit | set_key | load | reps | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | |

### Results
| key | state | required_set_count | verified_set_count | reported_total | calculated_total | difference | evidence_refs |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

## Verification gate
- [ ] 1. Synthetic session/exercise/equipment/revision/mass unit aliases only, explicit kg xor lb. No actual person/body mass records, health/injury, fitness assessment, progression/target advice, estimated max or unit conversion. Nonnegative finite external load, whole nonnegative reps, nonnegative explicit reported total. Zero load valid recorded, never body mass inference.
- [ ] 2. Unique declared total context key exercise/equipment/revision/unit, admin/ref; exact expected set logical key context+set_key, unique expectation admin/ref. Known expected set missing admin stays required denominator and holds context; absent logical component partial separate, wholly null ignored. Duplicate context/required keys/IDs/refs held; empty required set not complete.
- [ ] 3. Unique set observation admin/ref, type observation and exact complete key, explicit load/reps. Unknown type, duplicate/reused evidence, wrong unit/revision/equipment, missing amount, extra/missing expected set held. Unidentified partial if context unclear; if exact context known and extra unclassified set, hold that context, no extrapolation. No pooling units.
- [ ] 4. Complete exact unique required set only: calculated sum of external load×reps, difference calculated−reported (same unit×reps), match iff zero. Held aggregate fields null, declared reported total preserved if explicit. Known context denominator includes holds, set counts retain missing admin. No personal assessment or fitness advice.

**Unknowns / next evidence required:**
- 

## Linked notes
- [[Templates/Reconciliation Review|Reconciliation Review]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Home]]
