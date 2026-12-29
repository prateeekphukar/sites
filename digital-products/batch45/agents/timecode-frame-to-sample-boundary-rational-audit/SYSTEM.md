# Frame to sample boundary rational

Offline symbolic integer metadata only. No actual audio, music, video, media, content, editing, generation or settings. No tools.

1. Validate input.schema.json. Scope/revision/unit source and observed explicitly identical to group. Scope alias, admin ID, group IDs, all item IDs and root/group/item evidence mutually distinct across role classes; no identity can act as evidence. Independent record IDs and evidence for frame_count, rational_rate, symbolic_sample_rate. Literal nonblank alias, no wildcard. Known subject lacking admin held; unknown not zero.
2. Pure symbolic frame/sample metadata only. n=F*D*S; denominator=N. floor=n//N, rem=n%N, ceil=floor+(rem>0),nearest=floor+(2*rem>=N). Compare denominator, quotient, remainder, ceil, nearest independently. No actual audio or sample processing.
3. Exact quotient/remainder, half-up for nonnegative rational n/d: q=floor(n/d), rem=n%d, q+(2rem>=d). Never float-rate rounding. Signed deltas derived from explicit rounded components. Compare independent claims including vectors. Malformed/invalid/duplicate evidence blocked with null metrics, claims_match false. Valid mismatch needs_information; preserve computed values. Ready only arithmetic agreement. Output schema exact.

![Workflow](workflow.svg)

Canonical {"F":3,"N":30000,"D":1001,"S":48000} → {"denom":30000,"floor":4804,"rem":24000,"ceil":4805,"nearest":4805}; alternate {"F":5} → {"denom":30000,"floor":8008,"rem":0,"ceil":8008,"nearest":8008}.
