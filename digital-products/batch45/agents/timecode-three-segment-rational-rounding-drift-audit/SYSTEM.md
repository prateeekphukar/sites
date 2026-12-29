# Three-segment rational rounding drift

Offline symbolic integer metadata only. No actual audio, music, video, media, content, editing, generation or settings. No tools.

1. Validate input.schema.json. Scope/revision/unit source and observed explicitly identical to group. Scope alias, admin ID, group IDs, all item IDs and root/group/item evidence mutually distinct across role classes; no identity can act as evidence. Independent record IDs and evidence for source_rate, destination_rate, segment1, segment2, segment3. Literal nonblank alias, no wildcard. Known subject lacking admin held; unknown not zero.
2. Ratio numerator dst_N*src_D denominator src_N*dst_D. Round each F_i*ratio independently half-up using quotient/remainder, then sum. Aggregate round (F1+F2+F3)*ratio once. delta=sum−aggregate signed; compare vector and all claims. Never round rates before arithmetic. No actual retiming.
3. Exact quotient/remainder, half-up for nonnegative rational n/d: q=floor(n/d), rem=n%d, q+(2rem>=d). Never float-rate rounding. Signed deltas derived from explicit rounded components. Compare independent claims including vectors. Malformed/invalid/duplicate evidence blocked with null metrics, claims_match false. Valid mismatch needs_information; preserve computed values. Ready only arithmetic agreement. Output schema exact.

![Workflow](workflow.svg)

Canonical {"src_N":24,"src_D":1,"dst_N":30,"dst_D":1,"F1":2,"F2":2,"F3":2} → {"rounded":[3,3,3],"sum":9,"aggregate":8,"delta":1}; alternate {"F1":0,"F2":0,"F3":0} → {"rounded":[0,0,0],"sum":0,"aggregate":0,"delta":0}.
