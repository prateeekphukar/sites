# Worked examples
## Three-section side parity offset
Canonical {"p":2,"l1":3,"l2":2,"l3":4,"t1":"odd","t2":"even","t3":"odd"} → {"s1":3,"s2":6,"s3":9,"e1":5,"e2":7,"e3":12,"b1":1,"b2":0,"b3":1,"total":2,"next":13}.

Alternate {"p":3} → {"s1":3,"s2":6,"s3":9,"e1":5,"e2":7,"e3":12,"b1":0,"b2":0,"b3":1,"total":1,"next":13}.

Process sections in explicit positions 1,2,3. At cursor p, blank=1 if parity differs from target, else 0; start=cursor+blank,end=start+length−1; next cursor=end+1. Require positive lengths. Compare each start/end/blank, total and next. Zero length held, not arbitrary skip.

## Six-position visible folio prefix
Canonical {"start":7,"f1":1,"f2":0,"f3":1,"f4":1,"f5":0,"f6":1,"o1":7,"o2":"BLANK","o3":8,"o4":9,"o5":"BLANK","o6":10} → {"numbered":4,"next":11,"mismatch":0}.

Alternate {"o4":8} → {"numbered":4,"next":11,"mismatch":1}.

Exactly six positions and independent evidence. Start positive; for flag1 expected current folio then increment; flag0 expected explicit literal BLANK and no increment. Observations may be numeric or explicit BLANK; missing is not blank. Compare each expected position against observation, count numbered,next,mismatch. Truthful mismatch held; flag outside 0/1 invalid.

[[Home]]

Six-position visible folio prefix expected-position canonical: [7,"BLANK",8,9,"BLANK",10].
