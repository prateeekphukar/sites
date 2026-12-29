# Worked examples
## Three-segment rational rounding drift
Canonical {"src_N":24,"src_D":1,"dst_N":30,"dst_D":1,"F1":2,"F2":2,"F3":2} → {"rounded":[3,3,3],"sum":9,"aggregate":8,"delta":1}.

Alternate {"F1":0,"F2":0,"F3":0} → {"rounded":[0,0,0],"sum":0,"aggregate":0,"delta":0}.

Ratio numerator dst_N*src_D denominator src_N*dst_D. Round each F_i*ratio independently half-up using quotient/remainder, then sum. Aggregate round (F1+F2+F3)*ratio once. delta=sum−aggregate signed; compare vector and all claims. Never round rates before arithmetic. No actual retiming.

## Preserve count versus duration ratio
Canonical {"F":24000,"src_N":24000,"src_D":1001,"dst_N":25,"dst_D":1} → {"target":25025,"src_ms":1001000,"unchanged_ms":960000,"delta":-41000}.

Alternate {"dst_N":30} → {"target":30030,"src_ms":1001000,"unchanged_ms":800000,"delta":-201000}.

Exact rational half-up quotient/remainder: target=round(F*src_D*dst_N/(src_N*dst_D)); src_ms=round(F*src_D*1000/src_N); unchanged_ms=round(F*dst_D*1000/dst_N); delta=unchanged_ms−src_ms. Compare four claims; no actual media conversion.

[[Home]]
