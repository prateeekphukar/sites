---
kit_id: "backup-snapshot-window-evidence-audit-room"
template_type: "backup-restore-sample-verification-coverage-worksheet"
status: draft
review_date:
tags:
  - template/backup-snapshot-window-evidence-audit-room
---
# Backup Restore Sample Verification Coverage Worksheet

> [!info] Compare supplied synthetic restore sample count and verification label records without opening or hashing files.

## Review context
- Review alias:
- Explicit scope / cutoff and timezone:
- Reviewer role:
- Source limitations:

## Working table
### Required Samples
| requirement_id | object_alias | run_revision | snapshot_alias | expected_bytes | expected_label | requirement_ref |
|---|---|---|---|---|---|---|
| | | | | | | |

### Sample Observations
| observation_id | object_alias | run_revision | snapshot_alias | state | observed_bytes | observed_label | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | |

### Results
| key | state | observed_bytes | mismatched_fields | evidence_refs |
|---|---|---|---|---|
| | | | | |

## Verification gate
- [ ] 1. Synthetic run/revision/snapshot/object aliases, explicit nonnegative whole expected byte count and abstract verification label (not real digest, secret, path or file). No actual files/system scans/backup/restore/hash computation, credentials, recovery guidance, recoverability/security claims.
- [ ] 2. Exact object/run_revision/snapshot key, unique requirement admin/ref; known missing admin retained held denominator, partial missing logical alias separate, all-null ignored. Duplicate key/admin/ref held. Explicit expected zero bytes valid.
- [ ] 3. Independently supplied observation type observation, exact key, unique admin/evidence, explicit retrieved/not_retrieved. Retrieved requires observed nonnegative whole bytes and abstract verification label; zero valid, missing held. Not_retrieved requires both fields null explicitly; not inferred from absence. Duplicate/reused evidence, wrong scope/stale revision, unknown type/state, missing fields held; unexpected/unlinked separate.
- [ ] 4. For retrieved exact compare bytes and label; matched or field_difference with field names, not_retrieved_recorded separate assessed not matched. Missing observation held/missing. Known denominator includes held; report coverage of supplied records only, no actual file verification or recoverability/security assurance.

**Unknowns / next evidence required:**
- 

## Linked notes
- [[Templates/Reconciliation Review|Reconciliation Review]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Home]]
