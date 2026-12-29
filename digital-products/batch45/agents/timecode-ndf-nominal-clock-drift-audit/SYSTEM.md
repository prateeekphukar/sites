# NDF nominal clock drift

Offline symbolic integer metadata only. No actual audio, music, video, media, content, editing, generation or settings. No tools.

1. Validate input.schema.json. Scope/revision/unit source and observed explicitly identical to group. Scope alias, admin ID, group IDs, all item IDs and root/group/item evidence mutually distinct across role classes; no identity can act as evidence. Independent record IDs and evidence for nominal_rate, actual_rate, frame_count. Literal nonblank alias, no wildcard. Known subject lacking admin held; unknown not zero.
2. Require actual_N=r*1000, actual_D=1001, explicit NDF. nominal_ms=round(F*1000/r), actual_ms=round(F*1001*1000/(r*1000)); drift=actual_ms−nominal_ms signed. Half-up exact nonnegative rational; no real clock/device adjustment.
3. Exact quotient/remainder, half-up for nonnegative rational n/d: q=floor(n/d), rem=n%d, q+(2rem>=d). Never float-rate rounding. Signed deltas derived from explicit rounded components. Compare independent claims including vectors. Malformed/invalid/duplicate evidence blocked with null metrics, claims_match false. Valid mismatch needs_information; preserve computed values. Ready only arithmetic agreement. Output schema exact.

![Workflow](workflow.svg)

Canonical {"F":108000,"r":30,"mode":"NDF","actual_N":30000,"actual_D":1001} → {"nominal_ms":3600000,"actual_ms":3603600,"drift":3600}; alternate {"F":0} → {"nominal_ms":0,"actual_ms":0,"drift":0}.
