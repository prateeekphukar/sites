---
kit_id: "video-ingest-media-card-clip-coverage-room"
status: draft
review_date:
---
# Video Edit Source Range Duration Reconcile Worksheet

> [!info] Compare synthetic source-range metadata to independently reported segment duration.

## Review context
- Synthetic scope/revision:
- Source limits:
- Cutoff (if declared):

### Expected
| requirement_id | segment | clip | revision | source_duration_ms | requirement_ref |
|---|---|---|---|---|---|
| | | | | | |

### Observed
| observation_id | segment | clip | revision | in_ms | out_ms | reported_duration_ms | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | |

### Review
| key | state | calculated_duration_ms | reported_duration_ms | difference_ms | evidence_refs |
|---|---|---|---|---|---|
| | | | | | |

known_required_count:  
assessed_count:  
matched_count:  
held_count:  
unidentified_partial_rows:  

## Verification gate
- [ ] Use synthetic segment/clip/source revision and whole nonnegative duration milliseconds. Exact logical segment/clip/revision key, unique admin and requirement reference, positive source duration. Known required key missing admin retained held; partial logical alias separate, blank ignored; duplicates held.
- [ ] Observation type observation, unique admin/evidence, exact key, whole integer in/out/reported duration, half-open [in,out), 0≤in<out≤source duration. Zero in valid; zero or reversed segment invalid, negative/out-of-bounds held. Duplicate/reused evidence, stale revision, unknown type held. Extra/unlinked separate.
- [ ] For unique comparable row calculated=out−in, signed difference=calculated−reported. Held calculation fields null. No actual edits, protected audio/video/music timings, frame conversion, rendering or actual source access.

Unknowns / next evidence:
- 

## Links
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Reconciliation Review|Reconciliation Review]]
- [[Home]]
