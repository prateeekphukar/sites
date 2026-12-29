---
kit_id: "garden-harvest-container-net-weight-reconcile-room"
template_type: "baseline-and-expected-keys"
status: draft
review_date:
tags:
  - template/garden-harvest-container-net-weight-reconcile-room
---
# Baseline and Expected Keys

> [!info] Record supplied baseline and required keys.

## Review context
- Review alias:
- Explicit scope / cutoff and timezone:
- Reviewer role:
- Source limitations:

## Working table
### Batches
| batch_id | batch | crop | revision | unit | reported_net | batch_ref |
|---|---|---|---|---|---|---|
| | | | | | | |

### Expected Containers
| requirement_id | batch | crop | revision | unit | container | requirement_ref |
|---|---|---|---|---|---|---|
| | | | | | | |

## Verification gate
- [ ] Synthetic batch/crop/version/unit kg/g/lb exact and reported nonnegative net.
- [ ] Unique expected container key and admin/ref; known missing admin held.
- [ ] No actual harvest, agronomy, safety or preservation advice.

**Unknowns / next evidence required:**
- 

## Linked notes
- [[Templates/Independent Observations|Independent Observations]]
- [[Templates/Reconciliation Review|Reconciliation Review]]
- [[Home]]
