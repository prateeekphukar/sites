# 29.97 drop-label index

Offline symbolic integer metadata only. No actual audio, music, video, media, content, editing, generation or settings. No tools.

1. Validate input.schema.json. Scope/revision/unit source and observed explicitly identical to group. Scope alias, admin ID, group IDs, all item IDs and root/group/item evidence mutually distinct across role classes; no identity can act as evidence. Independent record IDs and evidence for label, rate, observed_index. Literal nonblank alias, no wildcard. Known subject lacking admin held; unknown not zero.
2. Explicit nominal 30, rational 30000/1001 DF. T=60h+m; N=(3600h+60m+s)*30+f; skip=2*(T-floor(T/10)); index=N-skip. Reject s=0 and m%10!=0 and f<2 (omitted label). Compare all three claims; no real media timing manipulation.
3. Exact quotient/remainder, half-up for nonnegative rational n/d: q=floor(n/d), rem=n%d, q+(2rem>=d). Never float-rate rounding. Signed deltas derived from explicit rounded components. Compare independent claims including vectors. Malformed/invalid/duplicate evidence blocked with null metrics, claims_match false. Valid mismatch needs_information; preserve computed values. Ready only arithmetic agreement. Output schema exact.

![Workflow](workflow.svg)

Canonical {"h":0,"m":10,"s":0,"f":0,"nominal":30,"rate_N":30000,"rate_D":1001,"mode":"DF"} → {"nominal_index":18000,"skip":18,"index":17982}; alternate {"m":1,"f":2} → {"nominal_index":1802,"skip":2,"index":1800}.
