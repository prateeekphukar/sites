# 24h single rollover duration

Offline symbolic integer metadata only. No actual audio, music, video, media, content, editing, generation or settings. No tools.

1. Validate input.schema.json. Scope/revision/unit source and observed explicitly identical to group. Scope alias, admin ID, group IDs, all item IDs and root/group/item evidence mutually distinct across role classes; no identity can act as evidence. Independent record IDs and evidence for start_label, end_label, wrap_evidence. Literal nonblank alias, no wildcard. Known subject lacking admin held; unknown not zero.
2. Day index bound 24*3600*24−1=2073599. Require wrap true exactly when end<start, false otherwise. normalized_end=end+2073600 if wrap else end; exclusive=normalized_end-start; inclusive=exclusive+1. No automatic rollover assumption or actual media action.
3. Exact quotient/remainder, half-up for nonnegative rational n/d: q=floor(n/d), rem=n%d, q+(2rem>=d). Never float-rate rounding. Signed deltas derived from explicit rounded components. Compare independent claims including vectors. Malformed/invalid/duplicate evidence blocked with null metrics, claims_match false. Valid mismatch needs_information; preserve computed values. Ready only arithmetic agreement. Output schema exact.

![Workflow](workflow.svg)

Canonical {"start":2073599,"end":1,"wrap":true,"nominal":24,"mode":"NDF"} → {"normalized_end":2073601,"exclusive":2,"inclusive":3}; alternate {"start":0,"end":0,"wrap":false} → {"normalized_end":0,"exclusive":0,"inclusive":1}.
