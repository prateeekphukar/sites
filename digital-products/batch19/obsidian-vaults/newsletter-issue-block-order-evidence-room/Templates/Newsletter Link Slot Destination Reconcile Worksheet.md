---
kit_id: "newsletter-issue-block-order-evidence-room"
template_type: "newsletter-link-slot-destination-reconcile-worksheet"
status: draft
review_date:
tags:
  - template/newsletter-issue-block-order-evidence-room
---
# Newsletter Link Slot Destination Reconcile Worksheet

> [!info] Compare explicitly required issue-slot destination aliases and purposes to independent recorded metadata.

## Review context
- Review alias:
- Explicit scope / cutoff and timezone:
- Reviewer role:
- Source limitations:

## Working table
### Expected Slots
| requirement_id | slot | revision | status | expected_target | purpose | requirement_ref |
|---|---|---|---|---|---|---|
| | | | | | | |

### Observed Slots
| observation_id | slot | revision | observed_target | purpose | observed_status | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

### Results
| key | state | evidence_refs |
|---|---|---|
| | | |

## Verification gate
- [ ] 1. Synthetic issue/version/slot/destination/purpose aliases only. Exact string comparison; no HTTP fetching, URL normalization, actual email/recipient data, sending/spam/tracking, credentials or compliance. Explicit expected status link or no_link; unknown status unclassified held separately, never guessed. No actual URLs required; if demonstrations use reserved .invalid/example domains only.
- [ ] 2. Exact slot/revision logical key, unique admin/ref, explicit purpose; link requires target alias, no_link requires target null explicitly with status. Known required link missing admin remains denominator; missing logical key partial separate, entirely null ignored. Duplicate expected key/admin/ref or conflicting status held; known explicit link retained once.
- [ ] 3. Independent record_type observation, exact slot/revision, unique ID/ref, explicit observed_status and purpose; link target exact alias; no_link must be explicit status and null target, not missing record. Wrong revision, duplicate/reused evidence, unknown type/status, missing fields, unexpected/unlinked observations held separately; no fuzzy match.
- [ ] 4. Required link matched only exact link status, target and purpose; mismatch remains held. Report one per known required link. No-link expected slots counted separately: verified only exact explicit no_link and matching purpose/evidence, otherwise no_link_held; exclude from required-link denominator, never assume absence from null. No actual broken-link test, sending or publication.

**Unknowns / next evidence required:**
- 

## Linked notes
- [[Templates/Reconciliation Review|Reconciliation Review]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Home]]
