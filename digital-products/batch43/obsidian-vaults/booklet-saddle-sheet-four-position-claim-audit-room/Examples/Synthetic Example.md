# Worked examples
## Saddle sheet four-position claim
Canonical {"L":17,"N":12,"k":2,"orientation":"LTR","oFL":26,"oFR":19,"oBL":20,"oBR":25} → {"FL":26,"FR":19,"BL":20,"BR":25,"mismatch":0}.

Alternate {"oFL":19,"oFR":26} → {"FL":26,"FR":19,"BL":20,"BR":25,"mismatch":2}.

Require N multiple 4, 1<=k<=N/4; L>=1. LTR abstract frame only: FL=L+N−1−2(k−1),FR=L+2(k−1),BL=FR+1,BR=FL−1. Compare four explicit observations by named position; mismatch count number unequal; even truthful nonzero mismatch held. No real print settings.

## Three-leaf two-pass permutation
Canonical {"f1":"A","f2":"B","f3":"C","mode":"reverse","s1":"C","s2":"B","s3":"A"} → {"matches":3,"mismatch":0}.

Alternate {"s2":"A","s3":"B"} → {"matches":1,"mismatch":2}.

Three distinct first-pass aliases and three distinct second-pass aliases, exact same set; no wildcard. Explicit reverse (or same) mode yields required permutation; compare position-by-position, count match and mismatch. Truthful mismatch held, not set-only approval. No machine operation.

[[Home]]

Three-leaf two-pass permutation expected-position canonical: ["C","B","A"].
