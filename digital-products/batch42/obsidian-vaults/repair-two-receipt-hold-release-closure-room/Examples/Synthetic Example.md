# Worked examples
## Two-receipt hold release closure
Inputs `{"order":20,"cancel":2,"g1":8,"a1":5,"h1":2,"r1":1,"l1":1,"g2":7,"a2":3,"h2":3,"r2":1,"l2":2}`

Expected `{"outstanding":3,"accepted":11,"held":2,"rejected":2,"received":15}`

Counterexample `{"l1":0,"l2":3}` → `{"outstanding":3,"accepted":11,"held":2,"rejected":2,"received":15}`.

For each distinct receipt, gross g=a+h+r; release l<=held h. Cancel+sum gross<=order. Validate per receipt before aggregation; no hold borrowing. Derive outstanding=order−gross1−gross2−cancel, accepted=a1+a2+l1+l2, held=h1+h2−l1−l2, rejected=r1+r2, received=g1+g2. Claims independent. Zero explicit. No real goods release.

## Two-ticket reservation release closure
Inputs `{"opening":20,"res1":8,"res2":6,"iss1":3,"iss2":2,"rel1":2,"rel2":1}`

Expected `{"onhand":15,"held":6,"unreserved":9}`

Counterexample `{"iss1":0,"rel1":8}` → `{"onhand":18,"held":3,"unreserved":15}`.

Two distinct ticket reservations: res1+res2<=opening; issue+release<=reserve independently on each ticket. onhand=opening−iss1−iss2; held=res1+res2−iss1−iss2−rel1−rel2; unreserved=onhand−held. No transfer between tickets, no actual stock action; compare independent claims.

[[Home]]
