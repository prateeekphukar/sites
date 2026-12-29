---
kit_id: "podcast-chapter-marker-version-audit-room"
template_type: "podcast-platform-release-field-reconcile-worksheet"
status: draft
review_date:
tags:
  - template/podcast-chapter-marker-version-audit-room
---
# Podcast Platform Release Field Reconcile Worksheet

> [!info] Compare abstract release metadata and explicit recorded state by required platform alias.

## Review context
- Review alias:
- Explicit scope / cutoff and timezone:
- Reviewer role:
- Source limitations:

## Working table
### Expected Platforms
| requirement_id | platform | revision | title_alias | duration_ms | episode_number | artwork_alias | desired_state | requirement_ref |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | |

### Platform Observations
| observation_id | platform | revision | title_alias | duration_ms | episode_number | artwork_alias | recorded_state | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | |

### Results
| key | state | mismatched_fields | evidence_refs |
|---|---|---|---|
| | | | |

## Verification gate
- [ ] 1. Only synthetic episode revision, platform/title/artwork aliases and recorded numeric metadata. No actual audio, transcripts, publication, login/upload, analytics, or platform compliance claim. Exact platform/revision required key; unique admin/ref, duration positive integer ms, episode number explicit nonnegative integer, title/artwork explicit aliases.
- [ ] 2. Desired state one of scheduled, published, not_published; actual state same set (explicit not_published is documented, not missing), unknown/null held. Missing admin with known required key stays denominator; partial absent logical key separately, blank ignored. Duplicate key/ID/ref holds.
- [ ] 3. Observations exact platform/revision, unique ID and reference, record type observation, all explicit metadata. Wrong version, duplicate/reused evidence, unknown type or missing fields held; unmatched extra separate. Never infer publication or fetch account.
- [ ] 4. Compare exact title_alias, duration_ms, episode_number, artwork_alias, release_state (desired_state vs recorded_state). Report mismatched field names (no actual metadata reconstructions), match if all equal. Assessed includes matches/differences; held/missing excluded from numerator but included known denominator. No actual publishing or state guarantee.

**Unknowns / next evidence required:**
- 

## Linked notes
- [[Templates/Reconciliation Review|Reconciliation Review]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Home]]
