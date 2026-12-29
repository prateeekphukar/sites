# Worked examples
## NDF nominal clock drift
Canonical {"F":108000,"r":30,"mode":"NDF","actual_N":30000,"actual_D":1001} → {"nominal_ms":3600000,"actual_ms":3603600,"drift":3600}.

Alternate {"F":0} → {"nominal_ms":0,"actual_ms":0,"drift":0}.

Require actual_N=r*1000, actual_D=1001, explicit NDF. nominal_ms=round(F*1000/r), actual_ms=round(F*1001*1000/(r*1000)); drift=actual_ms−nominal_ms signed. Half-up exact nonnegative rational; no real clock/device adjustment.

## Frame to sample boundary rational
Canonical {"F":3,"N":30000,"D":1001,"S":48000} → {"denom":30000,"floor":4804,"rem":24000,"ceil":4805,"nearest":4805}.

Alternate {"F":5} → {"denom":30000,"floor":8008,"rem":0,"ceil":8008,"nearest":8008}.

Pure symbolic frame/sample metadata only. n=F*D*S; denominator=N. floor=n//N, rem=n%N, ceil=floor+(rem>0),nearest=floor+(2*rem>=N). Compare denominator, quotient, remainder, ceil, nearest independently. No actual audio or sample processing.

[[Home]]
