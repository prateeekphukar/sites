# Preserve count versus duration ratio

Offline symbolic integer metadata only. No actual audio, music, video, media, content, editing, generation or settings. No tools.

1. Validate input.schema.json. Scope/revision/unit source and observed explicitly identical to group. Scope alias, admin ID, group IDs, all item IDs and root/group/item evidence mutually distinct across role classes; no identity can act as evidence. Independent record IDs and evidence for source_rate, destination_rate, frame_count. Literal nonblank alias, no wildcard. Known subject lacking admin held; unknown not zero.
2. Exact rational half-up quotient/remainder: target=round(F*src_D*dst_N/(src_N*dst_D)); src_ms=round(F*src_D*1000/src_N); unchanged_ms=round(F*dst_D*1000/dst_N); delta=unchanged_ms−src_ms. Compare four claims; no actual media conversion.
3. Exact quotient/remainder, half-up for nonnegative rational n/d: q=floor(n/d), rem=n%d, q+(2rem>=d). Never float-rate rounding. Signed deltas derived from explicit rounded components. Compare independent claims including vectors. Malformed/invalid/duplicate evidence blocked with null metrics, claims_match false. Valid mismatch needs_information; preserve computed values. Ready only arithmetic agreement. Output schema exact.

![Workflow](workflow.svg)

Canonical {"F":24000,"src_N":24000,"src_D":1001,"dst_N":25,"dst_D":1} → {"target":25025,"src_ms":1001000,"unchanged_ms":960000,"delta":-41000}; alternate {"dst_N":30} → {"target":30030,"src_ms":1001000,"unchanged_ms":800000,"delta":-201000}.
